# Module 4 - Cloud AI Services Comparison

## AWS - Amazon Bedrock

- Managed access to multiple foundation models.
- Uses AWS IAM for access control.
- Supports managed inference.
- Integrates with existing AWS services.
- Must check regional and cross-region inference settings.

## Microsoft - Microsoft Foundry

- Provides access to models from Microsoft and other providers.
- Supports managed model deployment and inference.
- Provides content safety and security controls.
- Uses Azure identity and access management.
- Deployment type affects data processing location and pricing.

## Google Cloud - Vertex AI (Gemini Models)

- Provides access to Gemini and partner models.
- Supports managed generative AI inference.
- Provides regional and global endpoints.
- Data residency depends on the selected endpoint and configuration.
- Uses Google Cloud identity and access management.

## Comparison for Recruitment & Hiring

Important selection criteria:

1. Data privacy and residency.
2. Model availability in the required region.
3. Cost and token usage.
4. Access control.
5. Model quality.
6. Portability between providers.

## Current Project Choice

AWS Bedrock is our current managed-cloud implementation.

The existing LLMClient wrapper allows the application to
switch between Groq and Bedrock without changing the
resume summarization business logic.

Final provider selection should also consider client
requirements, security policies, model quality and cost.
