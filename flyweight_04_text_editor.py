"""
FLYWEIGHT PATTERN - Text Editor Character Formatting

This is the classic Flyweight example: a text editor where each character
on screen could have different formatting (font, size, color), but most
characters share the same formatting. Instead of storing formatting data
per character, we share formatting objects.

Intrinsic state (shared): font, size, color, bold, italic
Extrinsic state (unique): position (row, column)
"""

import sys
from typing import Dict, List, Tuple


# ============================================================
# FLYWEIGHT - Character Style
# ============================================================

class CharacterStyle:
    """
    Flyweight: Stores shared formatting properties.

    Intrinsic state (shared among many characters):
    - font family
    - font size
    - color
    - bold / italic flags

    This object is heavy because in a real editor it would include
    font metrics, glyph data, and rendering information.
    """

    def __init__(self, font: str, size: int, color: str,
                 bold: bool = False, italic: bool = False):
        self.font = font
        self.size = size
        self.color = color
        self.bold = bold
        self.italic = italic

        # Simulate heavy font data (glyph tables, kerning info, etc.)
        self._glyph_data = f"[GlyphTable:{font}:{size}]" * 100
        self._metrics = f"[FontMetrics:{font}:{size}]" * 50

    def render(self, char: str, row: int, col: int) -> str:
        """Render a character with this style at a position"""
        style_desc = []
        if self.bold:
            style_desc.append("B")
        if self.italic:
            style_desc.append("I")
        style_str = ",".join(style_desc) if style_desc else "regular"
        return f"'{char}' at ({row},{col}) [{self.font} {self.size}pt {self.color} {style_str}]"

    def get_key(self) -> str:
        return f"{self.font}:{self.size}:{self.color}:{self.bold}:{self.italic}"

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.font)
        size += sys.getsizeof(self.size)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self._glyph_data)
        size += sys.getsizeof(self._metrics)
        return size


# ============================================================
# FLYWEIGHT FACTORY
# ============================================================

class StyleFactory:
    """
    Flyweight Factory: Creates and caches CharacterStyle objects.
    Ensures that identical styles are shared.
    """

    def __init__(self):
        self._styles: Dict[str, CharacterStyle] = {}
        self._request_count = 0

    def get_style(self, font: str, size: int, color: str,
                  bold: bool = False, italic: bool = False) -> CharacterStyle:
        self._request_count += 1
        key = f"{font}:{size}:{color}:{bold}:{italic}"

        if key not in self._styles:
            self._styles[key] = CharacterStyle(font, size, color, bold, italic)

        return self._styles[key]

    def get_style_count(self) -> int:
        return len(self._styles)

    def get_request_count(self) -> int:
        return self._request_count

    def get_total_memory(self) -> int:
        return sum(s.__sizeof__() for s in self._styles.values())


# ============================================================
# CONTEXT - Character in Document
# ============================================================

class Character:
    """
    Context: A single character in the document.

    Extrinsic state (unique per character):
    - the character itself
    - row and column position

    Intrinsic state (shared via Flyweight):
    - style reference (font, size, color, etc.)
    """

    def __init__(self, char: str, row: int, col: int, style: CharacterStyle):
        self.char = char
        self.row = row
        self.col = col
        self.style = style  # Reference to shared flyweight

    def render(self) -> str:
        return self.style.render(self.char, self.row, self.col)

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.char)
        size += sys.getsizeof(self.row)
        size += sys.getsizeof(self.col)
        # Only count the reference, not the shared style object
        size += sys.getsizeof(self.style)
        return size


# ============================================================
# CLIENT - Text Editor Document
# ============================================================

class Document:
    """A document that stores characters with formatting"""

    def __init__(self):
        self.characters: List[Character] = []
        self.style_factory = StyleFactory()
        self._current_style_params = {
            "font": "Arial",
            "size": 12,
            "color": "black",
            "bold": False,
            "italic": False,
        }

    def set_style(self, **kwargs):
        """Set current typing style"""
        self._current_style_params.update(kwargs)

    def type_text(self, text: str, row: int, start_col: int):
        """Type text at a position using current style"""
        style = self.style_factory.get_style(**self._current_style_params)
        for i, char in enumerate(text):
            self.characters.append(Character(char, row, start_col + i, style))

    def render(self, max_chars: int = 50):
        """Render the document (show sample)"""
        print(f"\n  Document ({len(self.characters)} characters):")
        for char in self.characters[:max_chars]:
            print(f"    {char.render()}")
        if len(self.characters) > max_chars:
            print(f"    ... and {len(self.characters) - max_chars} more")

    def get_memory_stats(self) -> Tuple[int, int]:
        """Calculate memory usage"""
        char_memory = sum(c.__sizeof__() for c in self.characters)
        style_memory = self.style_factory.get_total_memory()
        return char_memory, style_memory


# ============================================================
# WITHOUT FLYWEIGHT (for comparison)
# ============================================================

