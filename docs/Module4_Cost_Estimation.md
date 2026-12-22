# Module 4 - Cost Estimation

## Project

Recruitment & Hiring - Resume Summarization

## Workload Assumption

Number of requests: 1,000

Average input tokens per request: 192
Average output tokens per request: 191

Total input tokens: 192,000
Total output tokens: 191,000

## Cost Comparison

| Model        | Provider    | Input Rate | Output Rate |     Cost |
| ------------ | ----------- | ---------: | ----------: | -------: |
| GPT-OSS 20B  | Groq        |      $0.17 |       $0.36 | $0.10140 |
| GPT-OSS 20B  | AWS Bedrock |      $0.08 |       $0.35 | $0.08221 |
| GPT-OSS 120B | Groq        |      $0.33 |       $0.71 | $0.19897 |
| GPT-OSS 120B | AWS Bedrock |      $0.18 |       $0.71 | $0.17017 |

All prices are USD per 1 million tokens.
Groq rates are based on published pricing.
AWS Bedrock rates are working estimates for comparison and have not been verified against official Mumbai-region pricing.
Verify current official AWS regional pricing before deployment.

## Observations

1. GPT-OSS 120B costs more than GPT-OSS 20B.
2. Bedrock has a lower estimated cost for both models in this comparison.
3. Actual cost depends on token usage and regional pricing.
4. Larger models should be evaluated for quality before selecting them.

## Limitations

The same token counts are assumed for all four estimates.
Actual model usage may differ.
