import json
from pathlib import Path
from llm_client import LLMClient

# Load 10 test resumes
with open("data/test_resumes.json", "r") as file:
    test_resumes = json.load(file)

client = LLMClient()

results = []

for version in ["zero_shot", "few_shot"]:

    prompt_template = Path(
        f"prompts/{version}.txt"
    ).read_text()

    for test_case in test_resumes:

        prompt = prompt_template.replace(
            "{resume}", test_case["resume"]
        )

        response = client.chat(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )

        summary = response.choices[0].message.content

        results.append({
            "prompt_version": version,
            "resume_id": test_case["id"],
            "resume_type": test_case["type"],
            "summary": summary
        })

        print(
            f"Completed {version}: "
            f"Resume {test_case['id']} ({test_case['type']})"
        )

# Save all results
output_path = Path("data/zero_shot_few_shot_results.json")

with open(output_path, "w") as file:
    json.dump(results, file, indent=4)

print(f"\nResults saved to {output_path}")
print(f"Total summaries generated: {len(results)}")
