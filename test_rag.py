from app.knowledge import search_it_guide

results = search_it_guide(
    "What is the laptop replacement policy?"
)

print("\nRESULT:\n")

for item in results:
    print(item["title"])
    print("-" * 40)
    print(item["content"])