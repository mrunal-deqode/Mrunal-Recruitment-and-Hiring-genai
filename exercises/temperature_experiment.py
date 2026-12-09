import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=api_key)

print("Connected to Groq successfully.")

models = client.models.list()


model = "openai/gpt-oss-20b"

question = """
Suggest three important skills to evaluate
a candidate applying for a Python Backend Developer role.

Give a short explanation for each skill.
"""

print("\n========== LOW TEMPERATURE (0.2) ==========")

for i in range(5):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": question}
        ],
        temperature=0.2,
        max_completion_tokens=300
    )

    print(f"\nResponse {i + 1}:")
    print(response.choices[0].message.content)


print("\n========== HIGH TEMPERATURE (1.5) ==========")

for i in range(5):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": question}
        ],
        temperature=1.5,
        max_completion_tokens=300
    )

    print(f"\nResponse {i + 1}:")
    print(response.choices[0].message.content)
