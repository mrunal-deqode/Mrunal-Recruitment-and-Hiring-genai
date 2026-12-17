from pydantic import ValidationError
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel


class ResumeSummary(BaseModel):
    candidate_name: str
    experience: str
    technical_skills: list[str]
    education: str
    projects: list[str]


load_dotenv()
client = Groq()

resume = """
Aarav Sharma is a Python developer with 3 years of experience.
He has worked with Python and FastAPI.
He completed a Bachelor's degree in Computer Science.
He developed a recruitment management API.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a resume summarization assistant. "
                "Return only valid JSON with exactly these fields: "
                "candidate_name (string), "
                "experience (string), "
                "technical_skills (list of strings), "
                "education (string), "
                "projects (list of strings). "
                "Use only information from the resume. "
                "Do not invent missing information."
            )
        },
        {
            "role": "user",
            "content": resume
        }
    ],
    temperature=0.2,
    max_completion_tokens=300,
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

except (json.JSONDecodeError, ValidationError) as error:
    print("\nInvalid structured output:")
    print(error)

print("\nTesting deliberately malformed data:")

malformed_data = {
    "candidate_name": "Aarav Sharma",
    "experience": "3 years",
    "technical_skills": "Python",
    "education": "Bachelor's degree",
    "projects": ["Recruitment API"]
}

try:
    ResumeSummary.model_validate(malformed_data)
except ValidationError as error:
    print("Validation failed as expected:")
    print(error)
