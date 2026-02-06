"""
CHAIN OF RESPONSIBILITY PATTERN - Customer Support Ticket Example

Scenario: A customer support system routes tickets through multiple
levels of support staff. Each level handles what it can, and escalates
what it can't to the next level.
"""

from abc import ABC, abstractmethod


# Support ticket
class Ticket:
    """Represents a customer support ticket"""
    LEVELS = {1: "Basic", 2: "Intermediate", 3: "Expert", 4: "Critical"}

    def __init__(self, title, severity, description=""):
        self.title = title
        self.severity = severity  # 1=Basic, 2=Intermediate, 3=Expert, 4=Critical
        self.description = description
        self.resolved = False
        self.resolved_by = None

    def __str__(self):
        level = self.LEVELS.get(self.severity, "Unknown")
        return f"[{level}] {self.title}"


# Abstract Handler
class SupportHandler(ABC):
    """Base class for all support handlers"""
    def __init__(self, name):
        self.name = name
        self._next = None

    def set_next(self, handler):
        self._next = handler
        return handler

    @abstractmethod
    def can_handle(self, ticket):
        """Check if this handler can resolve the ticket"""
        pass

    def handle(self, ticket):
        if self.can_handle(ticket):
            self.resolve(ticket)
        elif self._next:
            print(f"  {self.name}: Escalating '{ticket.title}' to {self._next.name}")
            self._next.handle(ticket)
        else:
            print(f"  {self.name}: Cannot handle '{ticket.title}' - no further escalation available!")

    def resolve(self, ticket):
        ticket.resolved = True
        ticket.resolved_by = self.name
        print(f"  {self.name}: Resolved '{ticket.title}' ✓")


# Concrete Handlers
class AutomatedBot(SupportHandler):
    """Handles basic issues like password resets and FAQ"""
    def __init__(self):
        super().__init__("AutoBot")

    def can_handle(self, ticket):
        return ticket.severity == 1


class JuniorAgent(SupportHandler):
    """Handles common technical issues"""
    def __init__(self, name):
        super().__init__(name)

    def can_handle(self, ticket):
        return ticket.severity <= 2


class SeniorAgent(SupportHandler):
    """Handles complex technical issues"""
    def __init__(self, name):
        super().__init__(name)

    def can_handle(self, ticket):
        return ticket.severity <= 3


class Manager(SupportHandler):
    """Handles critical issues and escalations"""
    def __init__(self, name):
        super().__init__(name)

    def can_handle(self, ticket):
        return ticket.severity <= 4


# Support System
class SupportSystem:
    """Customer support system that routes tickets through the chain"""
    def __init__(self):
        # Build the chain
        self.bot = AutomatedBot()
        self.junior = JuniorAgent("Agent Sarah")
        self.senior = SeniorAgent("Senior Dev Mike")
        self.manager = Manager("Manager Lisa")

        self.bot.set_next(self.junior).set_next(self.senior).set_next(self.manager)

    def submit_ticket(self, ticket):
        print(f"\nNew ticket: {ticket}")
        self.bot.handle(ticket)
        return ticket


if __name__ == "__main__":
    print("=== Chain of Responsibility - Support Ticket Example ===\n")

    support = SupportSystem()

    # Create test tickets
    tickets = [
        Ticket("Password reset request", 1),
        Ticket("App crashes on login", 2),
        Ticket("Database migration failure", 3),
        Ticket("Production server down - all users affected", 4),
        Ticket("How to change email?", 1),
        Ticket("API rate limiting issue", 3),
    ]

    # Submit all tickets
    for ticket in tickets:
        support.submit_ticket(ticket)

    # Summary
    print("\n" + "=" * 60)
    print("TICKET RESOLUTION SUMMARY")
    print("=" * 60)
    for ticket in tickets:
        status = "✓ Resolved" if ticket.resolved else "✗ Unresolved"
        handler = ticket.resolved_by if ticket.resolved else "N/A"
        print(f"  {status} | {ticket} → {handler}")

    print("\n" + "=" * 60)
    print("\nKey Point: Each ticket starts at the automated bot and")
    print("escalates through the chain until someone can handle it.")
    print("The client (SupportSystem) doesn't need to know which")
    print("handler will ultimately resolve the ticket!")
