"""
Command Pattern - Exercise: Restaurant Order System
===================================================

EXERCISE OBJECTIVE:
Implement a restaurant order management system using the Command pattern.
This exercise will test your understanding of:
- Command encapsulation
- Undo/redo functionality
- Macro commands (orders with multiple items)
- Command queuing (kitchen order queue)
- State management

SCENARIO:
You're building a restaurant POS (Point of Sale) system. Waiters take orders,
kitchen prepares them, and the system must support:
- Adding items to an order
- Removing items (undo)
- Sending entire orders to kitchen
- Kitchen viewing order queue
- Marking orders as complete

REQUIREMENTS:
1. Implement all TODO sections
2. Support at least 4 different menu items
3. Implement proper undo functionality
4. Create an order queue for the kitchen
5. Handle order completion
"""

from abc import ABC, abstractmethod
from typing import List, Dict
from datetime import datetime
from enum import Enum


# ============================================================================
# RECEIVER - Kitchen (prepares the food)
# ============================================================================

class Kitchen:
    """
    The kitchen that prepares food items.
    This is one of the receivers in the Command pattern.
    """

    def __init__(self):
        self.orders_in_progress: List[str] = []

    def prepare_burger(self):
        """Prepare a burger."""
        print("   [Kitchen] Grilling burger... 🍔")
        return "Burger"

    def prepare_pizza(self):
        """Prepare a pizza."""
        print("   [Kitchen] Baking pizza... 🍕")
        return "Pizza"

    def prepare_salad(self):
        """Prepare a salad."""
        print("   [Kitchen] Tossing salad... 🥗")
        return "Salad"

    def prepare_drink(self, drink_name: str):
        """Prepare a drink."""
        print(f"   [Kitchen] Pouring {drink_name}... 🥤")
        return drink_name

    def cancel_item(self, item_name: str):
        """Cancel an item (undo preparation)."""
        print(f"   [Kitchen] Canceling {item_name}...")


# ============================================================================
# RECEIVER - Order (keeps track of items)
# ============================================================================

class OrderStatus(Enum):
    """Status of an order."""
    PENDING = "pending"
    IN_KITCHEN = "in_kitchen"
    READY = "ready"
    SERVED = "served"


class Order:
    """
    Represents a customer order.
    Another receiver that maintains order state.
    """

    def __init__(self, order_id: int, table_number: int):
        self.order_id = order_id
        self.table_number = table_number
        self.items: List[str] = []
        self.status = OrderStatus.PENDING
        self.timestamp = datetime.now()

    def add_item(self, item: str):
        """Add an item to the order."""
        self.items.append(item)
        print(f"   [Order #{self.order_id}] Added: {item}")

    def remove_item(self, item: str):
        """Remove an item from the order."""
        if item in self.items:
            self.items.remove(item)
            print(f"   [Order #{self.order_id}] Removed: {item}")
        else:
            print(f"   [Order #{self.order_id}] Item not found: {item}")

    def get_items(self) -> List[str]:
        """Get all items in the order."""
        return self.items.copy()

    def set_status(self, status: OrderStatus):
        """Update order status."""
        self.status = status
        print(f"   [Order #{self.order_id}] Status: {status.value}")

    def display(self):
        """Display the order details."""
        print(f"\n   Order #{self.order_id} - Table {self.table_number}")
        print(f"   Status: {self.status.value}")
        print(f"   Items: {', '.join(self.items) if self.items else '(empty)'}")


# ============================================================================
# COMMAND INTERFACE
# ============================================================================

class Command(ABC):
    """Abstract base class for all commands."""

    @abstractmethod
    def execute(self):
        """Execute the command."""
        pass

    @abstractmethod
    def undo(self):
        """Undo the command."""
        pass


# ============================================================================
# TODO #1: IMPLEMENT CONCRETE COMMANDS FOR MENU ITEMS
# ============================================================================
# Instructions:
# - Create command classes for: BurgerCommand, PizzaCommand, SaladCommand, DrinkCommand
# - Each command should:
#   * Take Kitchen and Order as constructor parameters
#   * execute() should call kitchen.prepare_X() and order.add_item()
#   * undo() should call kitchen.cancel_item() and order.remove_item()
# - DrinkCommand should also take drink_name as a parameter

