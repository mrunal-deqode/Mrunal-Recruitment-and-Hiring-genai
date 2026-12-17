from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

# Create Groq client
client = Groq()

# Send request to the LLM
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are an assistant that summarizes resumes for recruiters."
        },
        {
            "role": "user",
            "content": "Summarize this candidate: Python developer with 3 years of experience, FastAPI knowledge, and a Bachelor's degree in Computer Science."
        }
    ],
    temperature=0.2,
    max_completion_tokens=200
)

# Read and print the response
summary = response.choices[0].message.content

print("Candidate Summary:")
print(summary)