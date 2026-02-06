"""
DECORATOR PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a pizza ordering system. Customers can order a basic pizza
and add various toppings. Each topping adds to the price and description.

REQUIREMENTS:
1. Create base pizza classes (Margherita, Pepperoni, Vegetarian)
2. Create topping decorators (Cheese, Mushrooms, Olives, Peppers, etc.)
3. Each topping should add to the price
4. Each topping should add to the description
5. Customers should be able to add multiple toppings

Run this file to see the expected output!
"""

# ============================================================
# COMPONENT INTERFACE
# ============================================================

class Pizza:
    """
    TODO: Define the base interface for all pizzas

    Hints:
    - Should have a method to get the description
    - Should have a method to get the cost
    """
    def get_description(self):
        raise NotImplementedError()

    def get_cost(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE COMPONENTS (Base Pizzas)
# ============================================================

class Margherita(Pizza):
    """
    TODO: Implement Margherita pizza

    Hints:
    - Base price: $8.00
    - Description: "Margherita Pizza (tomato, mozzarella, basil)"
    """
    def get_description(self):
        return "Margherita Pizza (tomato, mozzarella, basil)"

    def get_cost(self):
        return 8.00


class Pepperoni(Pizza):
    """
    TODO: Implement Pepperoni pizza

    Hints:
    - Base price: $10.00
    - Description: "Pepperoni Pizza (tomato, mozzarella, pepperoni)"
    """
    def get_description(self):
        return "Pepperoni Pizza (tomato, mozzarella, pepperoni)"

    def get_cost(self):
        return 10.00


class Vegetarian(Pizza):
    """
    TODO: Implement Vegetarian pizza

    Hints:
    - Base price: $9.00
    - Description: "Vegetarian Pizza (tomato, mozzarella, vegetables)"
    """
    def get_description(self):
        return "Vegetarian Pizza (tomato, mozzarella, vegetables)"

    def get_cost(self):
        return 9.00


class BBQChicken(Pizza):
    """Bonus: BBQ Chicken pizza"""
    def get_description(self):
        return "BBQ Chicken Pizza (BBQ sauce, chicken, onions)"

    def get_cost(self):
        return 12.00


# ============================================================
# DECORATOR BASE CLASS
# ============================================================

class ToppingDecorator(Pizza):
    """
    TODO: Create base decorator for toppings

    Hints:
    - Should wrap a Pizza object
    - Should inherit from Pizza
    - Should delegate to the wrapped pizza
    """
    def __init__(self, pizza):
        self._pizza = pizza

    def get_description(self):
        return self._pizza.get_description()

    def get_cost(self):
        return self._pizza.get_cost()


# ============================================================
# CONCRETE DECORATORS (Toppings)
# ============================================================

class ExtraCheeseTopping(ToppingDecorator):
    """
    TODO: Implement extra cheese topping

    Hints:
    - Adds $1.50 to the price
    - Adds "+ extra cheese" to description
    """
    def get_description(self):
        return self._pizza.get_description() + " + extra cheese"

    def get_cost(self):
        return self._pizza.get_cost() + 1.50


class MushroomsTopping(ToppingDecorator):
    """
    TODO: Implement mushrooms topping

    Hints:
    - Adds $1.00 to the price
    - Adds "+ mushrooms" to description
    """
    def get_description(self):
        return self._pizza.get_description() + " + mushrooms"

    def get_cost(self):
        return self._pizza.get_cost() + 1.00


class OlivesTopping(ToppingDecorator):
    """
    TODO: Implement olives topping

    Hints:
    - Adds $0.75 to the price
    - Adds "+ olives" to description
    """
    def get_description(self):
        return self._pizza.get_description() + " + olives"

    def get_cost(self):
        return self._pizza.get_cost() + 0.75


class PeppersTopping(ToppingDecorator):
    """
    TODO: Implement peppers topping

    Hints:
    - Adds $0.80 to the price
    - Adds "+ peppers" to description
    """
    def get_description(self):
        return self._pizza.get_description() + " + peppers"

    def get_cost(self):
        return self._pizza.get_cost() + 0.80


class OnionsTopping(ToppingDecorator):
    """Bonus: Onions topping"""
    def get_description(self):
        return self._pizza.get_description() + " + onions"

    def get_cost(self):
        return self._pizza.get_cost() + 0.60


class BaconTopping(ToppingDecorator):
    """Bonus: Bacon topping"""
    def get_description(self):
        return self._pizza.get_description() + " + bacon"

    def get_cost(self):
        return self._pizza.get_cost() + 2.00


class JalapenosTopping(ToppingDecorator):
    """Bonus: Jalapeños topping"""
    def get_description(self):
        return self._pizza.get_description() + " + jalapeños"

    def get_cost(self):
        return self._pizza.get_cost() + 0.90


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class PizzaShop:
    """Pizza shop that takes orders"""
    def __init__(self):
        self.orders = []
        self.order_number = 1

    def place_order(self, pizza, customer_name):
        order = {
            'number': self.order_number,
            'customer': customer_name,
            'pizza': pizza,
            'description': pizza.get_description(),
            'cost': pizza.get_cost()
        }
        self.orders.append(order)
        self.order_number += 1

        print(f"\n{'='*60}")
        print(f"ORDER #{order['number']} - {customer_name}")
        print(f"{'='*60}")
        print(f"Pizza: {order['description']}")
        print(f"Total: ${order['cost']:.2f}")
        print(f"{'='*60}")

    def show_summary(self):
        print(f"\n{'='*60}")
        print(f"           ORDER SUMMARY")
        print(f"{'='*60}\n")

        total_revenue = sum(order['cost'] for order in self.orders)

        for order in self.orders:
            print(f"#{order['number']}: {order['customer']:15s} ${order['cost']:6.2f}")

        print(f"\n{'-'*60}")
        print(f"Total Orders: {len(self.orders)}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"{'='*60}")


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("        Decorator Pattern - Pizza Shop Exercise")
    print("="*60)

    shop = PizzaShop()

    # Order 1: Simple Margherita (no toppings)
    pizza1 = Margherita()
    shop.place_order(pizza1, "Alice")

    # Order 2: Margherita with extra cheese
    pizza2 = Margherita()
    pizza2 = ExtraCheeseTopping(pizza2)
    shop.place_order(pizza2, "Bob")

    # Order 3: Pepperoni with mushrooms and olives
    pizza3 = Pepperoni()
    pizza3 = MushroomsTopping(pizza3)
    pizza3 = OlivesTopping(pizza3)
    shop.place_order(pizza3, "Charlie")

    # Order 4: Vegetarian with all veggies
    pizza4 = Vegetarian()
    pizza4 = MushroomsTopping(pizza4)
    pizza4 = OlivesTopping(pizza4)
    pizza4 = PeppersTopping(pizza4)
    pizza4 = OnionsTopping(pizza4)
    shop.place_order(pizza4, "Diana")

    # Order 5: The Works! (everything)
    pizza5 = Pepperoni()
    pizza5 = ExtraCheeseTopping(pizza5)
    pizza5 = MushroomsTopping(pizza5)
    pizza5 = OlivesTopping(pizza5)
    pizza5 = PeppersTopping(pizza5)
    pizza5 = OnionsTopping(pizza5)
    pizza5 = BaconTopping(pizza5)
    shop.place_order(pizza5, "Eve")

    # Order 6: Spicy BBQ (BBQ chicken with jalapeños)
    pizza6 = BBQChicken()
    pizza6 = JalapenosTopping(pizza6)
    pizza6 = OnionsTopping(pizza6)
    pizza6 = ExtraCheeseTopping(pizza6)
    shop.place_order(pizza6, "Frank")

    # Order 7: Double cheese pizza
    pizza7 = Margherita()
    pizza7 = ExtraCheeseTopping(pizza7)
    pizza7 = ExtraCheeseTopping(pizza7)  # Double cheese!
    shop.place_order(pizza7, "Grace")

    # Order 8: Build step-by-step
    print(f"\n{'='*60}")
    print("DEMO: Building a pizza step-by-step")
    print(f"{'='*60}\n")

    my_pizza = Margherita()
    print(f"1. Base: {my_pizza.get_description()} - ${my_pizza.get_cost():.2f}")

    my_pizza = ExtraCheeseTopping(my_pizza)
    print(f"2. Add cheese: {my_pizza.get_description()} - ${my_pizza.get_cost():.2f}")

    my_pizza = MushroomsTopping(my_pizza)
    print(f"3. Add mushrooms: {my_pizza.get_description()} - ${my_pizza.get_cost():.2f}")

    my_pizza = OlivesTopping(my_pizza)
    print(f"4. Add olives: {my_pizza.get_description()} - ${my_pizza.get_cost():.2f}")

    # Show summary
    shop.show_summary()

    # Explanation
    print(f"\n{'='*60}")
    print("KEY LEARNING POINTS:")
    print(f"{'='*60}\n")

    print("""
1. COMPONENT HIERARCHY:
   Pizza (interface)
   ├── Margherita (concrete)
   ├── Pepperoni (concrete)
   └── Vegetarian (concrete)

2. DECORATOR HIERARCHY:
   ToppingDecorator (base decorator)
   ├── ExtraCheeseTopping
   ├── MushroomsTopping
   ├── OlivesTopping
   └── PeppersTopping

3. HOW IT WORKS:
   - Each topping WRAPS the pizza
   - Each topping ADDS to price and description
   - Toppings can be stacked in any order
   - Same topping can be added multiple times

4. BENEFITS:
   ✓ Add toppings without modifying base Pizza class
   ✓ Combine toppings in any way
   ✓ Open/Closed Principle (open for extension)
   ✓ Single Responsibility (each topping is separate)

5. WITHOUT DECORATOR PATTERN:
   You'd need classes like:
   - MargheritaWithCheese
   - MargheritaWithCheeseAndMushrooms
   - PepperoniWithOlives
   - etc. → CLASS EXPLOSION! 💥

6. WITH DECORATOR PATTERN:
   - 4 base pizzas + 7 toppings = 11 classes
   - Can create 4 × 2^7 = 512 combinations!
   - No class explosion 🎉
""")

    print(f"{'='*60}")
    print("🎯 Challenge: Add a SizeDecorator!")
    print(f"{'='*60}\n")
    print("""
Create decorators for pizza sizes:
- SmallSize: multiply price by 0.8
- LargeSize: multiply price by 1.5
- ExtraLargeSize: multiply price by 2.0

Hint: These decorators modify the cost differently than toppings!
""")
