import uuid


ASSETS = {
    "AST-1001": {
        "device": "Dell Latitude 5440",
        "employee": "Nisha Rao",
        "department": "Finance",
        "status": "In service"
    },
    "AST-1002": {
        "device": "HP EliteBook 840",
        "employee": "Arjun Mehta",
        "department": "Engineering",
        "status": "In service"
    },
    "AST-1003": {
        "device": "Lenovo ThinkPad T14",
        "employee": "Maya Sen",
        "department": "Operations",
        "status": "Under repair"
    },
    "AST-1004": {
        "device": "Dell Precision 3581",
        "employee": "Kabir Das",
        "department": "Engineering",
        "status": "In service"
    }
}


TICKETS = {
    "INC-2041": {
        "category": "Laptop display",
        "priority": "High",
        "status": "In progress",
        "team": "Endpoint Support"
    },
    "INC-2042": {
        "category": "VPN access",
        "priority": "Medium",
        "status": "Waiting for user",
        "team": "Network Support"
    },
    "INC-2043": {
        "category": "Printer issue",
        "priority": "Low",
        "status": "Resolved",
        "team": "Workplace Technology"
    },
    "INC-2044": {
        "category": "Email access",
        "priority": "High",
        "status": "Open",
        "team": "Identity Support"
    }
}


SUPPORT_TEAMS = {
    "Endpoint Support": "Laptops, desktops, monitors and peripherals",
    "Network Support": "VPN, Wi‑Fi, connectivity and network access",
    "Identity Support": "Account access, passwords and authentication",
    "Workplace Technology": "Printers, meeting rooms and collaboration devices"
}


def get_asset(asset_tag):
    return ASSETS.get(
        asset_tag.upper(),
        {"error": "Asset not found"}
    )


def get_ticket(ticket_id):
    return TICKETS.get(
        ticket_id.upper(),
        {"error": "Ticket not found"}
    )


def list_support_teams():
    return SUPPORT_TEAMS


def prepare_incident_draft(
    asset_tag,
    issue_description,
    priority
):
    if not asset_tag.strip():
        raise ValueError(
            "Asset tag is required"
        )

    if not issue_description.strip():
        raise ValueError(
            "Issue description is required"
        )

    if asset_tag.upper() not in ASSETS:
        raise ValueError(
            "Unknown asset"
        )

    draft_id = (
        "DRAFT-"
        + str(uuid.uuid4())[:8].upper()
    )

    return {
        "draft_id": draft_id,
        "asset": asset_tag.upper(),
        "priority": priority,
        "issue": issue_description,
        "status": "Awaiting Human Review"
    }