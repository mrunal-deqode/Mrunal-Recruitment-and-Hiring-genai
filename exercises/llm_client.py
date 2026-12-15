from dotenv import load_dotenv
from groq import Groq
import json
from pathlib import Path
from datetime import datetime


class LLMClient:

    def __init__(self, model="openai/gpt-oss-20b", provider="groq"):
        load_dotenv()

        self.provider = provider
        self.model = model

        if self.provider == "groq":
            self.client = Groq()
        else:
            raise ValueError("Unsupported provider")

    def chat(self, messages, temperature=0.2, max_tokens=300):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_completion_tokens=max_tokens
        )

        return response

    def stream_chat(self, messages, temperature=0.2, max_tokens=300):
        stream = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_completion_tokens=max_tokens,
            stream=True
        )

        return stream

    def structured_chat(self, messages, response_format, temperature=0.2, max_tokens=300):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_completion_tokens=max_tokens,
            response_format=response_format
        )

        return response

    def get_token_usage(self, response):
        usage = response.usage

        return {
            "input_tokens": usage.prompt_tokens,
            "output_tokens": usage.completion_tokens,
            "total_tokens": usage.total_tokens
        }

    def calculate_cost(self, usage, input_rate=0.17, output_rate=0.36):
        input_cost = (usage["input_tokens"] / 1_000_000) * input_rate
        output_cost = (usage["output_tokens"] / 1_000_000) * output_rate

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
