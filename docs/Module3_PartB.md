# Module 3 — Part B: Prompt Engineering

## 1. Topics Covered

- Anatomy of a good prompt: role, task, context, constraints, and output format.
- Zero-shot and few-shot prompting.
- Reasoning prompts.
- Grounding and handling unsupported questions.
- Output format and length control.
- Prompt templates and versioning.
- Prompt testing and evaluation.
- Prompt injection and untrusted input.
- Common prompt engineering anti-patterns.

## 2. Practical Exercises

### Exercise 1: Prompt Improvement

Created three prompt versions:

- `prompts/prompt_v1.txt`
- `prompts/prompt_v2.txt`
- `prompts/prompt_v3.txt`

Compared how each version summarizes the same resume.

### Exercise 2: Zero-shot vs Few-shot

Compared zero-shot and few-shot prompting using 10 synthetic resumes.

Results:
- Few-shot prompting improved output format consistency.
- Examples increased prompt tokens and cost.
- Few-shot prompting did not guarantee factual accuracy.

### Exercise 3: Grounded Prompting

Created a prompt that answers recruiter questions using only the supplied resume.

Tested both answerable and unsupported questions. The model answered from available information and responded that it did not know when information was missing.

### Exercise 4: Prompt Injection

Tested a resume containing malicious instructions.

Used separate system and user messages, resume delimiters, and explicit instructions to ignore instructions inside resume content.

The tested example passed, but further security testing is necessary.

### Exercise 5: Prompt Evaluation

Created a fixed dataset of 15 synthetic resumes covering normal, tricky, and refusal-related cases.

Evaluated V1, V2, and V3 using five criteria:

1. Factual accuracy
2. Completeness
3. Missing information
4. Format consistency
5. Instruction safety

Each criterion received a binary score.

## 3. Evaluation Results

| Prompt version | Score | Percentage |
|---|---:|---:|
| V1 | 45/75 | 60.00% |
| V2 | 47/75 | 62.67% |
| V3 | 62/75 | 82.67% |

V3 performed best overall and improved format consistency to 80%.

However, incomplete responses, conflicting experience dates, and prompt injection risks still require attention.

See `docs/prompt_evaluation_report.md` for detailed results.

## 4. Prompt Versioning

Prompt versions are maintained in separate files.

The changes between versions are documented in `prompts/CHANGELOG.md`.

## 5. Untrusted Input and Security

Untrusted text entry points include candidate-uploaded resumes, recruiter-pasted resumes, and extracted document text.

Defenses applied:
- Separate trusted instructions from resume content.
- Use resume delimiters.
- Explicitly instruct the model to ignore embedded instructions.
- Avoid providing unnecessary privileged tools or permissions.

See `docs/prompt_injection_analysis.md` for the detailed analysis.

## 6. Important Limitations

- Evaluation used 15 synthetic resumes.
- Scores were assigned through manual review.
- Results may vary across model runs.
- Passing one prompt injection test does not guarantee security.
- More testing is needed before using the feature with real candidate data.

## 7. Conclusion

Part B applied prompt engineering concepts to the Recruitment & Hiring resume summarization feature.

Three prompt versions were developed and evaluated against the same fixed dataset. V3 achieved the best overall evaluation score, while the tests also identified remaining limitations in response completion and handling inconsistent information.
