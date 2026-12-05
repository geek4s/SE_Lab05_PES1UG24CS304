"""Support ticket tracker.

Create tickets with a priority and category, assign them to agents, update
their status, search and report on them, and persist them to a JSON file.
"""

import json
import logging

TICKETS = {}

logger = logging.getLogger(__name__)


def create_ticket(
    title, description, reporter, priority="medium", category="general"
):
    """Create a ticket, store it in TICKETS and return it.

    Returns None when no title is given.
    """
    if not title:
        return None
    ticket_id = str(len(TICKETS) + 1)
    ticket = {
        "id": ticket_id,
        "title": title,
        "description": description,
        "priority": priority,
        "category": category,
        "status": "open",
        "reporter": reporter,
        "assignee": None,
    }
    TICKETS[ticket_id] = ticket
    logger.info("Created ticket %s for %s", ticket_id, reporter)
    return ticket


def assign_ticket(ticket_id, agent, notify=False):
    """Assign an agent to a ticket; return False if the id is unknown."""
    if ticket_id not in TICKETS:
        return False
    TICKETS[ticket_id]["assignee"] = agent
    if notify:
        logger.info("Notified %s about ticket %s", agent, ticket_id)
    return True


def update_status(ticket_id, status):
    """Update a ticket's status; return None if the id is unknown."""
    if ticket_id not in TICKETS:
        return None
    TICKETS[ticket_id]["status"] = status
    return TICKETS[ticket_id]


def search_tickets(status=None, priority=None):
    """Return the tickets matching the given status and/or priority."""
    results = []
    for ticket in TICKETS.values():
        if status is not None and ticket["status"] != status:
            continue
        if priority and ticket["priority"] != priority:
            continue
        results.append(ticket)
    return results


def save_tickets(path="tickets.json"):
    """Write all tickets to ``path`` as JSON."""
    with open(path, "w", encoding="utf-8") as file:
        file.write(json.dumps(TICKETS))


def load_tickets(path="tickets.json"):
    """Load tickets from ``path`` into TICKETS, replacing current contents."""
    with open(path, "r", encoding="utf-8") as file:
        TICKETS.clear()
        TICKETS.update(json.loads(file.read()))


def print_ticket_report():
    """Print a short one-line-per-ticket report."""
    print("Support Tickets")
    if not TICKETS:
        print("No tickets yet")
    for ticket_id, ticket in TICKETS.items():
        print(ticket_id, ticket["title"], ticket["status"])


def close_ticket(ticket_id):
    """Mark a ticket closed. Return True, or False if the id is unknown."""
    if ticket_id not in TICKETS:
        return False
    TICKETS[ticket_id]["status"] = "closed"
    return True


def is_open(ticket_id):
    """Return True if the ticket exists and is open or in progress."""
    if ticket_id not in TICKETS:
        return False
    return TICKETS[ticket_id]["status"] in ("open", "in_progress")


def main():
    """Run a short demonstration of the tracker."""
    logging.basicConfig(level=logging.INFO)
    create_ticket(
        "Cannot sign in", "Password reset link fails", "alex@example.com"
    )
    create_ticket(
        "Billing question", "Charged twice", "lee@example.com", "high"
    )
    assign_ticket("1", "agent-01", notify=True)
    update_status("1", "in_progress")
    print_ticket_report()
    logger.info("Tickets created: %s", len(TICKETS))
    print("Ticket 1 open?", is_open("1"))
    ticket_id = input("Ticket id to close (Enter to skip): ")
    if ticket_id:
        if close_ticket(ticket_id):
            print(f"Ticket {ticket_id} closed")
        else:
            print(f"No ticket with id {ticket_id}")
    save_tickets()


if __name__ == "__main__":
    main()
