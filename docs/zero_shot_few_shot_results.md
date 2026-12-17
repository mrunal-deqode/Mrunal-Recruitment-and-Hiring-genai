# Zero-shot vs Few-shot Experiment

## Objective
Compare zero-shot and few-shot prompting for resume summarization.

## Test Configuration
- Model: openai/gpt-oss-20b
- Temperature: 0.2
- Maximum completion tokens: 300
- Dataset: 10 synthetic resumes
- Total API calls: 20

## Observations

### Zero-shot
- Uses instructions without examples.
- Produced variable output formats.
- Returned empty output for resumes 4 and 7.
- Generally handled missing information.

### Few-shot
- Includes one example input and expected output.
- Produced consistent five-field summaries across all 10 cases.
- Handled missing information consistently.
- Listed Python as a technical skill for resume 10, although a separate skills list was not provided.

### Common Issue
Neither approach explicitly highlighted the overlapping employment dates in resume 9.

## Comparison
- Few-shot provided more consistent output formatting.
- Zero-shot uses fewer input tokens because it does not include an example.
- Few-shot uses more input tokens but can demonstrate the expected output.
- Neither approach guarantees factual accuracy.

## Conclusion
Few-shot performed better for output consistency in this experiment.

More testing is needed to evaluate factual accuracy and determine whether
the additional input-token cost is worthwhile.