class BurgerCommand(Command):
    """
    TODO: Implement command to add a burger to an order.

    Hints:
    - Store kitchen and order references
    - In execute(): prepare burger in kitchen, add to order
    - In undo(): cancel burger in kitchen, remove from order
    """

    def __init__(self, kitchen: Kitchen, order: Order):
        # TODO: Initialize kitchen and order
        pass

    def execute(self):
        # TODO: Prepare burger and add to order
        pass

    def undo(self):
        # TODO: Cancel burger and remove from order
        pass


class PizzaCommand(Command):
    """TODO: Implement command to add a pizza to an order."""

    def __init__(self, kitchen: Kitchen, order: Order):
        # TODO: Initialize kitchen and order
        pass

    def execute(self):
        # TODO: Prepare pizza and add to order
        pass

    def undo(self):
        # TODO: Cancel pizza and remove from order
        pass


class SaladCommand(Command):
    """TODO: Implement command to add a salad to an order."""

    def __init__(self, kitchen: Kitchen, order: Order):
        # TODO: Initialize kitchen and order
        pass

    def execute(self):
        # TODO: Prepare salad and add to order
        pass

    def undo(self):
        # TODO: Cancel salad and remove from order
        pass


class DrinkCommand(Command):
    """TODO: Implement command to add a drink to an order."""

    def __init__(self, kitchen: Kitchen, order: Order, drink_name: str):
        # TODO: Initialize kitchen, order, and drink_name
        pass

    def execute(self):
        # TODO: Prepare drink and add to order
        pass

    def undo(self):
        # TODO: Cancel drink and remove from order
        pass


# ============================================================================
# TODO #2: IMPLEMENT MACRO COMMAND FOR COMPLETE ORDERS
# ============================================================================

class CompleteOrderCommand(Command):
    """
    Macro command that sends an entire order to the kitchen.

    TODO: Implement this command to:
    - Execute all item commands in the order
    - Change order status to IN_KITCHEN
    - Undo should cancel the entire order
    """

    def __init__(self, order: Order, item_commands: List[Command]):
        # TODO: Store order and item_commands
        pass

    def execute(self):
        # TODO: Execute all item commands and set order status to IN_KITCHEN
        pass

    def undo(self):
        # TODO: Undo all item commands in reverse order and set status back to PENDING
        pass


# ============================================================================
# TODO #3: IMPLEMENT INVOKER - WAITER
# ============================================================================

class Waiter:
    """
    The invoker that takes orders and sends them to the kitchen.

    TODO: Implement command history and undo/redo functionality.
    """

    def __init__(self, name: str):
        self.name = name
        # TODO: Initialize command history list
        # TODO: Initialize current_position for undo/redo tracking

    def take_order(self, command: Command):
        """
        Execute a command (add item to order).

        TODO:
        - Execute the command
        - Add to history
        - Update current_position
        - Clear redo history if in middle of stack
        """
        pass

    def undo_last(self):
        """
        Undo the last command.

        TODO:
        - Check if undo is possible
        - Call undo on current command
        - Decrement current_position
        """
        pass

    def redo_last(self):
        """
        Redo the last undone command.

        TODO:
        - Check if redo is possible
        - Increment current_position
        - Execute command at current_position
        """
        pass

    def can_undo(self) -> bool:
        """TODO: Return True if undo is possible."""
        pass

    def can_redo(self) -> bool:
        """TODO: Return True if redo is possible."""
        pass


# ============================================================================
# TODO #4: IMPLEMENT KITCHEN QUEUE SYSTEM
# ============================================================================

class KitchenQueue:
    """
    Manages the queue of orders in the kitchen.

    TODO: Implement order queue with FIFO processing.
    """

    def __init__(self):
        # TODO: Initialize queue list
        pass

    def add_order(self, order: Order):
        """
        Add an order to the kitchen queue.

        TODO: Add order to queue and print confirmation
        """
        pass

    def get_next_order(self) -> Order:
        """
        Get the next order to prepare.

        TODO: Remove and return first order from queue (FIFO)
        """
        pass

    def mark_complete(self, order: Order):
        """
        Mark an order as ready.

        TODO: Set order status to READY
        """
        pass

    def display_queue(self):
        """
        Display all orders in the queue.

        TODO: Print all orders with their details
        """
        pass


# ============================================================================
# SOLUTION SECTION (Uncomment to see working implementation)
# ============================================================================

