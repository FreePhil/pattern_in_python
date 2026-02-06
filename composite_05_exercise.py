"""
Composite Pattern - Exercise: Restaurant Menu System

EXERCISE: Implement a menu system for a restaurant where individual menu items
and sub-menus (categories) can be treated uniformly. This is a classic example
used in the Gang of Four Design Patterns book.

REQUIREMENTS:
1. Individual menu items (leaves) have: name, description, price, vegetarian flag
2. Sub-menus (composites) can contain items and other sub-menus
3. All components support:
   - print(): Display the menu structure
   - get_price(): Calculate total/individual price
   - get_vegetarian_items(): Find all vegetarian options
   - search(): Find items by name
4. Implement operations that work uniformly on both items and menus

MENU STRUCTURE TO IMPLEMENT:
Restaurant Menu
├── Breakfast Menu
│   ├── Pancakes ($8.99)
│   ├── Waffles ($9.99)
│   └── Omelette ($10.99)
├── Lunch Menu
│   ├── Sandwiches
│   │   ├── BLT ($7.99)
│   │   ├── Club Sandwich ($9.99)
│   │   └── Veggie Wrap ($8.99, vegetarian)
│   └── Soup ($5.99)
└── Dinner Menu
    ├── Appetizers
    │   ├── Spring Rolls ($6.99, vegetarian)
    │   └── Wings ($8.99)
    ├── Main Course
    │   ├── Steak ($24.99)
    │   ├── Salmon ($22.99)
    │   └── Vegetarian Pasta ($16.99, vegetarian)
    └── Desserts
        ├── Chocolate Cake ($6.99)
        └── Ice Cream ($4.99, vegetarian)

BONUS CHALLENGES:
1. Add allergen information to items
2. Implement a combo meal that groups items with a discount
3. Add a special "daily specials" menu that rotates
4. Calculate total calories across menu sections
5. Implement portion sizes (small, medium, large) with price multipliers
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from enum import Enum


# TODO: Implement the MenuComponent abstract base class
# Hint: This should define the interface for both MenuItem and Menu

class MenuComponent(ABC):
    """
    YOUR CODE HERE: Define the abstract interface for menu components.

    Required methods:
    - __init__(self, name: str, description: str = "")
    - print(self, indent: int = 0) -> None
    - get_price(self) -> float
    - get_vegetarian_items(self) -> List['MenuComponent']
    - search(self, name: str) -> List['MenuComponent']

    Optional methods for composites (default implementation should raise NotImplementedError):
    - add(self, component: 'MenuComponent') -> None
    - remove(self, component: 'MenuComponent') -> None
    - get_child(self, index: int) -> 'MenuComponent'
    """
    pass


# TODO: Implement the MenuItem class (Leaf)
# Hint: This represents individual menu items that cannot have children

class MenuItem(MenuComponent):
    """
    YOUR CODE HERE: Implement the leaf class for individual menu items.

    Additional attributes:
    - price: float
    - vegetarian: bool = False

    Implementation tips:
    - print() should display: name, description, price, and vegetarian status
    - get_price() returns the item's price
    - get_vegetarian_items() returns [self] if vegetarian, [] otherwise
    - search() returns [self] if name matches (case-insensitive)
    """
    pass


# TODO: Implement the Menu class (Composite)
# Hint: This represents sub-menus that can contain items and other sub-menus

class Menu(MenuComponent):
    """
    YOUR CODE HERE: Implement the composite class for sub-menus.

    Additional attributes:
    - _children: List[MenuComponent] = []

    Implementation tips:
    - print() should display menu name, description, then recursively print children
    - get_price() should sum prices of all children recursively
    - get_vegetarian_items() should collect vegetarian items from all children
    - search() should search recursively through all children
    - Implement add(), remove(), get_child() for managing children
    """
    pass


# ============================================================================
# BONUS CHALLENGE 1: Allergen Information
# ============================================================================

class Allergen(Enum):
    """Common food allergens."""
    DAIRY = "Dairy"
    EGGS = "Eggs"
    FISH = "Fish"
    SHELLFISH = "Shellfish"
    TREE_NUTS = "Tree Nuts"
    PEANUTS = "Peanuts"
    WHEAT = "Wheat"
    SOY = "Soy"


# TODO: Extend MenuItem to include allergen information
# Hint: Add allergens: List[Allergen] parameter and get_allergens() method


# ============================================================================
# BONUS CHALLENGE 2: Combo Meals
# ============================================================================

# TODO: Implement a ComboMeal class that groups items with a discount
# Hint: Inherits from Menu but overrides get_price() to apply discount

class ComboMeal(Menu):
    """
    YOUR CODE HERE: Combo meal with discount.

    Additional attributes:
    - discount_percent: float (e.g., 10.0 for 10% off)

    Override get_price() to apply discount to total.
    """
    pass


# ============================================================================
# BONUS CHALLENGE 3: Daily Specials
# ============================================================================

# TODO: Implement a DailySpecial class for rotating specials
# Hint: Could include day of week, limited availability, etc.


# ============================================================================
# BONUS CHALLENGE 4: Calorie Tracking
# ============================================================================

# TODO: Extend MenuItem to include calories
# TODO: Add get_total_calories() method to MenuComponent interface


# ============================================================================
# BONUS CHALLENGE 5: Portion Sizes
# ============================================================================

class PortionSize(Enum):
    """Portion sizes with price multipliers."""
    SMALL = ("Small", 0.8)
    MEDIUM = ("Medium", 1.0)
    LARGE = ("Large", 1.3)

    def __init__(self, display_name: str, multiplier: float):
        self.display_name = display_name
        self.multiplier = multiplier


# TODO: Create PortionedMenuItem class that supports different portion sizes
# Hint: Store base_price and current portion_size


# ============================================================================
# TEST FUNCTIONS
# ============================================================================

def test_basic_menu():
    """Test basic menu functionality."""
    print("=" * 70)
    print("TEST 1: BASIC MENU STRUCTURE")
    print("=" * 70)

    # TODO: Create the restaurant menu structure as specified above
    # Hint: Start with a root "Restaurant Menu", add breakfast, lunch, dinner

    # restaurant_menu = Menu("Restaurant Menu", "All day dining")
    # ... add your menu structure here

    # TODO: Print the complete menu
    # restaurant_menu.print()

    print("\nTODO: Implement the menu structure and uncomment these tests")


def test_price_calculation():
    """Test recursive price calculation."""
    print("\n" + "=" * 70)
    print("TEST 2: PRICE CALCULATION")
    print("=" * 70)

    # TODO: Test price calculation at different levels
    # print(f"Breakfast menu total: ${breakfast_menu.get_price():.2f}")
    # print(f"Sandwiches submenu total: ${sandwiches_menu.get_price():.2f}")
    # print(f"Single item: ${pancakes.get_price():.2f}")

    print("\nTODO: Implement price calculation tests")


def test_vegetarian_search():
    """Test finding vegetarian items."""
    print("\n" + "=" * 70)
    print("TEST 3: VEGETARIAN ITEMS SEARCH")
    print("=" * 70)

    # TODO: Test finding all vegetarian items
    # vegetarian_items = restaurant_menu.get_vegetarian_items()
    # print(f"\nFound {len(vegetarian_items)} vegetarian items:")
    # for item in vegetarian_items:
    #     item.print()

    print("\nTODO: Implement vegetarian search test")


def test_name_search():
    """Test searching by name."""
    print("\n" + "=" * 70)
    print("TEST 4: NAME SEARCH")
    print("=" * 70)

    # TODO: Test searching for items by name
    # results = restaurant_menu.search("wrap")
    # print(f"\nSearch for 'wrap' found {len(results)} items:")
    # for item in results:
    #     item.print()

    print("\nTODO: Implement name search test")


def test_dynamic_modification():
    """Test adding and removing items dynamically."""
    print("\n" + "=" * 70)
    print("TEST 5: DYNAMIC MODIFICATION")
    print("=" * 70)

    # TODO: Test adding new items to menu
    # TODO: Test removing items from menu
    # TODO: Display menu before and after modifications

    print("\nTODO: Implement dynamic modification test")


def test_bonus_challenges():
    """Test bonus challenge implementations."""
    print("\n" + "=" * 70)
    print("BONUS CHALLENGES")
    print("=" * 70)

    # TODO: Test allergen information
    print("\n1. Allergen Information:")
    print("   TODO: Implement and test allergen tracking")

    # TODO: Test combo meals
    print("\n2. Combo Meals:")
    print("   TODO: Implement and test combo meals with discounts")

    # TODO: Test daily specials
    print("\n3. Daily Specials:")
    print("   TODO: Implement and test daily specials")

    # TODO: Test calorie tracking
    print("\n4. Calorie Tracking:")
    print("   TODO: Implement and test calorie calculations")

    # TODO: Test portion sizes
    print("\n5. Portion Sizes:")
    print("   TODO: Implement and test different portion sizes")


# ============================================================================
# SOLUTION HINTS
# ============================================================================

def show_hints():
    """Display hints for implementing the exercise."""
    print("\n" + "=" * 70)
    print("IMPLEMENTATION HINTS")
    print("=" * 70)

    print("""
