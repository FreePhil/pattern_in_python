"""
BUILDER PATTERN - Classic House Building Example

This is the classic Builder Pattern example. Building a house involves
many steps: foundation, walls, roof, windows, doors, etc.

Different builders can create different types of houses (wooden, brick, modern)
using the same construction process.
"""

# ============================================================
# PRODUCT
# ============================================================

class House:
    """The house being built"""
    def __init__(self):
        self.foundation = None
        self.walls = None
        self.roof = None
        self.windows = 0
        self.doors = 0
        self.garage = False
        self.garden = False
        self.swimming_pool = False

    def __str__(self):
        description = [
            f"\n{'='*50}",
            "🏠 HOUSE SPECIFICATIONS",
            f"{'='*50}",
            f"Foundation: {self.foundation}",
            f"Walls: {self.walls}",
            f"Roof: {self.roof}",
            f"Windows: {self.windows}",
            f"Doors: {self.doors}",
        ]

        if self.garage:
            description.append("✓ Garage included")
        if self.garden:
            description.append("✓ Garden included")
        if self.swimming_pool:
            description.append("✓ Swimming pool included")

        description.append(f"{'='*50}")
        return "\n".join(description)


# ============================================================
# BUILDER INTERFACE
# ============================================================

class HouseBuilder:
    """Abstract builder interface"""
    def build_foundation(self):
        raise NotImplementedError()

    def build_walls(self):
        raise NotImplementedError()

    def build_roof(self):
        raise NotImplementedError()

    def add_windows(self, count):
        raise NotImplementedError()

    def add_doors(self, count):
        raise NotImplementedError()

    def add_garage(self):
        raise NotImplementedError()

    def add_garden(self):
        raise NotImplementedError()

    def add_swimming_pool(self):
        raise NotImplementedError()

    def get_house(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE BUILDERS
# ============================================================

class WoodenHouseBuilder(HouseBuilder):
    """Builder for wooden houses"""
    def __init__(self):
        self.house = House()

    def build_foundation(self):
        print("🔨 Building wooden foundation with posts")
        self.house.foundation = "Wooden posts"
        return self

    def build_walls(self):
        print("🪵 Building wooden walls")
        self.house.walls = "Wooden panels"
        return self

    def build_roof(self):
        print("🏠 Building wooden shingle roof")
        self.house.roof = "Wooden shingles"
        return self

    def add_windows(self, count):
        print(f"🪟 Adding {count} wooden-framed windows")
        self.house.windows = count
        return self

    def add_doors(self, count):
        print(f"🚪 Adding {count} wooden doors")
        self.house.doors = count
        return self

    def add_garage(self):
        print("🚗 Adding wooden garage")
        self.house.garage = True
        return self

    def add_garden(self):
        print("🌳 Adding garden with wooden fence")
        self.house.garden = True
        return self

    def add_swimming_pool(self):
        print("🏊 Adding above-ground pool")
        self.house.swimming_pool = True
        return self

    def get_house(self):
        return self.house


class BrickHouseBuilder(HouseBuilder):
    """Builder for brick houses"""
    def __init__(self):
        self.house = House()

    def build_foundation(self):
        print("🔨 Building concrete foundation")
        self.house.foundation = "Concrete slab"
        return self

    def build_walls(self):
        print("🧱 Building brick walls")
        self.house.walls = "Red brick"
        return self

    def build_roof(self):
        print("🏠 Building tile roof")
        self.house.roof = "Clay tiles"
        return self

    def add_windows(self, count):
        print(f"🪟 Adding {count} double-glazed windows")
        self.house.windows = count
        return self

    def add_doors(self, count):
        print(f"🚪 Adding {count} solid wood doors")
        self.house.doors = count
        return self

    def add_garage(self):
        print("🚗 Adding attached brick garage")
        self.house.garage = True
        return self

    def add_garden(self):
        print("🌳 Adding landscaped garden")
        self.house.garden = True
        return self

    def add_swimming_pool(self):
        print("🏊 Adding in-ground concrete pool")
        self.house.swimming_pool = True
        return self

    def get_house(self):
        return self.house


class ModernHouseBuilder(HouseBuilder):
    """Builder for modern houses"""
    def __init__(self):
        self.house = House()

    def build_foundation(self):
        print("🔨 Building reinforced concrete foundation")
        self.house.foundation = "Reinforced concrete"
        return self

    def build_walls(self):
        print("🏗️ Building glass and steel walls")
        self.house.walls = "Glass and steel"
        return self

    def build_roof(self):
        print("🏠 Building flat roof with solar panels")
        self.house.roof = "Flat roof with solar panels"
        return self

    def add_windows(self):
        print(f"🪟 Adding {count} floor-to-ceiling windows")
        self.house.windows = count
        return self

    def add_doors(self, count):
        print(f"🚪 Adding {count} automated glass doors")
        self.house.doors = count
        return self

    def add_garage(self):
        print("🚗 Adding underground smart garage")
        self.house.garage = True
        return self

    def add_garden(self):
        print("🌳 Adding rooftop garden")
        self.house.garden = True
        return self

    def add_swimming_pool(self):
        print("🏊 Adding infinity pool with LED lighting")
        self.house.swimming_pool = True
        return self

    def get_house(self):
        return self.house


# ============================================================
# DIRECTOR
# ============================================================

class ConstructionDirector:
    """Director orchestrates the building process"""
    def __init__(self, builder):
        self.builder = builder

    def build_minimal_house(self):
        """Build a minimal house (just essentials)"""
        print("\n📋 Building MINIMAL house...")
        print("-" * 50)
        return (self.builder
                .build_foundation()
                .build_walls()
                .build_roof()
                .add_windows(4)
                .add_doors(1)
                .get_house())

    def build_standard_house(self):
        """Build a standard house"""
        print("\n📋 Building STANDARD house...")
        print("-" * 50)
        return (self.builder
                .build_foundation()
                .build_walls()
                .build_roof()
                .add_windows(8)
                .add_doors(2)
                .add_garage()
                .add_garden()
                .get_house())

    def build_luxury_house(self):
        """Build a luxury house (everything)"""
        print("\n📋 Building LUXURY house...")
        print("-" * 50)
        return (self.builder
                .build_foundation()
                .build_walls()
                .build_roof()
                .add_windows(12)
                .add_doors(3)
                .add_garage()
                .add_garden()
                .add_swimming_pool()
                .get_house())


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("      Builder Pattern - House Construction Example")
    print("="*60)

    # Build different types of minimal houses
    print("\n" + "="*60)
    print("SCENARIO 1: Different materials, same design (Minimal)")
    print("="*60)

    # Wooden minimal house
    director = ConstructionDirector(WoodenHouseBuilder())
    wooden_house = director.build_minimal_house()
    print(wooden_house)

    # Brick minimal house
    director = ConstructionDirector(BrickHouseBuilder())
    brick_house = director.build_minimal_house()
    print(brick_house)

    # Modern minimal house
    director = ConstructionDirector(ModernHouseBuilder())
    modern_house = director.build_minimal_house()
    print(modern_house)

    # Build standard houses
    print("\n" + "="*60)
    print("SCENARIO 2: Standard houses")
    print("="*60)

    director = ConstructionDirector(WoodenHouseBuilder())
    wooden_standard = director.build_standard_house()
    print(wooden_standard)

    director = ConstructionDirector(BrickHouseBuilder())
    brick_standard = director.build_standard_house()
    print(brick_standard)

    # Build luxury houses
    print("\n" + "="*60)
    print("SCENARIO 3: Luxury houses")
    print("="*60)

    director = ConstructionDirector(ModernHouseBuilder())
    modern_luxury = director.build_luxury_house()
    print(modern_luxury)

    # Custom build (without director)
    print("\n" + "="*60)
    print("SCENARIO 4: Custom house (without director)")
    print("="*60)
    print("\n📋 Building CUSTOM house...")
    print("-" * 50)

    custom_builder = BrickHouseBuilder()
    custom_house = (custom_builder
                    .build_foundation()
                    .build_walls()
                    .build_roof()
                    .add_windows(10)
                    .add_doors(2)
                    .add_garage()
                    .add_swimming_pool()  # Pool but no garden
                    .get_house())
    print(custom_house)

    print("\n\n" + "="*60)
    print("🔑 KEY BENEFITS:")
    print("="*60)
    print("""
1. SAME PROCESS, DIFFERENT PRODUCTS:
   ✓ WoodenHouseBuilder creates wooden house
   ✓ BrickHouseBuilder creates brick house
   ✓ ModernHouseBuilder creates modern house
   ✓ All use same construction steps

2. COMPLEX OBJECT CONSTRUCTION:
   ✓ Step-by-step building
   ✓ Each step is clear and explicit
   ✓ Easy to understand and maintain

3. FLEXIBLE COMBINATIONS:
   ✓ Minimal: foundation + walls + roof + basic features
   ✓ Standard: + garage + garden
   ✓ Luxury: + swimming pool
   ✓ Custom: any combination you want

4. DIRECTOR SIMPLIFIES:
   ✓ Encapsulates common configurations
   ✓ Client doesn't need to know building steps
   ✓ Reusable recipes

5. EASY TO EXTEND:
   ✓ Add new builder: StoneHouseBuilder, IglooBuilder
   ✓ Add new features: add_solar_panels(), add_basement()
   ✓ No changes to existing code

6. IMMUTABILITY:
   ✓ Can make Product immutable
   ✓ All construction through builder
   ✓ Product is complete when returned
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD USES:")
    print("="*60)
    print("""
- Game character creation (RPG games)
- Document builders (PDF, HTML, Word)
- SQL query builders
- HTTP request builders
- Configuration object builders
- UI component builders
- Test data builders
""")
