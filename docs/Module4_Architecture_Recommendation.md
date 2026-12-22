# Module 4 - Cloud Architecture Recommendation

## Project
Recruitment & Hiring - Resume Summarization

## Objective
Build a flexible and secure AI application that generates factual summaries of candidate resumes.

## Recommended Architecture

The application uses an LLMClient abstraction layer to communicate with different AI providers.

Supported providers:
- Groq - Direct API
- AWS Bedrock - Managed cloud AI

The application business logic remains separate from provider-specific implementation.

## Provider Recommendation

AWS Bedrock is the proposed managed-cloud provider for deployment.

Groq can continue to be used for development and testing.

GPT-OSS 20B is the initial model candidate. Model quality, latency and cost should be evaluated before production selection.

## Security

- Follow least-privilege IAM permissions.
- Avoid long-lived cloud credentials.
- Keep API keys and configuration secrets outside Git.
- Encrypt data in transit and at rest.
- Send only necessary resume information.

## Privacy and Data Residency

Before production deployment, verify:
- Model inference region.
- Data processing and storage locations.
- Data retention and logging policies.
- Provider data usage and training policies.
- Applicable client and regulatory requirements.

## Cost Management

- Track actual input and output tokens.
- Estimate costs using current regional pricing.
- Configure AWS budget alerts.
- Monitor usage regularly.

## Portability

The LLMClient wrapper provides common methods for different providers.

Provider-specific differences are handled inside the wrapper, reducing changes to business logic.

## Final Recommendation

Use the existing provider abstraction architecture.

Continue using Groq for development and evaluate AWS Bedrock for managed-cloud deployment.

Finalize the production provider only after validating model quality, cost, security, privacy, regional requirements and client approval.