1. MenuComponent (Abstract Base):
   - Define common interface for both MenuItem and Menu
   - Use @abstractmethod for methods that must be implemented
   - Provide default implementations that raise NotImplementedError for
     composite operations (add, remove, get_child)

2. MenuItem (Leaf):
   - Store: name, description, price, vegetarian flag
   - print(): Show all item details with indentation
   - get_price(): Simply return self.price
   - get_vegetarian_items(): Return [self] if vegetarian, else []
   - search(): Compare name (case-insensitive), return [self] or []

3. Menu (Composite):
   - Store: name, description, list of children
   - add()/remove(): Manage children list
   - print(): Display menu header, then call print() on each child with indent+1
   - get_price(): Sum get_price() for all children (recursive)
   - get_vegetarian_items(): Collect from all children (recursive)
   - search(): Check self.name, then search all children (recursive)

4. Key Pattern Concepts:
   - Uniform interface: Same methods work on leaves and composites
   - Recursive operations: Composites delegate to children
   - Tree traversal: Use indentation to show hierarchy
   - Transparent composition: Client code doesn't need to distinguish types

5. Testing Strategy:
   - Start with single items (leaves)
   - Create simple menus with items
   - Build nested menus (menus containing menus)
   - Test operations at different levels
   - Verify recursive calculations work correctly
    """)


# ============================================================================
# MAIN FUNCTION
# ============================================================================

def main():
    """Main function to run all tests."""
    print("\n" + "=" * 70)
    print("COMPOSITE PATTERN - MENU SYSTEM EXERCISE")
    print("=" * 70)
    print("\nImplement a restaurant menu system using the Composite pattern.")
    print("See the requirements at the top of this file.")

    # Show hints
    show_hints()

    # Run tests
    test_basic_menu()
    test_price_calculation()
    test_vegetarian_search()
    test_name_search()
    test_dynamic_modification()
    test_bonus_challenges()

    print("\n" + "=" * 70)
    print("EXERCISE OBJECTIVES:")
    print("=" * 70)
    print("1. Understand how to model hierarchical data with Composite pattern")
    print("2. Implement uniform interface for leaves and composites")
    print("3. Practice recursive operations (price sum, search, filtering)")
    print("4. Learn tree traversal and display techniques")
    print("5. Experience the benefits of treating objects uniformly")

    print("\n" + "=" * 70)
    print("EXTENSION IDEAS:")
    print("=" * 70)
    print("- Add menu categories (Breakfast, Lunch, Dinner, Drinks)")
    print("- Implement ordering system that builds an order from menu items")
    print("- Add nutritional information (calories, fat, protein)")
    print("- Create meal packages with fixed items")
    print("- Implement seasonal menus that change based on date")
    print("- Add localization support for multi-language menus")


if __name__ == "__main__":
    main()


# ============================================================================
# EXPECTED OUTPUT (after implementation)
# ============================================================================
"""
When fully implemented, running this file should produce output similar to:

