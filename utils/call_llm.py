from openai import OpenAI
from dotenv import load_dotenv

# import anthropic
import os


load_dotenv()


def call_llm(prompt: str) -> str:
    client = OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),  # Your Anthropic API key
        base_url=os.getenv("DEEPSEEK_BASE_URL"),  # Anthropic's API endpoint
    )

    response = client.chat.completions.create(
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
        model=os.getenv("DEEPSEEK_MODEL"),
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    test_prompt = "Hello, how are you?"
    response = call_llm(test_prompt)
    print(f"Test successful. Response: {response}")
