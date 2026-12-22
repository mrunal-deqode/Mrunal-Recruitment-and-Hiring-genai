from llm_client import LLMClient
from pydantic import BaseModel
import json
import os
from dotenv import load_dotenv

load_dotenv()


class ResumeSummary(BaseModel):
    candidate_name: str
    experience: str
    technical_skills: list[str]
    education: str
    projects: list[str]


provider = os.getenv("LLM_PROVIDER", "groq")
llm = LLMClient(provider=provider)

resume = """
Aarav Sharma is a Python developer with 3 years of experience.
He has worked with Python and FastAPI.
He completed a Bachelor's degree in Computer Science.
He developed a recruitment management API.
"""

messages = [
    {
        "role": "system",
        "content": (
            "Return only valid JSON with exactly these fields: "
            "candidate_name (string), experience (string), "
            "technical_skills (list of strings), "
            "education (string), projects (list of strings). "
            "Use only information from the resume. "
            "Do not invent missing information."
        )
    },
    {
        "role": "user",
        "content": resume
    }
]

response = llm.structured_chat(
    messages,
    response_format={"type": "json_object"}
)

result = response.choices[0].message.content

print("LLM JSON Response:")
print(result)

try:
    data = json.loads(result)
    summary = ResumeSummary.model_validate(data)

    print("\nValidated Resume Summary:")
    print(summary.model_dump())

    usage = llm.get_token_usage(response)

    print("\nToken Usage:")
    print(f"Input tokens: {usage['input_tokens']}")
    print(f"Output tokens: {usage['output_tokens']}")
    print(f"Total tokens: {usage['total_tokens']}")

    cost = llm.calculate_cost(usage)

    llm.log_usage(usage, cost)

    print("API usage saved to data/api_usage_log.json")

    print("\nEstimated API Cost:")
    print(f"Input cost: ${cost['input_cost']:.8f}")
    print(f"Output cost: ${cost['output_cost']:.8f}")
    print(f"Total cost: ${cost['total_cost']:.8f}")

except (json.JSONDecodeError, ValueError) as error:
    print("\nInvalid structured output:")
    print(error)
