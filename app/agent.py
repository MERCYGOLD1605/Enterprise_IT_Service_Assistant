import re

from app.tools import (
    get_asset,
    get_ticket,
    list_support_teams,
    prepare_incident_draft
)

from app.knowledge import (
    search_it_guide
)

from app.ollama_client import chat


def run_agent(message):

    trace = []

    message_lower = message.lower()

    # Asset lookup
    asset_match = re.search(
        r"AST-\d+",
        message,
        re.IGNORECASE,
    )

    if asset_match:

        asset_tag = (
            asset_match.group()
            .upper()
        )

        result = get_asset(asset_tag)

        trace.append(
            {
                "tool": "get_asset",
                "result": asset_tag
            }
        )

        return {
            "answer": str(result),
            "trace": trace
        }

    # Ticket lookup
    ticket_match = re.search(
        r"INC-\d+",
        message,
        re.IGNORECASE,
    )

    if ticket_match:

        ticket_id = (
            ticket_match.group()
            .upper()
        )

        result = get_ticket(ticket_id)

        trace.append(
            {
                "tool": "get_ticket",
                "result": ticket_id
            }
        )

        return {
            "answer": str(result),
            "trace": trace
        }

    # Team lookup
    if "support team" in message_lower:

        result = list_support_teams()

        trace.append(
            {
                "tool": "list_support_teams",
                "result": "All Teams"
            }
        )

        return {
            "answer": str(result),
            "trace": trace
        }

    # Policy lookup
    if any(
        word in message_lower
        for word in [
            "policy",
            "vpn",
            "software",
            "stolen",
            "replacement",
            "escalation"
        ]
    ):

        results = search_it_guide(message)

        section = results[0]

        trace.append(
            {
                "tool": "search_it_guide",
                "result": section["title"]
            }
        )

        return {
            "answer":
                f"Source: {section['title']}\n\n"
                f"{section['content']}",
            "trace": trace
        }

    # Default Chat
    answer = chat(message)

    return {
        "answer": answer,
        "trace": trace
    }