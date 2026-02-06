"""
DECORATOR PATTERN - Text Formatting Example

Scenario: You have text that needs various formatting operations:
- Make it bold
- Make it italic
- Make it uppercase
- Add HTML tags
- Add markdown formatting
- Add color codes

Each decorator adds a formatting layer without modifying the original text.
"""

# ============================================================
# COMPONENT INTERFACE
# ============================================================

class TextComponent:
    """Base interface for text components"""
    def get_text(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE COMPONENT
# ============================================================

class PlainText(TextComponent):
    """Concrete component - plain text without any formatting"""
    def __init__(self, text):
        self._text = text

    def get_text(self):
        return self._text


# ============================================================
# DECORATOR BASE CLASS
# ============================================================

class TextDecorator(TextComponent):
    """Base decorator for text formatting"""
    def __init__(self, text_component):
        self._component = text_component

    def get_text(self):
        return self._component.get_text()


# ============================================================
# CONCRETE DECORATORS
# ============================================================

class BoldDecorator(TextDecorator):
    """Makes text bold using HTML tags"""
    def get_text(self):
        return f"<b>{self._component.get_text()}</b>"


class ItalicDecorator(TextDecorator):
    """Makes text italic using HTML tags"""
    def get_text(self):
        return f"<i>{self._component.get_text()}</i>"


class UnderlineDecorator(TextDecorator):
    """Underlines text using HTML tags"""
    def get_text(self):
        return f"<u>{self._component.get_text()}</u>"


class UppercaseDecorator(TextDecorator):
    """Converts text to uppercase"""
    def get_text(self):
        return self._component.get_text().upper()


class MarkdownBoldDecorator(TextDecorator):
    """Makes text bold using Markdown syntax"""
    def get_text(self):
        return f"**{self._component.get_text()}**"


class MarkdownItalicDecorator(TextDecorator):
    """Makes text italic using Markdown syntax"""
    def get_text(self):
        return f"*{self._component.get_text()}*"


class MarkdownCodeDecorator(TextDecorator):
    """Wraps text as inline code in Markdown"""
    def get_text(self):
        return f"`{self._component.get_text()}`"


class QuoteDecorator(TextDecorator):
    """Adds quotation marks"""
    def get_text(self):
        return f'"{self._component.get_text()}"'


class ParenthesesDecorator(TextDecorator):
    """Wraps text in parentheses"""
    def get_text(self):
        return f"({self._component.get_text()})"


class BracketsDecorator(TextDecorator):
    """Wraps text in square brackets"""
    def get_text(self):
        return f"[{self._component.get_text()}]"


class ColorDecorator(TextDecorator):
    """Adds ANSI color codes for terminal output"""
    COLORS = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'reset': '\033[0m'
    }

    def __init__(self, text_component, color='reset'):
        super().__init__(text_component)
        self.color = color

    def get_text(self):
        color_code = self.COLORS.get(self.color, self.COLORS['reset'])
        reset_code = self.COLORS['reset']
        return f"{color_code}{self._component.get_text()}{reset_code}"


class PrefixDecorator(TextDecorator):
    """Adds a prefix to the text"""
    def __init__(self, text_component, prefix):
        super().__init__(text_component)
        self.prefix = prefix

    def get_text(self):
        return f"{self.prefix}{self._component.get_text()}"


class SuffixDecorator(TextDecorator):
    """Adds a suffix to the text"""
    def __init__(self, text_component, suffix):
        super().__init__(text_component)
        self.suffix = suffix

    def get_text(self):
        return f"{self._component.get_text()}{self.suffix}"


class BoxDecorator(TextDecorator):
    """Draws a box around the text"""
    def get_text(self):
        text = self._component.get_text()
        length = len(text)
        border = "+" + "-" * (length + 2) + "+"
        return f"{border}\n| {text} |\n{border}"


# ============================================================
# CLIENT CODE
# ============================================================

def display(description, text_component):
    """Helper to display formatted text"""
    print(f"\n{description}")
    print("-" * 60)
    print(text_component.get_text())
    print()


