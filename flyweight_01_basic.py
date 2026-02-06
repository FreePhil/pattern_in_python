"""
Flyweight Pattern - Basic Example: Character Rendering System

The Flyweight pattern minimizes memory usage by sharing as much data as possible
with similar objects. It's particularly useful when dealing with large numbers
of objects that share common state.

Key Concepts:
- Intrinsic State: Shared state stored in the Flyweight (e.g., font, style)
- Extrinsic State: Unique state passed to Flyweight methods (e.g., position, character)
- Flyweight Factory: Manages and reuses Flyweight instances
"""

import sys
from typing import Dict


class CharacterStyle:
    """
    Flyweight: Stores intrinsic state (shared properties).

    This class represents the shared state that multiple characters can use.
    Font properties are expensive to store, so we share them across characters.
    """

    def __init__(self, font_family: str, font_size: int, font_weight: str, color: str):
        self.font_family = font_family
        self.font_size = font_size
        self.font_weight = font_weight
        self.color = color

        # Simulate heavy resource (e.g., loaded font data)
        self._font_data = f"[Font data for {font_family} loaded]" * 100

        print(f"Creating CharacterStyle: {font_family}, {font_size}pt, {font_weight}, {color}")

    def render(self, character: str, x: int, y: int):
        """
        Render a character using this style.

        Args:
            character: The character to render (extrinsic state)
            x, y: Position coordinates (extrinsic state)
        """
        return (f"Rendering '{character}' at ({x}, {y}) with "
                f"{self.font_family} {self.font_size}pt {self.font_weight} {self.color}")

    def __sizeof__(self):
        """Return the approximate memory size of this object."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.font_family)
        size += sys.getsizeof(self.font_size)
        size += sys.getsizeof(self.font_weight)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self._font_data)
        return size


class CharacterStyleFactory:
    """
    Flyweight Factory: Creates and manages Flyweight objects.

    Ensures that flyweights are shared properly. When a client requests
    a flyweight, the factory either returns an existing instance or creates
    a new one if it doesn't exist yet.
    """

    def __init__(self):
        self._styles: Dict[tuple, CharacterStyle] = {}

    def get_style(self, font_family: str, font_size: int,
                  font_weight: str, color: str) -> CharacterStyle:
        """
        Get or create a character style.

        Returns an existing style if one matches, otherwise creates a new one.
        """
        key = (font_family, font_size, font_weight, color)

        if key not in self._styles:
            self._styles[key] = CharacterStyle(font_family, font_size, font_weight, color)

        return self._styles[key]

    def get_style_count(self) -> int:
        """Return the number of unique styles created."""
        return len(self._styles)

    def get_total_memory(self) -> int:
        """Calculate total memory used by all styles."""
        return sum(style.__sizeof__() for style in self._styles.values())


class Character:
    """
    Context: Uses Flyweight to store shared state.

    Represents a single character in a document with its unique properties
    (position, character value) and a reference to shared style properties.
    """

    def __init__(self, char: str, x: int, y: int, style: CharacterStyle):
        self.char = char  # Extrinsic state
        self.x = x        # Extrinsic state
        self.y = y        # Extrinsic state
        self.style = style  # Reference to shared Flyweight

    def render(self) -> str:
        """Render this character using its style."""
        return self.style.render(self.char, self.x, self.y)

    def __sizeof__(self):
        """Return the approximate memory size of this object."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.char)
        size += sys.getsizeof(self.x)
        size += sys.getsizeof(self.y)
        size += sys.getsizeof(self.style)  # Just the reference, not the object
        return size


class Document:
    """Client: Uses flyweights to create a document with characters."""

    def __init__(self):
        self.characters: list[Character] = []
        self.style_factory = CharacterStyleFactory()

    def add_text(self, text: str, x: int, y: int, font_family: str = "Arial",
                 font_size: int = 12, font_weight: str = "normal", color: str = "black"):
        """Add text to the document with specified styling."""
        style = self.style_factory.get_style(font_family, font_size, font_weight, color)

        for i, char in enumerate(text):
            character = Character(char, x + i * 10, y, style)
            self.characters.append(character)

    def render(self):
        """Render all characters in the document."""
        print("\n=== Rendering Document ===")
        for char in self.characters[:5]:  # Show first 5 characters
            print(char.render())
        if len(self.characters) > 5:
            print(f"... and {len(self.characters) - 5} more characters")

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        char_memory = sum(char.__sizeof__() for char in self.characters)
        style_memory = self.style_factory.get_total_memory()
        total_memory = char_memory + style_memory

        print(f"\n=== Memory Statistics ===")
        print(f"Total characters: {len(self.characters)}")
        print(f"Unique styles: {self.style_factory.get_style_count()}")
        print(f"Character objects memory: {char_memory:,} bytes")
        print(f"Style objects memory: {style_memory:,} bytes")
        print(f"Total memory: {total_memory:,} bytes")
        print(f"Average memory per character: {total_memory / len(self.characters):.2f} bytes")


