from dotenv import load_dotenv
from groq import Groq
import json
from pathlib import Path
from datetime import datetime
from types import SimpleNamespace


class LLMClient:

    def __init__(self, model="openai/gpt-oss-20b", provider="groq"):
        load_dotenv()

        self.provider = provider
        self.model = model

        if self.provider == "groq":
            self.client = Groq()

        elif self.provider == "bedrock":
            import boto3
            self.region = "ap-south-1"
            self.client = boto3.client(
                "bedrock-runtime", region_name=self.region)
        else:
            raise ValueError("Unsupported provider")

    def chat(self, messages, temperature=0.2, max_tokens=300):
        if self.provider == "groq":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_completion_tokens=max_tokens
            )

            return response

        elif self.provider == "bedrock":

            system_messages = [
                {"text": message["content"]}
                for message in messages
                if message["role"] == "system"
            ]

            request = {
                "modelId": self.model,
                "messages": [
                    {
                        "role": message["role"],
                        "content": [{"text": message["content"]}]
                    }
                    for message in messages
                    if message["role"] != "system"
                ],
                "inferenceConfig": {
                    "maxTokens": max_tokens,
                    "temperature": temperature
                },
                "additionalModelRequestFields": {
                    "reasoning_effort": "low"
                }
            }

            if system_messages:
                request["system"] = system_messages

            response = self.client.converse(**request)
            content = response["output"]["message"]["content"]
            text = "".join(block["text"]
                           for block in content if "text" in block)
            usage = response["usage"]

            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(content=text)
                    )
                ],
                usage=SimpleNamespace(
                    prompt_tokens=usage["inputTokens"],
                    completion_tokens=usage["outputTokens"],
                    total_tokens=usage["totalTokens"]
                )
            )

    def stream_chat(self, messages, temperature=0.2, max_tokens=300):

        if self.provider == "groq":
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_completion_tokens=max_tokens,
                stream=True
            )

            return stream

        elif self.provider == "bedrock":

            system_messages = [
                {"text": message["content"]}
                for message in messages
                if message["role"] == "system"
            ]

            request = {
                "modelId": self.model,
                "messages": [
                    {
                        "role": message["role"],
                        "content": [{"text": message["content"]}]
                    }
                    for message in messages
                    if message["role"] != "system"
                ],
                "inferenceConfig": {
                    "maxTokens": max_tokens,
                    "temperature": temperature
                },
                "additionalModelRequestFields": {
                    "reasoning_effort": "low"
                }
            }

            if system_messages:
                request["system"] = system_messages

            response = self.client.converse_stream(**request)

            def generate_chunks():
                for event in response["stream"]:
                    if "contentBlockDelta" in event:
                        text = event["contentBlockDelta"]["delta"].get("text")

                        if text:
                            yield SimpleNamespace(
                                choices=[
                                    SimpleNamespace(
                                        delta=SimpleNamespace(content=text)
                                    )
                                ]
                            )

            return generate_chunks()

    def structured_chat(self, messages, response_format, temperature=0.2, max_tokens=300):
        if self.provider == "groq":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_completion_tokens=max_tokens,
                response_format=response_format
            )

            return response

        elif self.provider == "bedrock":
            system_message = [
                {"text": message["content"]}
                for message in messages
                if message["role"] == "system"
            ]

            system_message.append({
                "text": (
                    "Return only a valid JSON object matching this "
                    "requested response format: "
                    f"{response_format}. "
                    "Do not include Markdown formatting or explanations "
                    "outside the JSON."
                )
            })

            bedrock_messages = [{
                "role": message["role"],
                "content": [{"text": message["content"]}]
            }
                for message in messages
                if message["role"] != "system"
            ]
            response = self.client.converse(
                modelId=self.model,
                messages=bedrock_messages,
                system=system_message,
                inferenceConfig={
                    "maxTokens": max_tokens,
                    "temperature": temperature
                },
                additionalModelRequestFields={
                    "reasoning_effort": "low"
                }
            )
            content = response["output"]["message"]["content"]
            text = "".join(
                block["text"]
                for block in content
                if "text" in block
            )

            usage = response["usage"]
            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(content=text)
                    )
                ],
                usage=SimpleNamespace(
                    prompt_tokens=usage["inputTokens"],
                    completion_tokens=usage["outputTokens"],
                    total_tokens=usage["totalTokens"]
                )
            )

    def get_token_usage(self, response):
        usage = response.usage

        return {
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens
        }

    def calculate_cost(self, usage, input_rate=None, output_rate=None):

        if self.provider == "groq":
            if input_rate is None:
                input_rate = 0.17
            if output_rate is None:
                output_rate = 0.36

        elif self.provider == "bedrock":
            if input_rate is None or output_rate is None:
                raise ValueError(
                    "Provide Bedrock input_rate and output_rate explicitly."
                )

        input_cost = (
            usage["input_tokens"] / 1_000_000
        ) * input_rate

        output_cost = (
            usage["output_tokens"] / 1_000_000
        ) * output_rate

        return {
            "input_cost": input_cost,
            "output_cost": output_cost,
            "total_cost": input_cost + output_cost
        }

    def log_usage(self, usage, cost, log_file="data/api_usage_log.json"):
        log_path = Path(log_file)

        if log_path.exists():
            with open(log_path, "r") as file:
                logs = json.load(file)
        else:
            logs = []

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "provider": self.provider,
            "model": self.model,
            "input_tokens": usage["input_tokens"],
            "output_tokens": usage["output_tokens"],
            "total_tokens": usage["total_tokens"],
            "input_cost": cost["input_cost"],
            "output_cost": cost["output_cost"],
            "total_cost": cost["total_cost"]
        }

        logs.append(log_entry)

        with open(log_path, "w") as file:
            json.dump(logs, file, indent=4)
