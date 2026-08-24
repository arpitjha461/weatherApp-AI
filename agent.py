from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from tools import get_weather, tools_schema
from prompts import SYSTEM_PROMPT

# Point the OpenAI client to Groq's servers instead
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def run_agent(user_message: str) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=tools_schema
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        city = eval(tool_call.function.arguments)["city"]
        result = get_weather(city)

        messages.append(msg)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": str(result)
        })

        final_response = client.chat.completions.create(
        model="openai/gpt-oss-120b",   # ✅ updated
        messages=messages
        )
        return final_response.choices[0].message.content

    return msg.content