if __name__ == "__main__":
    print("="*60)
    print("        Decorator Pattern - Text Formatting")
    print("="*60)

    original = "Hello, World!"

    # Example 1: Plain text
    display(
        "1. Plain text (no decorators):",
        PlainText(original)
    )

    # Example 2: Bold text
    display(
        "2. Bold text (HTML):",
        BoldDecorator(PlainText(original))
    )

    # Example 3: Bold and italic
    display(
        "3. Bold and italic (HTML):",
        BoldDecorator(ItalicDecorator(PlainText(original)))
    )

    # Example 4: Bold, italic, and underlined
    display(
        "4. Bold, italic, and underlined:",
        BoldDecorator(
            ItalicDecorator(
                UnderlineDecorator(
                    PlainText(original)
                )
            )
        )
    )

    # Example 5: Uppercase with quotes
    display(
        "5. Uppercase with quotes:",
        QuoteDecorator(
            UppercaseDecorator(
                PlainText(original)
            )
        )
    )

    # Example 6: Markdown formatting
    display(
        "6. Markdown bold and italic:",
        MarkdownBoldDecorator(
            MarkdownItalicDecorator(
                PlainText(original)
            )
        )
    )

    # Example 7: Inline code with brackets
    display(
        "7. Markdown code in brackets:",
        BracketsDecorator(
            MarkdownCodeDecorator(
                PlainText("print('Hello')")
            )
        )
    )

    # Example 8: Colored text (terminal)
    display(
        "8. Colored text (terminal - red):",
        ColorDecorator(
            BoldDecorator(
                PlainText("WARNING!")
            ),
            color='red'
        )
    )

    # Example 9: Prefix and suffix
    display(
        "9. With prefix and suffix:",
        PrefixDecorator(
            SuffixDecorator(
                PlainText("Important Message"),
                suffix=" ⚠️"
            ),
            prefix="🔔 "
        )
    )

    # Example 10: Text in a box
    display(
        "10. Text in a box:",
        BoxDecorator(
            PlainText("Special Announcement")
        )
    )

    # Example 11: Complex combination
    display(
        "11. Complex combination:",
        BoxDecorator(
            PrefixDecorator(
                SuffixDecorator(
                    BoldDecorator(
                        UppercaseDecorator(
                            PlainText("Premium Feature")
                        )
                    ),
                    suffix=" ⭐"
                ),
                prefix="✨ "
            )
        )
    )

    # Example 12: Building a formatted message step by step
    print("\n12. Building formatted message step by step:")
    print("-" * 60)

    message = PlainText("Build successful")
    print(f"Step 1 - Plain: {message.get_text()}")

    message = PrefixDecorator(message, "✓ ")
    print(f"Step 2 - Prefix: {message.get_text()}")

    message = ColorDecorator(message, 'green')
    print(f"Step 3 - Color: {message.get_text()}")

    message = BoldDecorator(message)
    print(f"Step 4 - Bold: {message.get_text()}")

    print("\n" + "="*60)
    print("🔑 KEY BENEFITS:")
    print("="*60)
    print("""
1. COMPOSABILITY:
   ✓ Combine decorators in any order
   ✓ Create complex formatting from simple pieces

2. FLEXIBILITY:
   ✓ Add/remove formatting at runtime
   ✓ Same decorator can be applied multiple times

3. SINGLE RESPONSIBILITY:
   ✓ Each decorator does ONE thing
   ✓ BoldDecorator only handles bold
   ✓ ItalicDecorator only handles italic

4. NO MODIFICATION:
   ✓ Original PlainText class never changes
   ✓ Add new formatting without touching existing code

5. REUSABILITY:
   ✓ Decorators work with any TextComponent
   ✓ Can be reused across different text sources
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD APPLICATIONS:")
    print("="*60)
    print("""
- Rich text editors (Word, Google Docs)
- Markdown/HTML renderers
- Terminal output formatting
- Log message formatting
- Template engines
- UI component styling
""")