======================================================================
TEST 1: BASIC MENU STRUCTURE
======================================================================
Restaurant Menu - All day dining
  Breakfast Menu - Morning favorites
    Pancakes - Fluffy buttermilk pancakes - $8.99
    Waffles - Belgian waffles with syrup - $9.99
    Omelette - Three egg omelette - $10.99 [Vegetarian]
  Lunch Menu - Midday meals
    Sandwiches - Fresh made sandwiches
      BLT - Bacon, lettuce, tomato - $7.99
      Club Sandwich - Triple decker delight - $9.99
      Veggie Wrap - Garden vegetables wrapped - $8.99 [Vegetarian]
    Soup - Soup of the day - $5.99
  Dinner Menu - Evening dining
    Appetizers - Start your meal right
      Spring Rolls - Crispy vegetable rolls - $6.99 [Vegetarian]
      Wings - Spicy chicken wings - $8.99
    Main Course - Hearty entrees
      Steak - 8oz ribeye steak - $24.99
      Salmon - Grilled Atlantic salmon - $22.99
      Vegetarian Pasta - Pasta primavera - $16.99 [Vegetarian]
    Desserts - Sweet endings
      Chocolate Cake - Rich chocolate layer cake - $6.99
      Ice Cream - Three scoops - $4.99 [Vegetarian]

======================================================================
TEST 2: PRICE CALCULATION
======================================================================
Breakfast menu total: $29.97
Sandwiches submenu total: $26.97
Single item: $8.99
Total restaurant menu: $153.80

======================================================================
TEST 3: VEGETARIAN ITEMS SEARCH
======================================================================
Found 5 vegetarian items:
  Omelette - Three egg omelette - $10.99 [Vegetarian]
  Veggie Wrap - Garden vegetables wrapped - $8.99 [Vegetarian]
  Spring Rolls - Crispy vegetable rolls - $6.99 [Vegetarian]
  Vegetarian Pasta - Pasta primavera - $16.99 [Vegetarian]
  Ice Cream - Three scoops - $4.99 [Vegetarian]

======================================================================
TEST 4: NAME SEARCH
======================================================================
Search for 'wrap' found 1 items:
  Veggie Wrap - Garden vegetables wrapped - $8.99 [Vegetarian]

Search for 'menu' found 5 items:
  Restaurant Menu - All day dining
  Breakfast Menu - Morning favorites
  Lunch Menu - Midday meals
  Dinner Menu - Evening dining
  ...
"""
