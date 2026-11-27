from app.ollama_client import chat

answer = chat(
    "What is an IT support ticket?"
)

print("\nAI RESPONSE:\n")
print(answer)
