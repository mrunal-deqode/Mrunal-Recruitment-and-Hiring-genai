import time

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

start_time = time.time()
first_token_time = None

stream = client.chat.completions.create(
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
    max_completion_tokens=200,
    stream=True
)

print("Candidate Summary:")

for chunk in stream:
    content = chunk.choices[0].delta.content

    if content:
        if first_token_time is None:
            first_token_time = time.time()
        print(content, end="", flush=True)

end_time = time.time()

print("\n")

if first_token_time is not None:
    ttft = first_token_time - start_time
    print(f"Time to First Token (TTFT): {ttft:.2f} seconds")

total_time = end_time - start_time
print(f"Total Response Time: {total_time:.2f} seconds")
