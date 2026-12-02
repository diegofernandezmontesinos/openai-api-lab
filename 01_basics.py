import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)


MODEL = "openai/gpt-oss-20b"


def ask_model(
    user_prompt: str,
    system_prompt: str = "Eres un asistente técnico conciso y directo.",
    temperature: float = 0.7,
    max_tokens: int = 200,
) -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )

    choice = response.choices[0]
    usage = response.usage

    print(f"--- [temp={temperature} | max_tokens={max_tokens} | stop={choice.finish_reason}] ---")
    print(choice.message.content)
    print(
        f"\n[Tokens -> entrada: {usage.prompt_tokens}, "
        f"salida: {usage.completion_tokens}, total: {usage.total_tokens}]\n"
    )


if __name__ == "__main__":
    prompt = "Dame un eslogan de una frase para una herramienta de despliegue continuo con ArgoCD. (usa solo 10 palabras)"

    print("=== EXPERIMENTO 1: COMPARATIVA DE TEMPERATURA ===\n")
    for temp in [0.0, 0.7, 1.3]:
        ask_model(
            user_prompt=prompt,
            system_prompt="Eres un especialista en DevOps y marketing técnico.",
            temperature=temp,
            max_tokens=400,
        )

    print("=== EXPERIMENTO 2: LÍMITE DE MAX_TOKENS (CORTE DURO) ===\n")
    ask_model(
        user_prompt="Explica en detalle cómo funciona el flujo GitOps de ArgoCD en Kubernetes.(usa maximo 600 caracteres)",
        temperature=0.2,
        max_tokens=635,  # Forzamos un corte temprano para observar finish_reason="length"
    )