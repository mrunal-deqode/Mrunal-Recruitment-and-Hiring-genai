from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You summarize resumes for recruiters."
        },
        {
            "role": "user",
            "content": "Python developer with 3 years of experience and FastAPI skills."
        }
    ],
    temperature=0.2,
    max_completion_tokens=200
)

usage = response.usage

input_tokens = usage.prompt_tokens
output_tokens = usage.completion_tokens
total_tokens = usage.total_tokens

print("Token Usage")
print(f"Input tokens: {input_tokens}")
print(f"Output tokens: {output_tokens}")
print(f"Total tokens: {total_tokens}")
# Illustrative pricing rates in USD per 1 million tokens
input_rate = 0.17
output_rate = 0.36

input_cost = (input_tokens / 1_000_000) * input_rate
output_cost = (output_tokens / 1_000_000) * output_rate

total_cost = input_cost + output_cost

print("\nEstimated API Cost")
print(f"Input cost: ${input_cost:.8f}")
print(f"Output cost: ${output_cost:.8f}")
print(f"Total cost: ${total_cost:.8f}")
