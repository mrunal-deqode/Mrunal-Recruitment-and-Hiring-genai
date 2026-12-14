import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model = "openai/gpt-oss-20b"

prompts = {
    "factual": "Summarize this resume in 3 bullet points. Resume: Python developer with 3 years of experience. Skilled in Python, FastAPI, PostgreSQL, and REST APIs.",
    "creative": "Write a creative and engaging recruitment advertisement for a Python Developer position."
}

experiments = [
    {"temperature": 0.2, "max_tokens": 100},
    {"temperature": 1.0, "max_tokens": 300}
]

for task, prompt in prompts.items():
    print(f"\n{'=' * 50}")
    print(f"Task: {task}")

    for settings in experiments:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=settings["temperature"],
            max_completion_tokens=settings["max_tokens"]
        )

        print(f"\nTemperature: {settings['temperature']}")
        print(f"Maximum tokens: {settings['max_tokens']}")
        print(response.choices[0].message.content)
