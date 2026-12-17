# Prompt Changelog

## V1 — Initial Prompt

- Started with a basic instruction: summarize the resume.
- Used a simple resume placeholder.
- Did not define a fixed output structure.
- Evaluation showed that the model sometimes added unsupported details and produced inconsistent formats.

## V2 — Improved Instructions

- Added the assistant role and a clearer summarization task.
- Added constraints to avoid inventing missing information.
- Asked the model to identify information that was not provided.
- Improved factual accuracy compared with V1.
- Output structure was still inconsistent.

## V3 — Structured and Constrained Prompt

- Defined the recruiter-assistant role and summarization task.
- Added explicit instructions to use only resume information.
- Added handling for missing and inconsistent information.
- Prohibited hiring decisions.
- Defined five required output fields:
  1. Candidate Name
  2. Experience
  3. Technical Skills
  4. Education
  5. Projects
- Used `<resume>` delimiters to separate resume content from instructions.
- Evaluation showed improved factual accuracy and format consistency.

## Evaluation Reference

See `docs/prompt_evaluation_report.md` for the comparison of all three prompt versions.
