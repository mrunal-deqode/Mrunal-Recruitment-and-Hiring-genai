import json
from groq import Groq
from dotenv import load_dotenv
applications = {
    "C101": "Resume Viewed",
    "C102": "Shortlisted",
    "C103": "Not Shortlisted"
}


def get_application_status(candidate_id):
    return applications.get(candidate_id, "Application not found")


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_application_status",
            "description": "Get the application status of a candidate using their candidate ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "candidate_id": {
                        "type": "string",
                        "description": "The unique ID of the candidate."
                    }
                },
                "required": ["candidate_id"]
            }
        }
    }
]

load_dotenv()
client = Groq()

messages = [
    {
        "role": "user",
        "content": "What is the application status of candidate C101?"
    }
]

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

message = response.choices[0].message

print("Tool call requested by LLM:")
print(message.tool_calls)

if message.tool_calls:
    messages.append(message)

    for tool_call in message.tool_calls:
        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if function_name == "get_application_status":
            result = get_application_status(**arguments)
        else:
            raise ValueError("Unknown tool requested")

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        })

        print("\nPython function executed:")
        print(result)

    final_response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    print("\nFinal response from LLM:")
    print(final_response.choices[0].message.content)
