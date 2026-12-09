from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

print("Gemini API key loaded successfully.")

client = genai.Client(api_key=api_key)

print("Connected to Gemini successfully.")

model = "gemini-3.5-flash-lite"

candidate_text = """
Candidate: Rahul
Experience: 3 years
Skills: Python, FastAPI, PostgreSQL
Applying for: Backend Developer
"""

response = client.models.count_tokens(
    model=model,
    contents=candidate_text
)

print("Token count:", response.total_tokens)
samples = {
    "short": "Python developer with 2 years of experience.",

    "medium": """
    Candidate has 3 years of experience in Python,
    FastAPI, PostgreSQL and REST API development.
    Has worked on backend services and database design.
    """,

    "long": """
    Candidate has 5 years of experience in software development.
    Skilled in Python, FastAPI, Django, PostgreSQL, MySQL,
    REST APIs, Docker, Git and cloud technologies.

    Previously worked on backend application development,
    database optimization, API integration and debugging.
    Experienced in collaborating with frontend developers,
    writing unit tests and maintaining production services.

    Looking for a Backend Developer position where they can
    contribute to scalable applications and backend systems.
    """
}

for name, text in samples.items():
    response = client.models.count_tokens(
        model=model,
        contents=text
    )

    print(f"{name.capitalize()} text: {response.total_tokens} tokens")

model_info = client.models.get(model=model)

print("Model:", model_info.name)
print("Input token limit:", model_info.input_token_limit)

long_text_tokens = 103
context_limit = model_info.input_token_limit

usage_percentage = (long_text_tokens / context_limit) * 100

print(f"Context window usage: {usage_percentage:.6f}%")
