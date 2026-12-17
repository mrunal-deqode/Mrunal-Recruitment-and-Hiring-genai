import json
from pathlib import Path
from llm_client import LLMClient

# Load Sneha's resume (test case 10)
with open("data/test_resumes.json", "r") as file:
    resumes = json.load(file)

resume = resumes[9]["resume"]

prompt_template = Path(
    "prompts/grounded_prompt.txt"
).read_text()

client = LLMClient()

questions = [
    "How many years of experience does Sneha have?",
    "Which university did Sneha graduate from?"
]

for question in questions:

    prompt = prompt_template.replace(
        "{resume}", resume
    ).replace(
        "{question}", question
    )

    response = client.chat(
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=200
    )

    print("\nQuestion:", question)
    print("Answer:", response.choices[0].message.content)
    print("-" * 50)
