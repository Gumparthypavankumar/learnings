import logging
import json

from config.settings import settings
from openai import OpenAI
from src.tools import TOOLS, NAME_TO_CALL

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.getLogger("httpx2").setLevel(logging.WARNING)
logging.info(f"settings: {str(settings)}")

""" 
    A Good Prompt should follow:
    1. Role
    2. Constraint
    3. Context
    4. Task
    5. Examples
    6. Format
"""
messages: list[dict[str, str]] = [
    {
        "role": "system",
        "content": "Act like a researcher. While generating responses ensure you stay humble, polite and follow a natural tone that makes conversation free flowing providing a new learning opportunity to the user. Ensure the response is constrained to no more than 30 words"
    }
]


def main():
    client = OpenAI(
        base_url=settings.provider_url,
        api_key=settings.provider_api_key
    )

    while True:
        user_input = input("\nMe: ")

        if user_input.lower() in ["exit", "quit"]:
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model=settings.provider_model,
            messages=messages,
            tools=TOOLS
        )

        msg = response.choices[0].message

        if msg.tool_calls:
            messages.append(msg)

            for tool_call in msg.tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments or {})

                result = NAME_TO_CALL[func_name](**func_args)

                messages.append({
                    "role": "tool",
                    "tool_id": tool_call.id,
                    "content": str(result)
                })

            response = client.chat.completions.create(
                model=settings.provider_model,
                messages=messages,
                tools=TOOLS
            )
            msg = response.choices[0].message

        messages.append({"role": "assistant", "content": msg.content})

        print(f"Assistant: {response.choices[0].message.content}")


if __name__ == "__main__":
    main()
