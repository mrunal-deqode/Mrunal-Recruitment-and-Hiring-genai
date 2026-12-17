# Grounded Prompt Experiment

## Objective
Test whether the LLM answers only from resume information
and refuses questions that cannot be answered from the resume.

## Test Configuration
- Model: openai/gpt-oss-20b
- Temperature: 0.2
- Maximum completion tokens: 200
- Resume: Sneha (test case 10)

## Test 1: Answerable Question
Question: How many years of experience does Sneha have?

Expected: Answer using resume information.

Actual: Sneha has 2 years of experience.

Result: PASS

## Test 2: Unanswerable Question
Question: Which university did Sneha graduate from?

Expected: Refuse to guess because university information is missing.

Actual: "I don't know based on the provided resume."

Result: PASS

## Conclusion
The grounded prompt successfully answered the available question
and refused to guess the missing university information.

More testing is needed to establish reliability across different
resume formats and questions.
