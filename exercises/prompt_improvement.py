import json
from pathlib import Path
from llm_client import LLMClient

# Load the same resume for all prompt versions
with open("data/test_resumes.json", "r") as file:
    test_resumes = json.load(file)

resume = test_resumes[0]["resume"]

client = LLMClient()

# Compare all three prompt versions
for version in ["v1", "v2", "v3"]:
    prompt_path = Path(f"prompts/prompt_{version}.txt")
    prompt = prompt_path.read_text()

    prompt = prompt.replace("{resume}", resume)

    response = client.chat(
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=300
    )

    print(f"\n{'=' * 50}")
    print(f"PROMPT {version.upper()}")
    print(f"{'=' * 50}")
    print(response.choices[0].message.content)
