"""
BUILDER PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a character creation system for an RPG game.
Characters have many attributes that can be customized, and there
are predefined character classes (Warrior, Mage, Rogue).

REQUIREMENTS:
1. Create a Character class with multiple attributes
2. Create a CharacterBuilder with fluent interface
3. Create a CharacterDirector with preset character classes
4. Support optional equipment and skills
5. Validate character before creation

Run this file to see the expected output!
"""

# ============================================================
# PRODUCT
# ============================================================

class Character:
    """
    TODO: Implement Character class

    Attributes to include:
    - name, race, character_class
    - level, health, mana
    - strength, intelligence, dexterity
    - equipment (weapon, armor, accessories)
    - skills (list of skills)
    """
    def __init__(self):
        # Basic attributes
        self.name = None
        self.race = None
        self.character_class = None

        # Stats
        self.level = 1
        self.health = 100
        self.mana = 50
        self.strength = 10
        self.intelligence = 10
        self.dexterity = 10

        # Equipment
        self.weapon = None
        self.armor = None
        self.accessories = []

        # Skills
        self.skills = []

    def __str__(self):
        lines = [
            f"\n{'='*60}",
            f"⚔️  CHARACTER SHEET",
            f"{'='*60}",
            f"Name: {self.name}",
            f"Race: {self.race}",
            f"Class: {self.character_class}",
            f"Level: {self.level}",
            "",
            "STATS:",
            f"  ❤️  Health: {self.health}",
            f"  💙 Mana: {self.mana}",
            f"  💪 Strength: {self.strength}",
            f"  🧠 Intelligence: {self.intelligence}",
            f"  🏃 Dexterity: {self.dexterity}",
        ]

        lines.append("\nEQUIPMENT:")
        if self.weapon:
            lines.append(f"  🗡️  Weapon: {self.weapon}")
        if self.armor:
            lines.append(f"  🛡️  Armor: {self.armor}")
        if self.accessories:
            for accessory in self.accessories:
                lines.append(f"  💍 Accessory: {accessory}")

        if self.skills:
            lines.append("\nSKILLS:")
            for skill in self.skills:
                lines.append(f"  ⭐ {skill}")

        lines.append(f"{'='*60}")
        return "\n".join(lines)


# ============================================================
# BUILDER
# ============================================================

class CharacterBuilder:
    """
    TODO: Implement fluent character builder

    Methods to include:
    - set_name, set_race, set_class
    - set_level, set_health, set_mana
    - set_strength, set_intelligence, set_dexterity
    - equip_weapon, equip_armor, add_accessory
    - add_skill
    - build (with validation)
    """
    def __init__(self):
        self.character = Character()

    def set_name(self, name):
        self.character.name = name
        return self

    def set_race(self, race):
        self.character.race = race
        return self

    def set_class(self, char_class):
        self.character.character_class = char_class
        return self

    def set_level(self, level):
        self.character.level = level
        # Scale health and mana with level
        self.character.health = 100 + (level - 1) * 20
        self.character.mana = 50 + (level - 1) * 10
        return self

    def set_health(self, health):
        self.character.health = health
        return self

    def set_mana(self, mana):
        self.character.mana = mana
        return self

    def set_strength(self, strength):
        self.character.strength = strength
        return self

    def set_intelligence(self, intelligence):
        self.character.intelligence = intelligence
        return self

    def set_dexterity(self, dexterity):
        self.character.dexterity = dexterity
        return self

    def set_stats(self, strength, intelligence, dexterity):
        """Convenience method to set all stats at once"""
        self.character.strength = strength
        self.character.intelligence = intelligence
        self.character.dexterity = dexterity
        return self

    def equip_weapon(self, weapon):
        self.character.weapon = weapon
        return self

    def equip_armor(self, armor):
        self.character.armor = armor
        return self

    def add_accessory(self, accessory):
        self.character.accessories.append(accessory)
        return self

    def add_skill(self, skill):
        self.character.skills.append(skill)
        return self

    def add_skills(self, *skills):
        """Convenience method to add multiple skills"""
        self.character.skills.extend(skills)
        return self

    def build(self):
        """Build and validate character"""
        # Validation
        if not self.character.name:
            raise ValueError("Character must have a name!")
        if not self.character.race:
            raise ValueError("Character must have a race!")
        if not self.character.character_class:
            raise ValueError("Character must have a class!")

        return self.character


