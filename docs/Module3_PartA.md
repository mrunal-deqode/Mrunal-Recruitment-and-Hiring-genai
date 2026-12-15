# Module 3 - Part A: LLM APIs

## Overview

This part focuses on integrating hosted Large Language Models (LLMs) into the Recruitment & Hiring application using APIs.

The implementation uses:

- Groq API as the LLM provider.
- GPT-OSS-20B as the selected model.
- Python for application-side logic.
- Pydantic for structured output validation.

## Implemented Features

1. Normal LLM API calls.
2. Streaming responses.
3. Structured JSON output.
4. Tool calling for candidate application status.
5. Timeout and rate-limit retry simulation.
6. Token usage tracking.
7. API cost estimation.
8. Reusable LLM client wrapper.

## 1. Normal API Calls

Implemented in `exercises/basic_chat.py`.

- Sends messages to the Groq API.
- Uses system and user message roles.
- Configures temperature and maximum completion tokens.
- Receives the complete response after generation finishes.

## 2. Streaming Responses

Implemented in `exercises/streaming_chat.py`.

- Enables streaming using `stream=True`.
- Receives the response in smaller chunks.
- Displays each chunk as it arrives.
- Measures Time to First Token (TTFT).
- Measures total response time.

Streaming improves the user experience because users can start reading the response without waiting for the entire generation to finish.

## 3. Structured Output

Implemented in:

- `exercises/structured_output.py`
- `exercises/test_llm_client.py`

The goal is to receive resume summaries in a predictable JSON format instead of free-form text.

A Pydantic model defines the expected structure:

- candidate_name: string
- experience: string
- technical_skills: list of strings
- education: string
- projects: list of strings

### Validation

- The API is requested to return JSON.
- Python parses the JSON response.
- Pydantic validates the response against the expected model.
- Invalid JSON or incorrect field types are detected and handled.

Important: JSON mode does not guarantee that the response follows our exact schema. Pydantic performs that validation.

Pydantic validates structure and types, not whether the resume information is factually correct.

## 4. Tool Calling

Implemented in `exercises/tool_calling.py`.

The application demonstrates tool calling using a simple Recruitment & Hiring example.

### Tool: get_application_status

Input:

- candidate_id

Output:

- Candidate's application status.

Example:

- C101 → Resume Viewed
- C102 → Shortlisted
- C103 → Not Shortlisted

### Execution Flow

1. The application sends the available tool definition to the LLM.
2. The LLM requests the tool when needed.
3. Python checks the requested function and its arguments.
4. Python executes the approved function.
5. The result is sent back to the LLM.
6. The LLM generates the final response.

### Tool Limitations and Safety

- Uses synthetic, in-memory application data.
- Supports read-only status lookup.
- Does not connect to a real database.
- Does not update application statuses.
- Does not send emails or make hiring decisions.
- Only the approved tool function is executed.

## 5. Error Handling and Retries

Implemented in `exercises/retry_handling.py`.

The exercise demonstrates handling two temporary API failures:

- Rate limit error.
- Timeout error.

### Retry Strategy

- Maximum of 3 attempts.
- Exponential backoff.
- Random jitter added to the waiting time.
- Successful response returned when an attempt succeeds.

The exercise simulates rate-limit and timeout errors to demonstrate retry behavior. It does not trigger actual Groq API errors.

### Important Considerations

- Temporary errors may be retried.
- Permanent errors should not be retried unnecessarily.
- Retry attempts should be limited.
- Operations with side effects need protection against duplicate execution.

For example, retrying an operation that sends an email could send the same email multiple times. Such operations need idempotency protection.

## 6. Token Usage and Cost Tracking

Implemented in:

- `exercises/token_cost_tracking.py`
- `exercises/llm_client.py`

The LLM API response provides token usage information.

We track:

- Input tokens (prompt tokens).
- Output tokens (completion tokens).
- Total tokens.

### Cost Calculation

Cost is estimated using the input and output token rates per million tokens.

Formula:

Input Cost = (Input Tokens / 1,000,000) × Input Rate

Output Cost = (Output Tokens / 1,000,000) × Output Rate

Total Cost = Input Cost + Output Cost

### Usage Logging

The application uses the wrapper's usage-tracking and logging methods to save usage information. The current structured-output test demonstrates this logging.

`data/api_usage_log.json`

Each log entry contains:

- Timestamp.
- Model name.
- Input, output, and total tokens.
- Estimated input, output, and total cost.

Note: The rates currently used are illustrative values from the earlier model evaluation exercise, not verified current provider prices.

## 7. Reusable LLM Client

Implemented in `exercises/llm_client.py`.

The `LLMClient` class provides reusable methods for interacting with the LLM API.

### Available Methods

| Method              | Purpose                           |
| ------------------- | --------------------------------- |
| `chat()`            | Sends a normal chat request.      |
| `stream_chat()`     | Sends a streaming request.        |
| `structured_chat()` | Requests structured JSON output.  |
| `get_token_usage()` | Extracts token usage information. |
| `calculate_cost()`  | Estimates API cost.               |
| `log_usage()`       | Saves usage and cost information. |

### Provider Configuration

The wrapper accepts a provider parameter.

Currently:

- `groq` is supported.
- Unsupported providers raise a `ValueError`.

The implementation still uses the Groq SDK internally. The provider parameter prepares the interface for future extension; it does not mean multiple providers are currently supported.

## 8. Design Decisions

1. **Model selection:** GPT-OSS-20B is used based on the earlier comparison of cost, latency, and response quality.
2. **Reusable wrapper:** Common API operations are grouped into the `LLMClient` class to avoid repeating API integration logic.
3. **Structured validation:** Pydantic validates the structure and data types of resume summaries.
4. **Controlled tool execution:** Python validates and executes approved tools instead of allowing the LLM to perform application operations directly.
5. **Retry handling:** Retry behavior is demonstrated using simulated rate-limit and timeout errors, with bounded retries and exponential backoff with jitter.
6. **Usage tracking:** Token usage and estimated costs are logged for monitoring API consumption.
7. **Provider configuration:** The wrapper separates the application-facing interface from direct API calls, while the current implementation remains Groq-specific.
