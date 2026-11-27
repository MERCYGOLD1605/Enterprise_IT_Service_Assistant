from app.agent import run_agent

tests = [
    "Show details for AST-1002",
    "What is the status of INC-2041?",
    "What is the laptop replacement policy?",
    "List support teams",
    "Hello"
]

for question in tests:

    print("\n" + "=" * 60)
    print("QUESTION:")
    print(question)

    result = run_agent(question)

    print("\nRESULT:")
    print(result)