# When you're done with your implementation or need help, uncomment this section
# to see a working solution:

"""
# SOLUTION - BurgerCommand
class BurgerCommand(Command):
    def __init__(self, kitchen: Kitchen, order: Order):
        self.kitchen = kitchen
        self.order = order
        self.item_name = "Burger"

    def execute(self):
        self.kitchen.prepare_burger()
        self.order.add_item(self.item_name)

    def undo(self):
        self.kitchen.cancel_item(self.item_name)
        self.order.remove_item(self.item_name)


# SOLUTION - PizzaCommand
class PizzaCommand(Command):
    def __init__(self, kitchen: Kitchen, order: Order):
        self.kitchen = kitchen
        self.order = order
        self.item_name = "Pizza"

    def execute(self):
        self.kitchen.prepare_pizza()
        self.order.add_item(self.item_name)

    def undo(self):
        self.kitchen.cancel_item(self.item_name)
        self.order.remove_item(self.item_name)


# SOLUTION - SaladCommand
class SaladCommand(Command):
    def __init__(self, kitchen: Kitchen, order: Order):
        self.kitchen = kitchen
        self.order = order
        self.item_name = "Salad"

    def execute(self):
        self.kitchen.prepare_salad()
        self.order.add_item(self.item_name)

    def undo(self):
        self.kitchen.cancel_item(self.item_name)
        self.order.remove_item(self.item_name)


# SOLUTION - DrinkCommand
class DrinkCommand(Command):
    def __init__(self, kitchen: Kitchen, order: Order, drink_name: str):
        self.kitchen = kitchen
        self.order = order
        self.drink_name = drink_name

    def execute(self):
        self.kitchen.prepare_drink(self.drink_name)
        self.order.add_item(self.drink_name)

    def undo(self):
        self.kitchen.cancel_item(self.drink_name)
        self.order.remove_item(self.drink_name)


# SOLUTION - CompleteOrderCommand
class CompleteOrderCommand(Command):
    def __init__(self, order: Order, item_commands: List[Command]):
        self.order = order
        self.item_commands = item_commands

    def execute(self):
        print(f"\n>>> Sending Order #{self.order.order_id} to Kitchen <<<")
        for command in self.item_commands:
            command.execute()
        self.order.set_status(OrderStatus.IN_KITCHEN)

    def undo(self):
        print(f"\n>>> Canceling Order #{self.order.order_id} <<<")
        for command in reversed(self.item_commands):
            command.undo()
        self.order.set_status(OrderStatus.PENDING)


# SOLUTION - Waiter
class Waiter:
    def __init__(self, name: str):
        self.name = name
        self.history: List[Command] = []
        self.current_position = -1

    def take_order(self, command: Command):
        # Clear redo history if in middle of stack
        if self.current_position < len(self.history) - 1:
            self.history = self.history[:self.current_position + 1]

        command.execute()
        self.history.append(command)
        self.current_position += 1

    def undo_last(self):
        if not self.can_undo():
            print(f"[{self.name}] Nothing to undo!")
            return

        print(f"\n[{self.name}] Undoing last action...")
        self.history[self.current_position].undo()
        self.current_position -= 1

    def redo_last(self):
        if not self.can_redo():
            print(f"[{self.name}] Nothing to redo!")
            return

        self.current_position += 1
        print(f"\n[{self.name}] Redoing action...")
        self.history[self.current_position].execute()

    def can_undo(self) -> bool:
        return self.current_position >= 0

    def can_redo(self) -> bool:
        return self.current_position < len(self.history) - 1


# SOLUTION - KitchenQueue
class KitchenQueue:
    def __init__(self):
        self.queue: List[Order] = []

    def add_order(self, order: Order):
        self.queue.append(order)
        print(f"\n[Kitchen Queue] Order #{order.order_id} added to queue")

    def get_next_order(self) -> Order:
        if not self.queue:
            print("[Kitchen Queue] No orders in queue")
            return None

        order = self.queue.pop(0)
        print(f"\n[Kitchen Queue] Processing Order #{order.order_id}")
        return order

    def mark_complete(self, order: Order):
        order.set_status(OrderStatus.READY)
        print(f"[Kitchen Queue] Order #{order.order_id} is ready!")

    def display_queue(self):
        print("\n" + "=" * 50)
        print("KITCHEN QUEUE")
        print("=" * 50)
        if not self.queue:
            print("(empty)")
        else:
            for i, order in enumerate(self.queue, 1):
                print(f"{i}. Order #{order.order_id} - Table {order.table_number}")
                print(f"   Items: {', '.join(order.items)}")
        print("=" * 50)
"""


