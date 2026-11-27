import requests

from app.config import (
    OLLAMA_BASE_URL,
    CHAT_MODEL,
    EMBED_MODEL
)


def chat(prompt: str):
    """
    Send prompt to chat model.
    """

    url = f"{OLLAMA_BASE_URL}/api/generate"

    payload = {
        "model": CHAT_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()["response"]


def get_embedding(text: str):
    """
    Generate embeddings using nomic-embed-text.
    """

    url = f"{OLLAMA_BASE_URL}/api/embeddings"

    payload = {
        "model": EMBED_MODEL,
        "prompt": text
    }

    response = requests.post(
        url,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    return data["embedding"]