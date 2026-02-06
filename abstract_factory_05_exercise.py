"""
ABSTRACT FACTORY PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a restaurant menu system that supports different cuisine types
(Italian, Japanese, Mexican). Each cuisine has a complete meal family:
appetizer, main course, dessert, and beverage.

REQUIREMENTS:
1. Create abstract products (Appetizer, MainCourse, Dessert, Beverage)
2. Create concrete products for each cuisine family
3. Create abstract factory (RestaurantFactory)
4. Create concrete factories (ItalianFactory, JapaneseFactory, MexicanFactory)
5. Create client code that can serve complete meals
6. Demonstrate family consistency

Run this file to see the expected output!
"""

# ============================================================
# ABSTRACT PRODUCTS
# ============================================================

class Appetizer:
    """Abstract product - Appetizer interface"""
    def serve(self):
        raise NotImplementedError()

    def get_price(self):
        raise NotImplementedError()


class MainCourse:
    """Abstract product - Main course interface"""
    def serve(self):
        raise NotImplementedError()

    def get_price(self):
        raise NotImplementedError()


class Dessert:
    """Abstract product - Dessert interface"""
    def serve(self):
        raise NotImplementedError()

    def get_price(self):
        raise NotImplementedError()


class Beverage:
    """Abstract product - Beverage interface"""
    def serve(self):
        raise NotImplementedError()

    def get_price(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - ITALIAN FAMILY
# ============================================================

class BruschettaAppetizer(Appetizer):
    """Italian appetizer"""
    def serve(self):
        return "Bruschetta - Toasted bread with tomatoes, basil, and olive oil"

    def get_price(self):
        return 8.99


class SpaghettiCarbonara(MainCourse):
    """Italian main course"""
    def serve(self):
        return "Spaghetti Carbonara - Pasta with eggs, cheese, and pancetta"

    def get_price(self):
        return 18.99


class Tiramisu(Dessert):
    """Italian dessert"""
    def serve(self):
        return "Tiramisu - Coffee-soaked ladyfingers with mascarpone cream"

    def get_price(self):
        return 9.99


class Espresso(Beverage):
    """Italian beverage"""
    def serve(self):
        return "Espresso - Strong Italian coffee"

    def get_price(self):
        return 3.99


# ============================================================
# CONCRETE PRODUCTS - JAPANESE FAMILY
# ============================================================

class EdamameAppetizer(Appetizer):
    """Japanese appetizer"""
    def serve(self):
        return "Edamame - Steamed soybeans with sea salt"

    def get_price(self):
        return 6.99


class SushiPlatter(MainCourse):
    """Japanese main course"""
    def serve(self):
        return "Sushi Platter - Assorted nigiri and maki rolls"

    def get_price(self):
        return 24.99


class MatchaIceCream(Dessert):
    """Japanese dessert"""
    def serve(self):
        return "Matcha Ice Cream - Green tea flavored ice cream"

    def get_price(self):
        return 7.99


class SakeBeverage(Beverage):
    """Japanese beverage"""
    def serve(self):
        return "Sake - Traditional Japanese rice wine"

    def get_price(self):
        return 12.99


# ============================================================
# CONCRETE PRODUCTS - MEXICAN FAMILY
# ============================================================

class GuacamoleAppetizer(Appetizer):
    """Mexican appetizer"""
    def serve(self):
        return "Guacamole - Fresh avocado dip with tortilla chips"

    def get_price(self):
        return 7.99


class TacosAlPastor(MainCourse):
    """Mexican main course"""
    def serve(self):
        return "Tacos al Pastor - Marinated pork tacos with pineapple"

    def get_price(self):
        return 16.99


class Churros(Dessert):
    """Mexican dessert"""
    def serve(self):
        return "Churros - Fried dough pastry with cinnamon sugar"

    def get_price(self):
        return 6.99


class Horchata(Beverage):
    """Mexican beverage"""
    def serve(self):
        return "Horchata - Sweet rice milk with cinnamon"

    def get_price(self):
        return 4.99


# ============================================================
# ABSTRACT FACTORY
# ============================================================

class RestaurantFactory:
    """Abstract factory for creating meal families"""
    def create_appetizer(self) -> Appetizer:
        raise NotImplementedError()

    def create_main_course(self) -> MainCourse:
        raise NotImplementedError()

    def create_dessert(self) -> Dessert:
        raise NotImplementedError()

    def create_beverage(self) -> Beverage:
        raise NotImplementedError()

    def get_cuisine_type(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE FACTORIES
# ============================================================

class ItalianRestaurantFactory(RestaurantFactory):
    """Factory for creating Italian meal family"""
    def create_appetizer(self) -> Appetizer:
        return BruschettaAppetizer()

    def create_main_course(self) -> MainCourse:
        return SpaghettiCarbonara()

    def create_dessert(self) -> Dessert:
        return Tiramisu()

    def create_beverage(self) -> Beverage:
        return Espresso()

    def get_cuisine_type(self):
        return "Italian"


class JapaneseRestaurantFactory(RestaurantFactory):
    """Factory for creating Japanese meal family"""
    def create_appetizer(self) -> Appetizer:
        return EdamameAppetizer()

    def create_main_course(self) -> MainCourse:
        return SushiPlatter()

    def create_dessert(self) -> Dessert:
        return MatchaIceCream()

    def create_beverage(self) -> Beverage:
        return SakeBeverage()

    def get_cuisine_type(self):
        return "Japanese"


class MexicanRestaurantFactory(RestaurantFactory):
    """Factory for creating Mexican meal family"""
    def create_appetizer(self) -> Appetizer:
        return GuacamoleAppetizer()

    def create_main_course(self) -> MainCourse:
        return TacosAlPastor()

    def create_dessert(self) -> Dessert:
        return Churros()

    def create_beverage(self) -> Beverage:
        return Horchata()

    def get_cuisine_type(self):
        return "Mexican"


# ============================================================
# CLIENT CODE
# ============================================================

class Restaurant:
    """Client - serves complete meals using factory"""
    def __init__(self, factory: RestaurantFactory):
        self.factory = factory
        self.cuisine = factory.get_cuisine_type()
        self.appetizer = None
        self.main_course = None
        self.dessert = None
        self.beverage = None

    def prepare_meal(self):
        """Prepare a complete meal"""
        self.appetizer = self.factory.create_appetizer()
        self.main_course = self.factory.create_main_course()
        self.dessert = self.factory.create_dessert()
        self.beverage = self.factory.create_beverage()

    def serve_meal(self):
        """Serve the complete meal"""
        print(f"\n{self.cuisine} Restaurant - Complete Meal")
        print("="*60)
        print(f"Appetizer:   {self.appetizer.serve()}")
        print(f"             ${self.appetizer.get_price():.2f}")
        print(f"\nMain Course: {self.main_course.serve()}")
        print(f"             ${self.main_course.get_price():.2f}")
        print(f"\nDessert:     {self.dessert.serve()}")
        print(f"             ${self.dessert.get_price():.2f}")
        print(f"\nBeverage:    {self.beverage.serve()}")
        print(f"             ${self.beverage.get_price():.2f}")

        total = (self.appetizer.get_price() +
                 self.main_course.get_price() +
                 self.dessert.get_price() +
                 self.beverage.get_price())
        print(f"\nTotal:       ${total:.2f}")

    def get_total_price(self):
        """Calculate total meal price"""
        return (self.appetizer.get_price() +
                self.main_course.get_price() +
                self.dessert.get_price() +
                self.beverage.get_price())


class RestaurantChain:
    """Restaurant chain that manages multiple cuisine types"""
    def __init__(self):
        self.restaurants = {
            "italian": ItalianRestaurantFactory(),
            "japanese": JapaneseRestaurantFactory(),
            "mexican": MexicanRestaurantFactory()
        }

    def get_restaurant(self, cuisine_type: str) -> RestaurantFactory:
        """Get factory for specific cuisine"""
        cuisine_lower = cuisine_type.lower()
        if cuisine_lower in self.restaurants:
            return self.restaurants[cuisine_lower]
        raise ValueError(f"Cuisine '{cuisine_type}' not available")

    def list_cuisines(self):
        """List available cuisines"""
        return list(self.restaurants.keys())


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("   Abstract Factory Pattern - Restaurant Menu Exercise")
    print("="*70)

    # Test 1: Serve meals from different restaurants
    print("\n" + "="*70)
    print("TEST 1: Different Cuisine Families")
    print("="*70)

    # Italian restaurant
    italian_rest = Restaurant(ItalianRestaurantFactory())
    italian_rest.prepare_meal()
    italian_rest.serve_meal()

    # Japanese restaurant
    japanese_rest = Restaurant(JapaneseRestaurantFactory())
    japanese_rest.prepare_meal()
    japanese_rest.serve_meal()

    # Mexican restaurant
    mexican_rest = Restaurant(MexicanRestaurantFactory())
    mexican_rest.prepare_meal()
    mexican_rest.serve_meal()

    # Test 2: Restaurant chain
    print("\n\n" + "="*70)
    print("TEST 2: Restaurant Chain")
    print("="*70)

    chain = RestaurantChain()
    print(f"Available cuisines: {', '.join(chain.list_cuisines())}")

    print("\nCustomer orders Italian:")
    factory = chain.get_restaurant("italian")
    restaurant = Restaurant(factory)
    restaurant.prepare_meal()
    restaurant.serve_meal()

    # Test 3: Compare prices
    print("\n\n" + "="*70)
    print("TEST 3: Price Comparison")
    print("="*70)

    restaurants = [
        ("Italian", Restaurant(ItalianRestaurantFactory())),
        ("Japanese", Restaurant(JapaneseRestaurantFactory())),
        ("Mexican", Restaurant(MexicanRestaurantFactory()))
    ]

    print("Complete meal prices:")
    for cuisine, rest in restaurants:
        rest.prepare_meal()
        total = rest.get_total_price()
        print(f"  {cuisine:10} - ${total:.2f}")

    # Test 4: Family consistency demonstration
    print("\n\n" + "="*70)
    print("TEST 4: Family Consistency")
    print("="*70)

    print("\nConsistent Italian Meal (GOOD):")
    italian_factory = ItalianRestaurantFactory()
    print(f"  Appetizer: {italian_factory.create_appetizer().serve()}")
    print(f"  Main:      {italian_factory.create_main_course().serve()}")
    print(f"  Dessert:   {italian_factory.create_dessert().serve()}")
    print(f"  Beverage:  {italian_factory.create_beverage().serve()}")
    print("  Result: All dishes match Italian theme!")

    print("\nMixed Cuisines (BAD - Don't do this!):")
    print("  Appetizer: Bruschetta (Italian)")
    print("  Main:      Sushi (Japanese)")
    print("  Dessert:   Churros (Mexican)")
    print("  Beverage:  Espresso (Italian)")
    print("  Result: Confusing and inconsistent meal!")

    # Test 5: Menu variations
    print("\n\n" + "="*70)
    print("TEST 5: Create Multiple Orders")
    print("="*70)

    def create_order(factory: RestaurantFactory, table_number: int):
        """Create and display an order"""
        rest = Restaurant(factory)
        rest.prepare_meal()
        cuisine = rest.cuisine
        total = rest.get_total_price()
        print(f"Table {table_number}: {cuisine} meal - ${total:.2f}")

    print("\nRestaurant orders:")
    create_order(ItalianRestaurantFactory(), 1)
    create_order(JapaneseRestaurantFactory(), 2)
    create_order(MexicanRestaurantFactory(), 3)
    create_order(ItalianRestaurantFactory(), 4)

    # Test 6: Special menu
    print("\n\n" + "="*70)
    print("TEST 6: Build Custom Tasting Menu")
    print("="*70)

    def tasting_menu(factories: list):
        """Create a tasting menu with items from different cuisines"""
        print("\nInternational Tasting Menu:")
        print("(Using different factories - for demonstration only)")
        print("-"*60)

        items = []
        for i, factory in enumerate(factories, 1):
            rest = Restaurant(factory)
            rest.prepare_meal()
            cuisine = rest.cuisine

            if i == 1:
                items.append(f"Course {i}: {rest.appetizer.serve()} ({cuisine})")
            elif i == 2:
                items.append(f"Course {i}: {rest.main_course.serve()} ({cuisine})")
            elif i == 3:
                items.append(f"Course {i}: {rest.dessert.serve()} ({cuisine})")

        for item in items:
            print(item)

    tasting_menu([
        ItalianRestaurantFactory(),
        JapaneseRestaurantFactory(),
        MexicanRestaurantFactory()
    ])

    print("\n\n" + "="*70)
    print("KEY LEARNING POINTS:")
    print("="*70)
    print("""
1. ABSTRACT FACTORY BENEFITS:
   - Creates complete meal families
   - Ensures all dishes match cuisine theme
   - Easy to add new cuisines
   - Client code works with any cuisine

2. FAMILY CONSISTENCY:
   - Italian factory creates only Italian dishes
   - Can't accidentally mix Japanese sushi with Italian tiramisu
   - Type system ensures correctness

3. FLEXIBILITY:
   - Change one line to switch entire cuisine
   - Add new cuisine without changing client code
   - Support multiple restaurants simultaneously

4. REAL-WORLD USAGE:
   - Restaurant POS systems
   - Food delivery apps (cuisine filters)
   - Recipe websites (meal planning)
   - Catering services (themed menus)

5. EXTENSIBILITY:
   - Easy to add: FrenchRestaurantFactory
   - Easy to add: create_side_dish() method
   - Existing code continues working

6. PRICE CALCULATION:
   - Each product knows its price
   - Easy to calculate meal totals
   - Can compare cuisine prices

7. WITHOUT ABSTRACT FACTORY:
   meal = [
       BruschettaAppetizer(),
       SushiPlatter(),        # Oops! Wrong cuisine
       Churros(),             # Oops! Another wrong cuisine
       Espresso()
   ]
   # Result: Inconsistent meal

8. WITH ABSTRACT FACTORY:
   factory = ItalianRestaurantFactory()
   restaurant = Restaurant(factory)
   restaurant.prepare_meal()
   # Result: All Italian - guaranteed consistency!
""")

    print("\n" + "="*70)
    print("CHALLENGE:")
    print("="*70)
    print("""
Extend the restaurant system with:

1. Add French Cuisine:
   - Appetizer: French Onion Soup
   - Main: Coq au Vin
   - Dessert: Crème Brûlée
   - Beverage: Wine

2. Add Dietary Options:
   - VegetarianItalianFactory
   - VeganJapaneseFactory
   - GlutenFreeMexicanFactory

3. Add More Courses:
   - Soup
   - Salad
   - Side dish

4. Add Special Features:
   - Spice level (mild, medium, hot)
   - Portion size (small, regular, large)
   - Preparation time
   - Calories and nutrition info

5. Menu Builder:
   - Build custom menus mixing cuisines
   - Apply discounts and promotions
   - Generate receipts

Try implementing these features!
""")

    print("\n" + "="*70)
    print("SOLUTION NOTES:")
    print("="*70)
    print("""
This exercise demonstrates:

1. PRODUCT FAMILIES:
   - Each cuisine is a family of related products
   - All products in a family share common theme

2. ABSTRACT FACTORY STRUCTURE:
   - Abstract products define interface
   - Concrete products implement specific items
   - Abstract factory defines creation methods
   - Concrete factories create family members

3. CLIENT BENEFITS:
   - Restaurant class doesn't know specific dishes
   - Works with any cuisine through abstract interface
   - Easy to switch cuisines at runtime

4. CONSISTENCY GUARANTEE:
   - Factory ensures all dishes match cuisine
   - Type safety prevents mixing incompatible items

This pattern is perfect for systems that need to create
families of related objects while ensuring they work together!
""")
