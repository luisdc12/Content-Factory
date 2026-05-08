import requests


OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "llama3.2:3b"


def build_script(story: str):

    prompt = f"""
Convierte esta historia REAL de Reddit en una narración viral para TikTok y YouTube Shorts.

OBJETIVO:
- Mantener TODA la historia
- Mejorar la tensión
- Mejorar la retención
- Agregar un hook MUY fuerte al inicio
- Hacer que parezca narrada por humano
- Hacerla aterradora e inmersiva
- Mantener duración aproximada de 60-90 segundos

REGLAS:
- NO resumir demasiado
- NO eliminar partes importantes
- NO usar emojis
- NO usar instrucciones
- NO usar títulos
- NO usar timestamps
- NO usar formato JSON
- SOLO devolver texto limpio para narración

ESTILO:
- Frases cortas
- Mucha tensión
- Suspenso constante
- Narración natural
- Final inquietante

Historia:
{story}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code != 200:
        raise Exception(
            f"Ollama error: {response.text}"
        )

    content = response.json()["response"].strip()

    return content