import time
import random


class RateLimitError(Exception):
    pass


attempts = 0
max_retries = 3


def call_llm():
    global attempts
    attempts += 1

    print(f"Attempt {attempts}")

    if attempts == 1:
        raise RateLimitError("Too many requests")

    if attempts == 2:
        raise TimeoutError("LLM request timed out")

    return "Resume summary generated successfully"


for attempt in range(max_retries):
    try:
        result = call_llm()
        print(result)
        break

    except (TimeoutError, RateLimitError) as error:
        print(f"Request failed: {error}")

        if attempt < max_retries - 1:
            wait_time = (2 ** attempt) + random.uniform(0, 1)
            print(f"Retrying after {wait_time} seconds...")
            time.sleep(wait_time)

        else:
            print("Maximum retries reached. Request failed.")
