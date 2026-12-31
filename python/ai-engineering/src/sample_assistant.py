import logging

from config.settings import settings
from openai import OpenAI

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logging.info(f"settings: {str(settings)}")

def main():
    client = OpenAI(
        base_url=settings.provider_url,
        api_key=settings.provider_api_key
    )

    response = client.chat.completions.create(
        model=settings.provider_model,
        messages=[
            {
                "role": "user",
                "content": "Hello World!"
            }
        ]
    )

    logging.info(f"response: {response.choices[0].message.content}")


if __name__ == "__main__":
    main()
