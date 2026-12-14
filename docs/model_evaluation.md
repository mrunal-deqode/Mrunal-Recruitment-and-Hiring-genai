# Module 2 - Model Evaluation

## Project Feature

Resume Summarization

## Test Dataset

10 synthetic resumes covering normal and challenging cases.

## Evaluation Criteria

1. Factual Accuracy
2. Information Coverage
3. Hallucination
4. Missing Information Handling
5. Consistency

## Definition of a Good Summary

- Short and recruiter-friendly.
- Includes relevant information available in the resume.
- Does not invent candidate information.
- Clearly identifies missing information.
- Handles inconsistent details carefully.

## Model Comparison

We will compare at least two models using the same resumes and prompt.

Metrics:

- Output quality
- Average latency
- Estimated cost

## Selected Models

1. openai/gpt-oss-20b
2. openai/gpt-oss-120b

Provider: Groq

Both models will receive the same resumes and common prompt.

## Experiment Results

### Test Setup

- Synthetic resumes: 10
- Models tested: 2
- Total model requests: 20
- Temperature: 0.2
- Maximum completion tokens: 300
- Provider: Groq

### Average Latency

| Model               | Average Latency |
| ------------------- | --------------: |
| openai/gpt-oss-20b  |   0.529 seconds |
| openai/gpt-oss-120b |   0.833 seconds |

### Quality Observations

- Both models produced useful summaries.
- Both handled spelling mistakes.
- Both identified missing information.
- Both handled overlapping employment dates.
- Both extracted information from unusual formatting.
- The 120B model generally provided more detailed responses.
- The 20B model generally produced more concise responses.

### Initial Conclusion

Both models performed well on the 10 synthetic resumes.

The 20B model was faster in this experiment. The 120B model provided more detailed responses.

The preliminary recommendation is GPT-OSS-20B based on its lower latency and estimated cost. Further quality evaluation is required before production use.

### Limitations

- Evaluation used only 10 synthetic resumes.
- Quality observations were qualitative, not numerical scores.
- Latency measurements may vary between API requests.

## Token Usage and Cost

### Average Token Usage Per Resume

| Metric        | GPT-OSS-20B | GPT-OSS-120B |
| ------------- | ----------: | -----------: |
| Input tokens  |       263.3 |        263.3 |
| Output tokens |       178.6 |        194.6 |
| Total tokens  |       441.9 |        457.9 |

### Groq Standard Pricing Used

| Model        | Input / 1M | Output / 1M |
| ------------ | ---------: | ----------: |
| GPT-OSS-20B  |      $0.17 |       $0.36 |
| GPT-OSS-120B |      $0.33 |       $0.71 |

### Estimated Cost for 10 Resumes

| Model        | Estimated Cost |
| ------------ | -------------: |
| GPT-OSS-20B  |       $0.00109 |
| GPT-OSS-120B |       $0.00225 |

Pricing reference: Groq supported models documentation, checked 10 December 2026.

### Additional Observation

Both models reached the 300-token output limit for Resume 7. The 20B response was visibly truncated.

The output limit should be reviewed before final model selection.

## Model Card Review — GPT-OSS-20B

### Model Limitations and Implications

1. Text-only model:
   Suitable for text-based resume summarization, but not directly for processing audio or images.

2. Harmony format:
   The model expects the Harmony conversation format. Incorrect formatting may affect its output.

3. Safety considerations:
   Additional safeguards may be required because open-weight models can be modified or fine-tuned to bypass safety protections.

### Licence

Apache 2.0, subject to the GPT-OSS usage policy.

The licence permits commercial use, modification and redistribution.

### Project Implication

For resume summarization, we should validate generated summaries, avoid exposing internal reasoning traces, and maintain safeguards against unsupported information.

## Temperature and Maximum Token Experiment

Model: GPT-OSS-20B

### Observations

1. Factual task:
   - At temperature 0.2, the response was short and incomplete.
   - At temperature 1.0, the response was more detailed.

2. Creative task:
   - At temperature 0.2, the response was relatively simple.
   - At temperature 1.0, the response was more expressive.

3. Maximum tokens:
   - A low maximum-token limit can truncate a response.
   - A higher limit allows longer responses.

### Conclusion

Temperature controls the variation in generated responses.
Maximum tokens controls the maximum output length.

For resume summarization, a lower temperature and a sufficient
output-token limit are generally preferable.

## Sensitive Data and Mitigation

### Sensitive Candidate Information

Resume data may contain:

- Full name and contact details.
- Home address.
- Date of birth.
- Government identification numbers.
- Personal information unrelated to job requirements.

### Risks

- Candidate information could be exposed to an external provider.
- Personal information could be processed or retained according to provider policies.
- Unnecessary personal information could influence generated summaries.

### Mitigation

1. Use synthetic data during development and testing.
2. Remove unnecessary personal information before sending resumes to hosted models.
3. Review the provider's data retention and privacy policies.
4. Restrict access to candidate data.
5. Validate generated summaries and keep recruiters involved in the review process.

## Final Model Selection Recommendation

### Selected Model: GPT-OSS-20B

Reasons:

1. Lower average latency: 0.529 seconds compared with 0.833 seconds.
2. Lower estimated cost: $0.00109 compared with $0.00225 for 10 resumes.
3. More concise summaries, which suit the resume summarization requirement.

### Limitations

1. The evaluation used only 10 synthetic resumes.
2. Both models reached the 300-token output limit for the unusual-format resume.
3. Some generated details require careful factual verification.
4. Results may vary with different resumes, prompts, and model versions.

### What Could Change This Recommendation?

I would reconsider GPT-OSS-120B if a larger evaluation showed
substantially better factual accuracy or coverage that justified
its additional latency and cost.

Before production, I would test more resumes, review hallucinations,
and verify that summaries meet recruiter requirements.

### Final Decision

GPT-OSS-20B is the preliminary choice for our Resume Summarization
feature based on the current evaluation. Further testing is required
before production use.
