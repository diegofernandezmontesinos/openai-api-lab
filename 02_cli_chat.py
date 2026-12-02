import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

MODEL = "openai/gpt-oss-20b"

SYSTEM_PROMPT = (
    "Eres un mentor de AI Engineering. Responde de forma clara, "
    "práctica y directa."
)


def run_cli() -> None:
    # Historical Context acumulado de la sesión
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print(f"Chat con {MODEL} iniciado (escribe 'salir' para terminar)\n")

    while True:
        user_input = input("Tú: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"salir", "exit", "quit"}:
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.3,
            max_tokens=1300,
        )

        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})

        print(f"\nGrok: {reply}")
        print(f"[Tokens acumulados en entrada: {response.usage.prompt_tokens}]\n")


if __name__ == "__main__":
    run_cli()