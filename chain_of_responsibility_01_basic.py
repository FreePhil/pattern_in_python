"""
CHAIN OF RESPONSIBILITY PATTERN - Basic Tutorial Example

The Chain of Responsibility Pattern lets you pass requests along a chain
of handlers. Each handler decides either to process the request or to
pass it along to the next handler in the chain.

Real-world analogy: When you call customer support, your call goes through
different levels - automated system, junior agent, senior agent, manager -
until someone can handle your issue.
"""

from abc import ABC, abstractmethod


# Handler - Abstract base class
class Handler(ABC):
    """Base handler that defines the chain interface"""
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        """Set the next handler in the chain"""
        self._next_handler = handler
        return handler  # Allow chaining: h1.set_next(h2).set_next(h3)

    @abstractmethod
    def handle(self, request):
        """Process the request or pass to next handler"""
        pass


# Concrete Handler 1 - Handles small amounts
class SmallPurchaseHandler(Handler):
    """Can approve purchases up to $100"""
    def handle(self, amount):
        if amount <= 100:
            print(f"  SmallPurchaseHandler: Approved ${amount:.2f} ✓")
            return True
        elif self._next_handler:
            print(f"  SmallPurchaseHandler: ${amount:.2f} exceeds my limit, passing up...")
            return self._next_handler.handle(amount)
        else:
            print(f"  SmallPurchaseHandler: ${amount:.2f} - No one can approve this!")
            return False


# Concrete Handler 2 - Handles medium amounts
class MediumPurchaseHandler(Handler):
    """Can approve purchases up to $1,000"""
    def handle(self, amount):
        if amount <= 1000:
            print(f"  MediumPurchaseHandler: Approved ${amount:.2f} ✓")
            return True
        elif self._next_handler:
            print(f"  MediumPurchaseHandler: ${amount:.2f} exceeds my limit, passing up...")
            return self._next_handler.handle(amount)
        else:
            print(f"  MediumPurchaseHandler: ${amount:.2f} - No one can approve this!")
            return False


# Concrete Handler 3 - Handles large amounts
class LargePurchaseHandler(Handler):
    """Can approve purchases up to $10,000"""
    def handle(self, amount):
        if amount <= 10000:
            print(f"  LargePurchaseHandler: Approved ${amount:.2f} ✓")
            return True
        elif self._next_handler:
            print(f"  LargePurchaseHandler: ${amount:.2f} exceeds my limit, passing up...")
            return self._next_handler.handle(amount)
        else:
            print(f"  LargePurchaseHandler: ${amount:.2f} - No one can approve this!")
            return False


if __name__ == "__main__":
    print("=== Chain of Responsibility - Basic Example ===\n")

    # Build the chain: Small -> Medium -> Large
    small = SmallPurchaseHandler()
    medium = MediumPurchaseHandler()
    large = LargePurchaseHandler()

    small.set_next(medium).set_next(large)

    # Test with different amounts
    test_amounts = [50, 500, 5000, 50000]

    for amount in test_amounts:
        print(f"\nPurchase request: ${amount:.2f}")
        result = small.handle(amount)
        if not result:
            print("  ✗ Purchase DENIED - exceeds all approval limits")
        print("-" * 50)
