import json
import time
from pathlib import Path
from llm_client import LLMClient

# Load the fixed test dataset
with open("data/test_resumes.json", "r") as file:
    test_resumes = json.load(file)

client = LLMClient()
results = []

# Evaluate all three prompt versions on all 15 resumes
for version in ["v1", "v2", "v3"]:
    prompt_path = Path(f"prompts/prompt_{version}.txt")
    prompt_template = prompt_path.read_text()

    print(f"\nEvaluating {version.upper()}...")

    for resume_data in test_resumes:
        prompt = prompt_template.replace(
            "{resume}", resume_data["resume"]
        )

        start_time = time.perf_counter()

        response = client.chat(
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )

        elapsed_time = time.perf_counter() - start_time
        message = response.choices[0].message

        result = {
            "prompt_version": version,
            "resume_id": resume_data["id"],
            "resume_type": resume_data["type"],
            "summary": message.content or "",
            "finish_reason": response.choices[0].finish_reason,
            "latency_seconds": round(elapsed_time, 3)
        }

        results.append(result)

        print(
            f"Resume {resume_data['id']:02d} "
            f"({resume_data['type']}): "
            f"{result['finish_reason']} "
            f"| {result['latency_seconds']} seconds"
        )

# Save all evaluation results
output_path = Path("data/prompt_evaluation_results.json")
output_path.write_text(json.dumps(results, indent=4))

print("\n" + "=" * 50)
print("EVALUATION COMPLETED")
print("=" * 50)
print(f"Total evaluations: {len(results)}")
print(f"Results saved to: {output_path}")
