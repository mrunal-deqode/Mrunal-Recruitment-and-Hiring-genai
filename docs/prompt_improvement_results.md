# Prompt Improvement Experiment

## Objective
Compare three prompt versions for Recruitment & Hiring resume summarization.

## Test Configuration
- Model: openai/gpt-oss-20b
- Temperature: 0.2
- Maximum completion tokens: 300
- Test case: 1 (normal resume - Aarav Sharma)

## Prompt Versions
- V1: Basic instruction.
- V2: Role, task, and constraints.
- V3: Role, task, constraints, and fixed output structure.

## Observations

### V1
- Generated a readable summary.
- Added some details not explicitly present in the resume.
- Did not follow a fixed output structure.

### V2
- Produced a more organized summary.
- Followed the factuality constraints better.
- Used its own formatting rather than a fixed structure.

### V3
- Followed the requested output fields.
- Produced concise output.
- Easier to process consistently in the application.

## Conclusion
V3 provided the most predictable output structure in this test.

All three versions produced usable summaries for the normal resume.
More test cases, especially tricky cases, are required before deciding
which prompt performs best overall.

This experiment uses one test case and does not establish overall accuracy.
