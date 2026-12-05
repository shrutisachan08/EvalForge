
from app.providers.factory import get_provider


def main():

    provider = get_provider("ollama")

    response = provider.generate_response(
        prompt="What is 2 + 2? Answer in one sentence.",
        system_prompt="You are a concise assistant.",
        temperature=0.0,
        max_tokens=100
    )

    print("\nLLM Response:")
    print(response)


if __name__ == "__main__":
    main()