# ============================================================================
# WITHOUT FLYWEIGHT (For Comparison)
# ============================================================================

class CharacterWithoutFlyweight:
    """Character that stores all properties (no sharing)."""

    def __init__(self, char: str, x: int, y: int, font_family: str,
                 font_size: int, font_weight: str, color: str):
        self.char = char
        self.x = x
        self.y = y
        self.font_family = font_family
        self.font_size = font_size
        self.font_weight = font_weight
        self.color = color

        # Each character stores its own font data (wasteful!)
        self._font_data = f"[Font data for {font_family} loaded]" * 100

    def render(self) -> str:
        return (f"Rendering '{self.char}' at ({self.x}, {self.y}) with "
                f"{self.font_family} {self.font_size}pt {self.font_weight} {self.color}")

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.char)
        size += sys.getsizeof(self.x)
        size += sys.getsizeof(self.y)
        size += sys.getsizeof(self.font_family)
        size += sys.getsizeof(self.font_size)
        size += sys.getsizeof(self.font_weight)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self._font_data)
        return size


class DocumentWithoutFlyweight:
    """Document that doesn't use the Flyweight pattern."""

    def __init__(self):
        self.characters: list[CharacterWithoutFlyweight] = []

    def add_text(self, text: str, x: int, y: int, font_family: str = "Arial",
                 font_size: int = 12, font_weight: str = "normal", color: str = "black"):
        """Add text to the document with specified styling."""
        for i, char in enumerate(text):
            character = CharacterWithoutFlyweight(
                char, x + i * 10, y, font_family, font_size, font_weight, color
            )
            self.characters.append(character)

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        total_memory = sum(char.__sizeof__() for char in self.characters)

        print(f"\n=== Memory Statistics (Without Flyweight) ===")
        print(f"Total characters: {len(self.characters)}")
        print(f"Total memory: {total_memory:,} bytes")
        print(f"Average memory per character: {total_memory / len(self.characters):.2f} bytes")


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_flyweight():
    """Demonstrate the Flyweight pattern with character rendering."""

    print("=" * 70)
    print("FLYWEIGHT PATTERN - CHARACTER RENDERING SYSTEM")
    print("=" * 70)

    # Create document WITH Flyweight pattern
    print("\n" + "=" * 70)
    print("WITH FLYWEIGHT PATTERN")
    print("=" * 70)

    doc = Document()

    # Add some text with different styles
    doc.add_text("Hello World! ", 0, 0, "Arial", 12, "normal", "black")
    doc.add_text("This is bold text. ", 0, 20, "Arial", 12, "bold", "black")
    doc.add_text("This is italic text. ", 0, 40, "Arial", 12, "italic", "blue")
    doc.add_text("More normal text here. ", 0, 60, "Arial", 12, "normal", "black")
    doc.add_text("And some more text using the same style! ", 0, 80, "Arial", 12, "normal", "black")

    doc.render()
    doc.get_memory_stats()

    # Create document WITHOUT Flyweight pattern (for comparison)
    print("\n" + "=" * 70)
    print("WITHOUT FLYWEIGHT PATTERN (For Comparison)")
    print("=" * 70)

    doc_no_flyweight = DocumentWithoutFlyweight()

    # Add the same text
    doc_no_flyweight.add_text("Hello World! ", 0, 0, "Arial", 12, "normal", "black")
    doc_no_flyweight.add_text("This is bold text. ", 0, 20, "Arial", 12, "bold", "black")
    doc_no_flyweight.add_text("This is italic text. ", 0, 40, "Arial", 12, "italic", "blue")
    doc_no_flyweight.add_text("More normal text here. ", 0, 60, "Arial", 12, "normal", "black")
    doc_no_flyweight.add_text("And some more text using the same style! ", 0, 80, "Arial", 12, "normal", "black")

    doc_no_flyweight.get_memory_stats()

    # Calculate savings
    print("\n" + "=" * 70)
    print("MEMORY SAVINGS ANALYSIS")
    print("=" * 70)

    with_flyweight = doc.style_factory.get_total_memory() + sum(c.__sizeof__() for c in doc.characters)
    without_flyweight = sum(c.__sizeof__() for c in doc_no_flyweight.characters)

    savings = without_flyweight - with_flyweight
    savings_percent = (savings / without_flyweight) * 100

    print(f"Memory with Flyweight: {with_flyweight:,} bytes")
    print(f"Memory without Flyweight: {without_flyweight:,} bytes")
    print(f"Memory saved: {savings:,} bytes ({savings_percent:.1f}% reduction)")
    print(f"Space efficiency: {without_flyweight / with_flyweight:.2f}x more efficient")

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("1. The Flyweight pattern shares common state (font properties)")
    print("2. Only unique state (character, position) is stored per character")
    print("3. Memory savings increase with more characters using same styles")
    print("4. The factory ensures styles are reused, not duplicated")
    print("5. This pattern is ideal for large numbers of similar objects")


if __name__ == "__main__":
    demonstrate_flyweight()