# ============================================================================
# TEST YOUR IMPLEMENTATION
# ============================================================================

def main():
    """
    Test the restaurant order system.

    After implementing all TODOs, uncomment the test code below.
    """

    print("=" * 70)
    print("COMMAND PATTERN EXERCISE - Restaurant Order System")
    print("=" * 70)

    # TODO: Uncomment and test your implementation

    """
    # Create shared resources
    kitchen = Kitchen()
    kitchen_queue = KitchenQueue()
    waiter = Waiter("Alice")

    print("\n--- SCENARIO 1: Taking an order ---")
    # Create order for table 1
    order1 = Order(order_id=1, table_number=1)

    # Customer orders burger and drink
    waiter.take_order(BurgerCommand(kitchen, order1))
    waiter.take_order(DrinkCommand(kitchen, order1, "Coke"))

    # Display order
    order1.display()

    print("\n--- SCENARIO 2: Customer changes mind (undo) ---")
    # Customer doesn't want the drink
    waiter.undo_last()
    order1.display()

    print("\n--- SCENARIO 3: Customer adds more items ---")
    # Customer adds pizza and salad
    waiter.take_order(PizzaCommand(kitchen, order1))
    waiter.take_order(SaladCommand(kitchen, order1))
    order1.display()

    print("\n--- SCENARIO 4: Send order to kitchen ---")
    # Create complete order command
    complete_order = CompleteOrderCommand(order1, [
        BurgerCommand(kitchen, Order(1, 1)),
        PizzaCommand(kitchen, Order(1, 1)),
        SaladCommand(kitchen, Order(1, 1))
    ])

    # Add to kitchen queue
    kitchen_queue.add_order(order1)
    kitchen_queue.display_queue()

    print("\n--- SCENARIO 5: Kitchen processes order ---")
    next_order = kitchen_queue.get_next_order()
    if next_order:
        next_order.display()
        kitchen_queue.mark_complete(next_order)

    print("\n--- SCENARIO 6: Multiple orders ---")
    order2 = Order(order_id=2, table_number=2)
    waiter.take_order(PizzaCommand(kitchen, order2))
    waiter.take_order(DrinkCommand(kitchen, order2, "Sprite"))
    kitchen_queue.add_order(order2)

    order3 = Order(order_id=3, table_number=3)
    waiter.take_order(BurgerCommand(kitchen, order3))
    waiter.take_order(SaladCommand(kitchen, order3))
    waiter.take_order(DrinkCommand(kitchen, order3, "Water"))
    kitchen_queue.add_order(order3)

    kitchen_queue.display_queue()

    print("\n" + "=" * 70)
    print("EXERCISE COMPLETE!")
    print("=" * 70)
    """

    print("\nTODO: Implement all classes and uncomment test code above")


if __name__ == "__main__":
    main()


# ============================================================================
# EXERCISE CHECKLIST
# ============================================================================
"""
Complete these tasks:

[ ] TODO #1: Implement BurgerCommand, PizzaCommand, SaladCommand, DrinkCommand
    - Each command should have kitchen and order references
    - execute() prepares item and adds to order
    - undo() cancels item and removes from order

[ ] TODO #2: Implement CompleteOrderCommand (macro command)
    - Executes all item commands
    - Changes order status
    - Supports undo for entire order

[ ] TODO #3: Implement Waiter class (invoker)
    - Maintains command history
    - Supports undo/redo
    - Manages current position in history

[ ] TODO #4: Implement KitchenQueue
    - FIFO queue for orders
    - Add/remove orders
    - Display queue status

[ ] BONUS: Add more features
    - Order priority (VIP customers)
    - Order modifications after sending to kitchen
    - Order totals and pricing
    - Multiple waiters
    - Kitchen stations (grill, salad bar, etc.)

LEARNING OBJECTIVES:
- Understand command encapsulation
- Implement undo/redo with history
- Create macro commands
- Build command queues
- Manage state in commands
"""
