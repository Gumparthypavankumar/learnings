import logging

from config.settings import settings
from openai import OpenAI

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.getLogger("httpx2").setLevel(logging.WARNING)
logging.info(f"settings: {str(settings)}")

messages: list[dict[str, str]] = []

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
            messages=messages
        )

        messages.append({"role": "assistant", "content": response.choices[0].message.content})

        print(f"Assistant: {response.choices[0].message.content}")


if __name__ == "__main__":
    main()
