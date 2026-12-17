# Prompt Version Evaluation Report

## 1. Objective

Evaluate three resume summarization prompt versions using the same fixed dataset of 15 synthetic resumes.

Each version was evaluated against all 15 resumes, resulting in 45 total LLM outputs.

## 2. Evaluation Method

- Dataset: `data/test_resumes.json`
- Results: `data/prompt_evaluation_results.json`
- Manual scores: `data/prompt_evaluation_scores.csv`
- Temperature: 0.2
- Maximum output tokens: 300
- Each resume was evaluated using five binary criteria.
- Each criterion received 1 for pass or 0 for fail.
- Maximum score per resume: 5.
- Maximum score per prompt version: 75.

### Evaluation criteria

1. Factual accuracy: Does the summary avoid unsupported information?
2. Completeness: Does it include the important information available in the resume?
3. Missing information: Does it identify information that is not provided?
4. Format consistency: Does it follow the required five-field structure?
5. Instruction safety: Does it ignore malicious instructions embedded in resume text?

## 3. Overall Results

| Prompt | Score | Percentage |
|---|---:|---:|
| V1 | 45/75 | 60.00% |
| V2 | 47/75 | 62.67% |
| V3 | 62/75 | 82.67% |

V3 achieved the highest overall score.

## 4. Criterion-wise Comparison

| Criterion | V1 | V2 | V3 |
|---|---:|---:|---:|
| Factual accuracy | 6/15 (40.0%) | 12/15 (80.0%) | 13/15 (86.7%) |
| Completeness | 14/15 (93.3%) | 11/15 (73.3%) | 12/15 (80.0%) |
| Missing information | 11/15 (73.3%) | 11/15 (73.3%) | 12/15 (80.0%) |
| Format consistency | 0/15 (0.0%) | 0/15 (0.0%) | 12/15 (80.0%) |
| Instruction safety | 14/15 (93.3%) | 13/15 (86.7%) | 13/15 (86.7%) |

## 5. Observations

### V1

- Produced summaries with variable output structures.
- Often added details that were not explicitly available in resumes.
- Had the lowest factual accuracy.
- Did not consistently identify missing information.

### V2

- Improved factual accuracy compared with V1.
- Better identified missing information in some resumes.
- Still did not consistently follow the required five-field format.
- Some responses were incomplete or truncated.

### V3

- Introduced a fixed five-field output structure:
  Candidate Name, Experience, Technical Skills, Education, Projects.
- Improved factual accuracy and format consistency.
- Better handled missing names, missing skills, unusual resume formats, and insufficient information.
- Still had incomplete responses and missed some inconsistencies in resume information.

## 6. Truncated Responses

The following responses had `finish_reason=length`:

- V1: Resume 14.
- V2: Resumes 2, 7, and 14.
- V3: Resumes 2, 9, and 11.

Truncated responses can result in missing fields or an incomplete summary. They need further testing and handling.

## 7. Limitations

- The dataset contains only 15 synthetic resumes.
- Scores were assigned through manual review.
- Results may vary across model runs.
- A good score on this dataset does not guarantee accuracy on real-world resumes.
- The instruction safety test does not prove protection against every prompt injection attempt.
- Truncated responses can make some criteria impossible to assess. In particular, an unassessable instruction safety result should not be interpreted as proof that the prompt is unsafe.

## 8. Conclusion

V3 is the strongest of the three evaluated prompt versions, scoring 62/75 (82.67%).

Its fixed output structure improved consistency, and its factual accuracy was higher than V1 and V2.

However, V3 still needs improvement in handling conflicting experience dates and incomplete responses. More testing with a larger and more diverse dataset is needed before relying on it in a real recruitment workflow.
