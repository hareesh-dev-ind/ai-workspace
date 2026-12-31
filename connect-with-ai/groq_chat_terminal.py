import os

from dotenv import load_dotenv
from groq import Groq

MODEL = "openai/gpt-oss-20b"


def main():
    load_dotenv()  # reads the .env file

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise SystemExit("GROQ_API_KEY not found. Check your .env file.")

    client = Groq(api_key=api_key)
    history = []  # lets the model remember earlier messages

    print("Type your message. Type 'exit' or 'quit' to stop.")

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=history,
            )
        except Exception as e:
            print(f"Request failed: {e}")
            history.pop()  # drop the message that failed
            continue

        reply = response.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        print(f"\nAI: {reply}")


if __name__ == "__main__":
    main()