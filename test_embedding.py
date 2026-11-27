from app.ollama_client import get_embedding

vector = get_embedding(
    "Laptop replacement policy"
)

print("Vector length:", len(vector))
print(vector[:5])