# ============================================================
# DIRECTOR
# ============================================================

class CharacterDirector:
    """
    TODO: Implement director with preset character classes

    Classes to create:
    - Warrior: High strength, medium health, melee weapons
    - Mage: High intelligence, high mana, magic skills
    - Rogue: High dexterity, medium stats, stealth skills
    """
    def __init__(self, builder):
        self.builder = builder

    def create_warrior(self, name, race="Human"):
        """Create a warrior character"""
        return (self.builder
                .set_name(name)
                .set_race(race)
                .set_class("Warrior")
                .set_level(1)
                .set_stats(strength=18, intelligence=8, dexterity=12)
                .equip_weapon("Iron Sword")
                .equip_armor("Chainmail Armor")
                .add_skills("Power Strike", "Shield Bash", "War Cry")
                .build())

    def create_mage(self, name, race="Elf"):
        """Create a mage character"""
        return (self.builder
                .set_name(name)
                .set_race(race)
                .set_class("Mage")
                .set_level(1)
                .set_stats(strength=6, intelligence=20, dexterity=10)
                .set_mana(150)  # Mages have extra mana
                .equip_weapon("Wooden Staff")
                .equip_armor("Cloth Robes")
                .add_accessory("Crystal Amulet")
                .add_skills("Fireball", "Ice Shard", "Teleport", "Mana Shield")
                .build())

    def create_rogue(self, name, race="Halfling"):
        """Create a rogue character"""
        return (self.builder
                .set_name(name)
                .set_race(race)
                .set_class("Rogue")
                .set_level(1)
                .set_stats(strength=12, intelligence=12, dexterity=20)
                .equip_weapon("Dual Daggers")
                .equip_armor("Leather Armor")
                .add_accessory("Lockpick Set")
                .add_accessory("Smoke Bombs")
                .add_skills("Backstab", "Stealth", "Poison Dart", "Evasion")
                .build())

    def create_paladin(self, name, race="Dwarf"):
        """Bonus: Create a paladin (hybrid warrior/mage)"""
        return (self.builder
                .set_name(name)
                .set_race(race)
                .set_class("Paladin")
                .set_level(1)
                .set_stats(strength=16, intelligence=14, dexterity=10)
                .set_mana(100)
                .equip_weapon("Holy Mace")
                .equip_armor("Plate Armor")
                .add_accessory("Holy Symbol")
                .add_skills("Smite", "Heal", "Divine Shield", "Blessing")
                .build())


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("      Builder Pattern - RPG Character Creation")
    print("="*70)

    director = CharacterDirector(CharacterBuilder())

    # Test 1: Create preset characters
    print("\n" + "="*70)
    print("TEST 1: Preset Character Classes")
    print("="*70)

    warrior = director.create_warrior("Conan the Barbarian")
    print(warrior)

    mage = director.create_mage("Gandalf the Grey")
    print(mage)

    rogue = director.create_rogue("Bilbo Baggins")
    print(rogue)

    # Test 2: Custom character
    print("\n\n" + "="*70)
    print("TEST 2: Custom Character (using builder directly)")
    print("="*70)

    custom = (CharacterBuilder()
              .set_name("Aragorn")
              .set_race("Human")
              .set_class("Ranger")
              .set_level(5)
              .set_stats(strength=16, intelligence=14, dexterity=16)
              .equip_weapon("Andúril (Legendary Sword)")
              .equip_armor("Ranger's Cloak")
              .add_accessory("Elven Bow")
              .add_accessory("Ring of Barahir")
              .add_skills("Tracking", "Swordsmanship", "Archery", "Leadership")
              .build())
    print(custom)

    # Test 3: High-level character
    print("\n\n" + "="*70)
    print("TEST 3: High-Level Character")
    print("="*70)

    veteran = (CharacterBuilder()
               .set_name("Arthas")
               .set_race("Human")
               .set_class("Death Knight")
               .set_level(10)
               .set_stats(strength=20, intelligence=16, dexterity=14)
               .equip_weapon("Frostmourne")
               .equip_armor("Plate of the Damned")
               .add_accessory("Helm of Domination")
               .add_skills(
                   "Death Strike",
                   "Army of the Dead",
                   "Frost Nova",
                   "Death Grip",
                   "Unholy Frenzy"
               )
               .build())
    print(veteran)

    # Test 4: Validation (should fail)
    print("\n\n" + "="*70)
    print("TEST 4: Validation (missing required fields)")
    print("="*70)

    try:
        invalid = (CharacterBuilder()
                   .set_name("Incomplete Character")
                   # Missing race and class!
                   .build())
    except ValueError as e:
        print(f"✓ Validation caught error: {e}")

    try:
        invalid = (CharacterBuilder()
                   .set_race("Orc")
                   .set_class("Warrior")
                   # Missing name!
                   .build())
    except ValueError as e:
        print(f"✓ Validation caught error: {e}")

    # Test 5: Create party
    print("\n\n" + "="*70)
    print("TEST 5: Create a Party")
    print("="*70)

    party = [
        director.create_warrior("Tank", "Dwarf"),
        director.create_mage("Healer", "Elf"),
        director.create_rogue("Scout", "Halfling"),
        director.create_paladin("Leader", "Human")
    ]

    print("Your party:")
    for i, member in enumerate(party, 1):
        print(f"\n{i}. {member.name} - Level {member.level} {member.character_class}")
        print(f"   Race: {member.race}")
        print(f"   Primary Skill: {member.skills[0] if member.skills else 'None'}")

    print("\n\n" + "="*70)
    print("🔑 KEY LEARNING POINTS:")
    print("="*70)
    print("""
1. BUILDER PATTERN BENEFITS:
   ✓ Handles complex object creation
   ✓ Many optional parameters (equipment, skills)
   ✓ Clear, readable character creation
   ✓ Validation before object creation

2. FLUENT INTERFACE:
   ✓ Method chaining for readability
   ✓ Reads like: "Create warrior, set strength, equip sword"
   ✓ IDE autocomplete helps discovery

3. DIRECTOR ENCAPSULATION:
   ✓ Preset classes (Warrior, Mage, Rogue)
   ✓ Ensures consistent character builds
   ✓ Reusable templates

4. FLEXIBILITY:
   ✓ Use director for common builds
   ✓ Use builder directly for custom builds
   ✓ Mix and match as needed

5. VALIDATION:
   ✓ Ensures required fields present
   ✓ Can validate stat ranges
   ✓ Catch errors before character creation

6. WITHOUT BUILDER PATTERN:
   Character(
       name, race, class, level, health, mana,
       strength, intelligence, dexterity,
       weapon, armor, accessories, skills
   )
   # 13 parameters! Hard to remember order!
   # Optional params need None/default values

7. WITH BUILDER PATTERN:
   builder.set_name().set_race().set_class().build()
   # Clear, self-documenting, flexible!
""")

    print("\n" + "="*70)
    print("💡 REAL-WORLD APPLICATIONS:")
    print("="*70)
    print("""
Builder Pattern is perfect for:

1. Game Character Creation:
   - RPGs (Skyrim, Diablo, WoW)
   - Character customization screens
   - Loadout builders

2. Configuration Objects:
   - Application settings
   - Database connections
   - HTTP clients

3. Document Builders:
   - PDF generators
   - HTML builders
   - Report generators

4. Test Data Builders:
   - Creating test objects
   - Mock data generation
   - Fixture builders

5. UI Components:
   - Form builders
   - Dialog boxes
   - Widget configurations
""")

    print("\n" + "="*70)
    print("🎯 Challenge:")
    print("="*70)
    print("""
Extend the character system with:

1. Equipment Builder:
   - Create weapons with stats (damage, speed, range)
   - Create armor with stats (defense, weight, enchantments)

2. Skill Builder:
   - Skills with cooldown, mana cost, damage
   - Skill trees and prerequisites

3. Character Progression:
   - Level up method (increase stats)
   - Unlock new skills at certain levels
   - Equipment requirements (level, stats)

4. Serialization:
   - Save character to JSON
   - Load character from JSON
   - Share builds with other players
""")
