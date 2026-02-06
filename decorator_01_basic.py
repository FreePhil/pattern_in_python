"""
DECORATOR PATTERN - Basic Tutorial Example

The Decorator Pattern allows you to add new functionality to an object
dynamically without altering its structure. It wraps the original object
and provides additional behavior.

Real-world analogy: Decorating a Christmas tree. The tree is the base,
and you add decorations (lights, ornaments, tinsel) without changing
the tree itself. Each decoration wraps the tree and adds new features.

Key Concept: Decorators and the original object share the same interface.
"""

# ============================================================
# COMPONENT INTERFACE
# ============================================================

class Coffee:
    """Base component interface - defines what all coffees can do"""
    def cost(self):
        raise NotImplementedError()

    def description(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE COMPONENT
# ============================================================

class SimpleCoffee(Coffee):
    """Concrete component - the basic object we'll decorate"""
    def cost(self):
        return 2.0

    def description(self):
        return "Simple Coffee"


# ============================================================
# DECORATOR BASE CLASS
# ============================================================

class CoffeeDecorator(Coffee):
    """
    Base decorator class - wraps a Coffee object

    This is the key to the pattern:
    - It IS-A Coffee (inherits from Coffee)
    - It HAS-A Coffee (wraps a coffee object)
    """
    def __init__(self, coffee):
        self._coffee = coffee  # Wrapped object

    def cost(self):
        return self._coffee.cost()

    def description(self):
        return self._coffee.description()


# ============================================================
# CONCRETE DECORATORS
# ============================================================

class MilkDecorator(CoffeeDecorator):
    """Concrete decorator - adds milk to coffee"""
    def cost(self):
        return self._coffee.cost() + 0.5

    def description(self):
        return self._coffee.description() + ", Milk"


class SugarDecorator(CoffeeDecorator):
    """Concrete decorator - adds sugar to coffee"""
    def cost(self):
        return self._coffee.cost() + 0.2

    def description(self):
        return self._coffee.description() + ", Sugar"


class WhipDecorator(CoffeeDecorator):
    """Concrete decorator - adds whipped cream to coffee"""
    def cost(self):
        return self._coffee.cost() + 0.7

    def description(self):
        return self._coffee.description() + ", Whipped Cream"


class VanillaDecorator(CoffeeDecorator):
    """Concrete decorator - adds vanilla syrup to coffee"""
    def cost(self):
        return self._coffee.cost() + 0.6

    def description(self):
        return self._coffee.description() + ", Vanilla Syrup"


# ============================================================
# CLIENT CODE
# ============================================================

def print_coffee_info(coffee, order_name):
    """Helper function to display coffee information"""
    print(f"{order_name}:")
    print(f"  Description: {coffee.description()}")
    print(f"  Cost: ${coffee.cost():.2f}")
    print()


if __name__ == "__main__":
    print("=== Decorator Pattern - Basic Coffee Shop Example ===\n")

    # Order 1: Simple coffee (no decorators)
    print("ORDER 1: Basic coffee")
    print("-" * 50)
    coffee1 = SimpleCoffee()
    print_coffee_info(coffee1, "Simple Coffee")

    # Order 2: Coffee with milk (one decorator)
    print("ORDER 2: Coffee with milk")
    print("-" * 50)
    coffee2 = SimpleCoffee()
    coffee2 = MilkDecorator(coffee2)  # Wrap with milk
    print_coffee_info(coffee2, "Coffee with Milk")

    # Order 3: Coffee with milk and sugar (two decorators)
    print("ORDER 3: Coffee with milk and sugar")
    print("-" * 50)
    coffee3 = SimpleCoffee()
    coffee3 = MilkDecorator(coffee3)   # Wrap with milk
    coffee3 = SugarDecorator(coffee3)  # Wrap with sugar
    print_coffee_info(coffee3, "Coffee with Milk and Sugar")

    # Order 4: Fancy coffee (multiple decorators)
    print("ORDER 4: Fancy coffee with everything!")
    print("-" * 50)
    coffee4 = SimpleCoffee()
    coffee4 = MilkDecorator(coffee4)
    coffee4 = SugarDecorator(coffee4)
    coffee4 = WhipDecorator(coffee4)
    coffee4 = VanillaDecorator(coffee4)
    print_coffee_info(coffee4, "Deluxe Coffee")

    # Order 5: Double milk coffee (same decorator twice)
    print("ORDER 5: Coffee with double milk")
    print("-" * 50)
    coffee5 = SimpleCoffee()
    coffee5 = MilkDecorator(coffee5)   # First milk
    coffee5 = MilkDecorator(coffee5)   # Second milk (extra milk!)
    coffee5 = SugarDecorator(coffee5)
    print_coffee_info(coffee5, "Extra Milky Coffee")

    # Alternative syntax - more readable
    print("ORDER 6: Alternative wrapping syntax")
    print("-" * 50)
    coffee6 = VanillaDecorator(
                WhipDecorator(
                    MilkDecorator(
                        SimpleCoffee()
                    )
                )
              )
    print_coffee_info(coffee6, "Vanilla Latte with Whip")

    print("=" * 50)
    print("\n🔑 KEY CONCEPTS:")
    print("=" * 50)
    print("\n1. Each decorator WRAPS the coffee object")
    print("2. Each decorator ADDS functionality (cost + description)")
    print("3. You can stack decorators in any order")
    print("4. The base object (SimpleCoffee) is never modified")
    print("5. All decorators share the same interface (Coffee)")
    print("\n6. Decorator Pattern Structure:")
    print("   SimpleCoffee → MilkDecorator → SugarDecorator → WhipDecorator")
    print("   Each layer adds its own behavior")
