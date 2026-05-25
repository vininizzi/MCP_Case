import requests
from tools.temperature import get_temperature
from tools.tasks import get_tasks
print("ARQUIVO CERTO EXECUTOU")

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_llm(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "qwen3.5:9b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]


def agent(user_message):

    tool_prompt = f"""
    Você é um agente.

    Ferramentas disponíveis:

    - temperature:
      retorna temperatura atual

    - tasks:
      retorna lista de tarefas

    Responda APENAS com os nomes das ferramentas.

    Exemplos:
    temperature
    tasks
    temperature,tasks

    Sem explicações.

    Mensagem do usuário:
    {user_message}
    """

    tools = ask_llm(tool_prompt).strip().lower()

    print(f"[Tools escolhidas]: {tools}")

    results = []

    if "temperature" in tools:

        temp_result = get_temperature()

        results.append(
            f"Temperatura: {temp_result}"
        )

    if "tasks" in tools:

        task_result = get_tasks()

        results.append(
            f"Tarefas: {task_result}"
        )

    if not results:

        results.append(
            "Nenhuma ferramenta encontrada."
        )

    result = "\n".join(results)

    final_prompt = f"""
    Usuário: {user_message}

    Resultado da ferramenta:
    {result}

    Gere uma resposta amigável.
    """

    return ask_llm(final_prompt)


while True:
    user = input("Você: ")

    response = agent(user)

    print("\nAgente:", response)