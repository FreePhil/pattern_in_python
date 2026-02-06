"""
ABSTRACT FACTORY PATTERN - Furniture Shop Example

This example demonstrates creating complete furniture families (Modern, Victorian, Art Deco).
Each family has matching chair, sofa, and coffee table that share the same design style.

Real-world: You're furnishing a room and want all furniture in the same style.
You wouldn't mix a Victorian sofa with a Modern chair - they wouldn't match!
"""

# ============================================================
# ABSTRACT PRODUCTS
# ============================================================

class Chair:
    """Abstract product - Chair interface"""
    def sit_on(self):
        raise NotImplementedError()

    def has_legs(self):
        raise NotImplementedError()


class Sofa:
    """Abstract product - Sofa interface"""
    def sit_on(self):
        raise NotImplementedError()

    def get_capacity(self):
        raise NotImplementedError()


class CoffeeTable:
    """Abstract product - Coffee table interface"""
    def place_items_on(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - MODERN FAMILY
# ============================================================

class ModernChair(Chair):
    """Modern style chair"""
    def sit_on(self):
        return "Sitting on sleek, minimalist Modern chair with chrome legs"

    def has_legs(self):
        return 4


class ModernSofa(Sofa):
    """Modern style sofa"""
    def sit_on(self):
        return "Relaxing on low-profile Modern sofa with clean lines"

    def get_capacity(self):
        return 3


class ModernCoffeeTable(CoffeeTable):
    """Modern style coffee table"""
    def place_items_on(self):
        return "Placing items on glass Modern coffee table with metal frame"


# ============================================================
# CONCRETE PRODUCTS - VICTORIAN FAMILY
# ============================================================

class VictorianChair(Chair):
    """Victorian style chair"""
    def sit_on(self):
        return "Sitting on ornate Victorian chair with carved wooden legs"

    def has_legs(self):
        return 4


class VictorianSofa(Sofa):
    """Victorian style sofa"""
    def sit_on(self):
        return "Resting on luxurious Victorian sofa with velvet upholstery"

    def get_capacity(self):
        return 2


class VictorianCoffeeTable(CoffeeTable):
    """Victorian style coffee table"""
    def place_items_on(self):
        return "Setting items on mahogany Victorian table with intricate carvings"


# ============================================================
# CONCRETE PRODUCTS - ART DECO FAMILY
# ============================================================

class ArtDecoChair(Chair):
    """Art Deco style chair"""
    def sit_on(self):
        return "Sitting on geometric Art Deco chair with bold patterns"

    def has_legs(self):
        return 4


class ArtDecoSofa(Sofa):
    """Art Deco style sofa"""
    def sit_on(self):
        return "Lounging on streamlined Art Deco sofa with sunburst design"

    def get_capacity(self):
        return 3


class ArtDecoCoffeeTable(CoffeeTable):
    """Art Deco style coffee table"""
    def place_items_on(self):
        return "Arranging items on mirrored Art Deco table with zigzag patterns"


# ============================================================
# ABSTRACT FACTORY
# ============================================================

class FurnitureFactory:
    """Abstract factory for creating furniture families"""
    def create_chair(self) -> Chair:
        raise NotImplementedError()

    def create_sofa(self) -> Sofa:
        raise NotImplementedError()

    def create_coffee_table(self) -> CoffeeTable:
        raise NotImplementedError()


# ============================================================
# CONCRETE FACTORIES
# ============================================================

class ModernFurnitureFactory(FurnitureFactory):
    """Factory for creating Modern furniture family"""
    def create_chair(self) -> Chair:
        return ModernChair()

    def create_sofa(self) -> Sofa:
        return ModernSofa()

    def create_coffee_table(self) -> CoffeeTable:
        return ModernCoffeeTable()


class VictorianFurnitureFactory(FurnitureFactory):
    """Factory for creating Victorian furniture family"""
    def create_chair(self) -> Chair:
        return VictorianChair()

    def create_sofa(self) -> Sofa:
        return VictorianSofa()

    def create_coffee_table(self) -> CoffeeTable:
        return VictorianCoffeeTable()


class ArtDecoFurnitureFactory(FurnitureFactory):
    """Factory for creating Art Deco furniture family"""
    def create_chair(self) -> Chair:
        return ArtDecoChair()

    def create_sofa(self) -> Sofa:
        return ArtDecoSofa()

    def create_coffee_table(self) -> CoffeeTable:
        return ArtDecoCoffeeTable()


# ============================================================
# CLIENT CODE
# ============================================================

class LivingRoom:
    """Client - furnishes a room with matching furniture"""
    def __init__(self, factory: FurnitureFactory):
        self.factory = factory
        self.chair = None
        self.sofa = None
        self.coffee_table = None
        self.style = factory.__class__.__name__.replace("FurnitureFactory", "")

    def furnish(self):
        """Create all furniture using the factory"""
        self.chair = self.factory.create_chair()
        self.sofa = self.factory.create_sofa()
        self.coffee_table = self.factory.create_coffee_table()

    def describe(self):
        """Describe the living room"""
        print(f"\n{self.style} Living Room Setup:")
        print("=" * 60)
        print(f"Chair: {self.chair.sit_on()}")
        print(f"       ({self.chair.has_legs()} legs)")
        print(f"Sofa:  {self.sofa.sit_on()}")
        print(f"       (Seats {self.sofa.get_capacity()} people)")
        print(f"Table: {self.coffee_table.place_items_on()}")

    def host_party(self, guests):
        """Use the furniture"""
        print(f"\nHosting {guests} guests in {self.style} living room:")
        sofa_capacity = self.sofa.get_capacity()
        if guests <= sofa_capacity:
            print(f"  All {guests} guests fit on the sofa!")
        else:
            on_sofa = sofa_capacity
            on_chairs = guests - on_sofa
            print(f"  {on_sofa} guests on sofa, {on_chairs} on chairs")


class FurnitureStore:
    """Furniture store that can provide different style catalogs"""
    def __init__(self):
        self.catalogs = {
            "modern": ModernFurnitureFactory(),
            "victorian": VictorianFurnitureFactory(),
            "artdeco": ArtDecoFurnitureFactory()
        }

    def get_catalog(self, style: str) -> FurnitureFactory:
        """Get factory for specific style"""
        style_lower = style.lower()
        if style_lower in self.catalogs:
            return self.catalogs[style_lower]
        raise ValueError(f"Style '{style}' not available")

    def list_styles(self):
        """List available furniture styles"""
        return list(self.catalogs.keys())


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("      Abstract Factory Pattern - Furniture Shop Example")
    print("="*70)

    # Example 1: Create different style living rooms
    print("\n" + "="*70)
    print("EXAMPLE 1: Different Furniture Families")
    print("="*70)

    # Modern living room
    modern_factory = ModernFurnitureFactory()
    modern_room = LivingRoom(modern_factory)
    modern_room.furnish()
    modern_room.describe()

    # Victorian living room
    victorian_factory = VictorianFurnitureFactory()
    victorian_room = LivingRoom(victorian_factory)
    victorian_room.furnish()
    victorian_room.describe()

    # Art Deco living room
    artdeco_factory = ArtDecoFurnitureFactory()
    artdeco_room = LivingRoom(artdeco_factory)
    artdeco_room.furnish()
    artdeco_room.describe()

    # Example 2: Using furniture store
    print("\n\n" + "="*70)
    print("EXAMPLE 2: Furniture Store Catalog")
    print("="*70)

    store = FurnitureStore()
    print(f"Available styles: {', '.join(store.list_styles())}")

    print("\nCustomer 1 wants Modern furniture:")
    customer1_factory = store.get_catalog("modern")
    customer1_room = LivingRoom(customer1_factory)
    customer1_room.furnish()
    customer1_room.describe()

    print("\n\nCustomer 2 wants Victorian furniture:")
    customer2_factory = store.get_catalog("victorian")
    customer2_room = LivingRoom(customer2_factory)
    customer2_room.furnish()
    customer2_room.describe()

    # Example 3: Using the furniture
    print("\n\n" + "="*70)
    print("EXAMPLE 3: Using the Furniture")
    print("="*70)

    modern_room.host_party(2)
    victorian_room.host_party(3)
    artdeco_room.host_party(5)

    # Example 4: Why families matter (mixing styles is bad!)
    print("\n\n" + "="*70)
    print("EXAMPLE 4: Why Families Matter (Consistency)")
    print("="*70)

    print("\nConsistent Modern Room (GOOD):")
    print("  - Modern Chair")
    print("  - Modern Sofa")
    print("  - Modern Coffee Table")
    print("  Result: Everything matches perfectly!")

    print("\nMixed Styles Room (BAD):")
    print("  - Victorian Chair (ornate wood)")
    print("  - Modern Sofa (sleek chrome)")
    print("  - Art Deco Table (geometric mirrors)")
    print("  Result: Room looks chaotic and mismatched!")

    print("\nAbstract Factory prevents mixing by ensuring all")
    print("products come from the same family factory.")

    # Example 5: Adding new furniture to families
    print("\n\n" + "="*70)
    print("EXAMPLE 5: Family Guarantee")
    print("="*70)

    def create_complete_set(factory: FurnitureFactory):
        """Create a complete matching furniture set"""
        return {
            "chair": factory.create_chair(),
            "sofa": factory.create_sofa(),
            "table": factory.create_coffee_table()
        }

    print("\nCreating matching sets:")

    modern_set = create_complete_set(ModernFurnitureFactory())
    print(f"\nModern Set:")
    print(f"  Chair type: {type(modern_set['chair']).__name__}")
    print(f"  Sofa type:  {type(modern_set['sofa']).__name__}")
    print(f"  Table type: {type(modern_set['table']).__name__}")
    print("  All Modern - Guaranteed match!")

    victorian_set = create_complete_set(VictorianFurnitureFactory())
    print(f"\nVictorian Set:")
    print(f"  Chair type: {type(victorian_set['chair']).__name__}")
    print(f"  Sofa type:  {type(victorian_set['sofa']).__name__}")
    print(f"  Table type: {type(victorian_set['table']).__name__}")
    print("  All Victorian - Guaranteed match!")

    print("\n\n" + "="*70)
    print("KEY CONCEPTS:")
    print("="*70)
    print("""
1. PRODUCT FAMILIES:
   - Modern Family: ModernChair, ModernSofa, ModernCoffeeTable
   - Victorian Family: VictorianChair, VictorianSofa, VictorianCoffeeTable
   - Art Deco Family: ArtDecoChair, ArtDecoSofa, ArtDecoCoffeeTable
   - All items in a family share the same style

2. CONSISTENCY GUARANTEE:
   - Abstract Factory ensures all products come from same family
   - Can't accidentally mix Modern chair with Victorian sofa
   - Type system (if using type hints) helps catch errors

3. EASY STYLE SWITCHING:
   - Change one line: factory = ModernFurnitureFactory()
   - All furniture automatically matches new style
   - No need to change individual product creation

4. ADDING NEW FAMILIES:
   - Create new concrete products (e.g., ScandinavianChair)
   - Create new factory (ScandinavianFurnitureFactory)
   - Existing client code works without changes

5. REAL-WORLD USE:
   - Theme systems (dark mode, light mode)
   - Cross-platform UI (iOS, Android, Web)
   - Game asset families (fantasy, sci-fi, horror)
   - Document formats (PDF, HTML, Markdown)

6. BENEFITS:
   - Isolates concrete classes
   - Promotes consistency among products
   - Easy to swap product families
   - Supports variations (Modern, Victorian, Art Deco)

7. WHEN TO USE:
   - System needs multiple families of products
   - Products in a family must work together
   - Need runtime selection of families
   - Want to enforce consistency
""")

    print("\n" + "="*70)
    print("COMPARISON:")
    print("="*70)
    print("""
WITHOUT Abstract Factory:
  room.chair = ModernChair()
  room.sofa = VictorianSofa()      # Oops! Wrong family
  room.table = ArtDecoCoffeeTable() # Oops! Another wrong family
  # Result: Mismatched furniture

WITH Abstract Factory:
  factory = ModernFurnitureFactory()
  room.chair = factory.create_chair()       # Modern
  room.sofa = factory.create_sofa()         # Modern
  room.table = factory.create_coffee_table() # Modern
  # Result: All furniture matches!

Change entire family in one line:
  factory = VictorianFurnitureFactory()
  # Everything becomes Victorian automatically
""")
