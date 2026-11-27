from app.tools import *

print("ASSET TEST")
print(get_asset("AST-1002"))

print()

print("TICKET TEST")
print(get_ticket("INC-2041"))

print()

print("TEAM TEST")
print(list_support_teams())

print()

print("INCIDENT TEST")
print(
    prepare_incident_draft(
        "AST-1002",
        "Screen flickers",
        "High"
    )
)