class CharacterWithoutFlyweight:
    """Character that stores all style data directly (no sharing)"""

    def __init__(self, char: str, row: int, col: int,
                 font: str, size: int, color: str, bold: bool, italic: bool):
        self.char = char
        self.row = row
        self.col = col
        self.font = font
        self.size = size
        self.color = color
        self.bold = bold
        self.italic = italic
        # Each character has its own copy of font data!
        self._glyph_data = f"[GlyphTable:{font}:{size}]" * 100
        self._metrics = f"[FontMetrics:{font}:{size}]" * 50

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.char)
        size += sys.getsizeof(self.row)
        size += sys.getsizeof(self.col)
        size += sys.getsizeof(self.font)
        size += sys.getsizeof(self.size)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self._glyph_data)
        size += sys.getsizeof(self._metrics)
        return size


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Flyweight Pattern - Text Editor Character Formatting")
    print("=" * 70)

    # Example 1: Build a document with mixed formatting
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Document with Mixed Formatting")
    print("=" * 70)

    doc = Document()

    # Type a title (bold, large)
    doc.set_style(font="Arial", size=24, color="black", bold=True)
    doc.type_text("Design Patterns", row=0, start_col=0)

    # Type subtitle (italic)
    doc.set_style(font="Arial", size=16, color="gray", bold=False, italic=True)
    doc.type_text("A Practical Guide", row=1, start_col=0)

    # Type body text (regular)
    doc.set_style(font="Times", size=12, color="black", italic=False)
    doc.type_text("The Flyweight pattern is used when you need to create a large ", row=3, start_col=0)
    doc.type_text("number of objects that share common properties. Instead of ", row=4, start_col=0)
    doc.type_text("storing duplicate data in each object, shared data is extracted ", row=5, start_col=0)
    doc.type_text("into flyweight objects that are reused.", row=6, start_col=0)

    # Type a keyword (bold, colored)
    doc.set_style(font="Courier", size=12, color="blue", bold=True)
    doc.type_text("class Flyweight:", row=8, start_col=4)

    # Type code (monospace)
    doc.set_style(font="Courier", size=12, color="green", bold=False)
    doc.type_text("pass", row=9, start_col=8)

    doc.render(max_chars=20)

    # Example 2: Memory comparison
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Memory Savings Analysis")
    print("=" * 70)

    char_mem, style_mem = doc.get_memory_stats()
    total_with = char_mem + style_mem

    print(f"\n  WITH Flyweight:")
    print(f"    Characters: {len(doc.characters)}")
    print(f"    Unique styles: {doc.style_factory.get_style_count()}")
    print(f"    Style requests: {doc.style_factory.get_request_count()}")
    print(f"    Character memory: {char_mem:,} bytes")
    print(f"    Style memory: {style_mem:,} bytes")
    print(f"    Total: {total_with:,} bytes ({total_with/1024:.2f} KB)")

    # Compare with non-flyweight approach
    chars_no_fw = []
    for c in doc.characters:
        chars_no_fw.append(CharacterWithoutFlyweight(
            c.char, c.row, c.col,
            c.style.font, c.style.size, c.style.color,
            c.style.bold, c.style.italic
        ))
    total_without = sum(c.__sizeof__() for c in chars_no_fw)

    print(f"\n  WITHOUT Flyweight:")
    print(f"    Characters: {len(chars_no_fw)}")
    print(f"    Total: {total_without:,} bytes ({total_without/1024:.2f} KB)")

    savings = total_without - total_with
    print(f"\n  SAVINGS: {savings:,} bytes ({savings/1024:.2f} KB)")
    if total_without > 0:
        print(f"  Reduction: {savings/total_without*100:.1f}%")

    # Example 3: Large document simulation
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Large Document (10,000 characters)")
    print("=" * 70)

    large_doc = Document()

    # Simulate a large document with 5 different styles
    styles = [
        {"font": "Arial", "size": 12, "color": "black"},
        {"font": "Arial", "size": 12, "color": "black", "bold": True},
        {"font": "Arial", "size": 12, "color": "blue"},
        {"font": "Courier", "size": 11, "color": "green"},
        {"font": "Times", "size": 14, "color": "black", "italic": True},
    ]

    import random
    random.seed(42)
    text = "Lorem ipsum dolor sit amet consectetur adipiscing elit " * 200

    for i, char in enumerate(text[:10000]):
        style = random.choice(styles)
        large_doc.set_style(**style)
        large_doc.type_text(char, row=i // 80, start_col=i % 80)

    char_mem, style_mem = large_doc.get_memory_stats()
    total_with = char_mem + style_mem

    print(f"\n  Characters: {len(large_doc.characters):,}")
    print(f"  Unique styles created: {large_doc.style_factory.get_style_count()}")
    print(f"  Style requests served: {large_doc.style_factory.get_request_count():,}")
    print(f"  Memory (with Flyweight): {total_with:,} bytes ({total_with/1024:.1f} KB)")

    # Estimate without flyweight
    avg_char_no_fw = chars_no_fw[0].__sizeof__() if chars_no_fw else 500
    est_without = avg_char_no_fw * len(large_doc.characters)
    print(f"  Memory (without Flyweight): ~{est_without:,} bytes ({est_without/1024:.1f} KB)")
    print(f"  Estimated savings: ~{(est_without - total_with)/1024:.1f} KB")

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. INTRINSIC vs EXTRINSIC STATE:
   - Intrinsic (shared): font, size, color, bold, italic + glyph data
   - Extrinsic (unique): character value, row, column position
   - Flyweight stores intrinsic; context stores extrinsic

2. SHARING THROUGH FACTORY:
   - StyleFactory ensures identical styles are created only once
   - 10,000 characters might use only 5 unique style objects
   - Factory serves as a cache/pool of flyweights

3. MEMORY SAVINGS:
   - Without Flyweight: each character stores full font data
   - With Flyweight: characters share font data via references
   - Savings grow with more characters sharing fewer styles

4. REAL-WORLD EXAMPLES:
   - Word processors (Microsoft Word, Google Docs)
   - Code editors (syntax highlighting styles)
   - Web browsers (CSS computed styles)
   - Game engines (shared textures/sprites)

5. TRADE-OFFS:
   - CPU vs Memory: looking up flyweights costs CPU time
   - Complexity: separating intrinsic/extrinsic state adds design effort
   - Worth it when: many objects, significant shared state, memory constrained
""")
