
import json
import time
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()

BASE_DIR = Path(__file__).resolve().parent.parent

with open(BASE_DIR / "data/test_resumes.json", "r") as file:
    resumes = json.load(file)

with open(BASE_DIR / "prompts/resume_summary.txt", "r") as file:
    prompt_template = file.read()

MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b"
]


results = []

for resume in resumes:
    prompt = prompt_template.replace("{resume}", resume["resume"])

    print(f"\n{'=' * 50}")
    print(f"Testing Resume ID: {resume['id']} ({resume['type']})")

    for model in MODELS:
        print(f"\nTesting model: {model}")

        start_time = time.time()

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_completion_tokens=300
        )

        latency = time.time() - start_time
        summary = response.choices[0].message.content

        usage = response.usage

        input_tokens = usage.prompt_tokens if usage else 0
        output_tokens = usage.completion_tokens if usage else 0
        total_tokens = usage.total_tokens if usage else 0

        results.append({
            "resume_id": resume["id"],
            "resume_type": resume["type"],
            "model": model,
            "latency_seconds": round(latency, 2),
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "summary": summary
        })

        print(f"Latency: {latency:.2f} seconds")
        print(f"Summary:\n{summary}")
        print(f"Input tokens: {input_tokens}")
        print(f"Output tokens: {output_tokens}")
        print(f"Total tokens: {total_tokens}")

output_file = BASE_DIR / "data/model_comparison_results.json"

with open(output_file, "w") as file:
    json.dump(results, file, indent=4)

print(f"\nResults saved to: {output_file}")
