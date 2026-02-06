"""
ABSTRACT FACTORY PATTERN - UI Theme System

This example demonstrates how Abstract Factory can create families of themed
UI components (buttons, panels, inputs) for different visual themes
(Light, Dark, High Contrast).

Ensuring all UI elements in a theme are visually consistent -
you can't mix a dark button with a light panel.
"""


# ============================================================
# ABSTRACT PRODUCTS
# ============================================================

class Button:
    def render(self):
        raise NotImplementedError()

    def get_style(self):
        raise NotImplementedError()


class Panel:
    def render(self, content):
        raise NotImplementedError()

    def get_style(self):
        raise NotImplementedError()


class TextInput:
    def render(self, placeholder=""):
        raise NotImplementedError()

    def get_style(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - LIGHT THEME
# ============================================================

class LightButton(Button):
    def render(self):
        return "[  OK  ]  (white bg, dark text, subtle shadow)"

    def get_style(self):
        return {"bg": "#FFFFFF", "fg": "#333333", "border": "#CCCCCC"}


class LightPanel(Panel):
    def render(self, content):
        return (
            f"+----------------------------------------------+\n"
            f"|  {content:<44}|\n"
            f"+----------------------------------------------+"
        )

    def get_style(self):
        return {"bg": "#F5F5F5", "fg": "#333333", "border": "#E0E0E0"}


class LightTextInput(TextInput):
    def render(self, placeholder=""):
        return f"[  {placeholder:<30}  ]  (white bg)"

    def get_style(self):
        return {"bg": "#FFFFFF", "fg": "#333333", "border": "#CCCCCC"}


# ============================================================
# CONCRETE PRODUCTS - DARK THEME
# ============================================================

class DarkButton(Button):
    def render(self):
        return "[[  OK  ]]  (dark bg, light text, glow effect)"

    def get_style(self):
        return {"bg": "#2D2D2D", "fg": "#E0E0E0", "border": "#555555"}


class DarkPanel(Panel):
    def render(self, content):
        return (
            f"#==============================================#\n"
            f"#  {content:<44}#\n"
            f"#==============================================#"
        )

    def get_style(self):
        return {"bg": "#1E1E1E", "fg": "#D4D4D4", "border": "#3E3E3E"}


class DarkTextInput(TextInput):
    def render(self, placeholder=""):
        return f"[[  {placeholder:<30}  ]]  (dark bg)"

    def get_style(self):
        return {"bg": "#2D2D2D", "fg": "#E0E0E0", "border": "#555555"}


# ============================================================
# CONCRETE PRODUCTS - HIGH CONTRAST THEME
# ============================================================

class HighContrastButton(Button):
    def render(self):
        return "***[  OK  ]***  (black bg, yellow text, thick border)"

    def get_style(self):
        return {"bg": "#000000", "fg": "#FFFF00", "border": "#FFFFFF"}


class HighContrastPanel(Panel):
    def render(self, content):
        return (
            f"*================================================*\n"
            f"*  {content:<46}*\n"
            f"*================================================*"
        )

    def get_style(self):
        return {"bg": "#000000", "fg": "#FFFFFF", "border": "#FFFFFF"}


class HighContrastTextInput(TextInput):
    def render(self, placeholder=""):
        return f"***[  {placeholder:<28}  ]***  (black bg, white text)"

    def get_style(self):
        return {"bg": "#000000", "fg": "#FFFFFF", "border": "#FFFFFF"}


# ============================================================
# ABSTRACT FACTORY
# ============================================================

class ThemeFactory:
    """Abstract factory for creating themed UI component families"""

    def create_button(self) -> Button:
        raise NotImplementedError()

    def create_panel(self) -> Panel:
        raise NotImplementedError()

    def create_text_input(self) -> TextInput:
        raise NotImplementedError()

    def get_theme_name(self) -> str:
        raise NotImplementedError()


# ============================================================
# CONCRETE FACTORIES
# ============================================================

class LightThemeFactory(ThemeFactory):
    def create_button(self):
        return LightButton()

    def create_panel(self):
        return LightPanel()

    def create_text_input(self):
        return LightTextInput()

    def get_theme_name(self):
        return "Light Theme"


class DarkThemeFactory(ThemeFactory):
    def create_button(self):
        return DarkButton()

    def create_panel(self):
        return DarkPanel()

    def create_text_input(self):
        return DarkTextInput()

    def get_theme_name(self):
        return "Dark Theme"


class HighContrastThemeFactory(ThemeFactory):
    def create_button(self):
        return HighContrastButton()

    def create_panel(self):
        return HighContrastPanel()

    def create_text_input(self):
        return HighContrastTextInput()

    def get_theme_name(self):
        return "High Contrast Theme"


# ============================================================
# THEME REGISTRY
# ============================================================

class ThemeRegistry:
    """Registry for available themes with easy switching"""

    THEMES = {
        "light": LightThemeFactory,
        "dark": DarkThemeFactory,
        "high_contrast": HighContrastThemeFactory,
    }

    @classmethod
    def get_factory(cls, theme_name: str) -> ThemeFactory:
        theme_name = theme_name.lower()
        if theme_name not in cls.THEMES:
            available = ", ".join(cls.THEMES.keys())
            raise ValueError(f"Unknown theme '{theme_name}'. Available: {available}")
        return cls.THEMES[theme_name]()

    @classmethod
    def register_theme(cls, name: str, factory_class):
        cls.THEMES[name.lower()] = factory_class

    @classmethod
    def list_themes(cls):
        return list(cls.THEMES.keys())


# ============================================================
# CLIENT CODE
# ============================================================

class ApplicationUI:
    """Application that renders UI using themed components"""

    def __init__(self, factory: ThemeFactory):
        self.factory = factory

    def render_login_form(self):
        theme = self.factory.get_theme_name()
        panel = self.factory.create_panel()
        username_input = self.factory.create_text_input()
        password_input = self.factory.create_text_input()
        button = self.factory.create_button()

        print(f"\n{'='*60}")
        print(f"  LOGIN FORM - {theme}")
        print(f"{'='*60}")
        print(f"\n{panel.render('Login to Your Account')}")
        print(f"\n  Username:")
        print(f"  {username_input.render('Enter your username')}")
        print(f"\n  Password:")
        print(f"  {password_input.render('Enter your password')}")
        print(f"\n  {button.render()}")


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Abstract Factory Pattern - UI Theme System")
    print("=" * 70)

    # Example 1: Render same UI with different themes
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Same UI, Different Themes")
    print("=" * 70)

    for theme_name in ThemeRegistry.list_themes():
        factory = ThemeRegistry.get_factory(theme_name)
        app = ApplicationUI(factory)
        app.render_login_form()

    # Example 2: Theme switching at runtime
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Runtime Theme Switching")
    print("=" * 70)

    print("\nUser preference: dark")
    factory = ThemeRegistry.get_factory("dark")
    app = ApplicationUI(factory)
    app.render_login_form()

    print("\nUser switches to: high_contrast")
    factory = ThemeRegistry.get_factory("high_contrast")
    app = ApplicationUI(factory)
    app.render_login_form()

    # Example 3: Style consistency check
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Style Consistency Within a Theme")
    print("=" * 70)

    for theme_name in ThemeRegistry.list_themes():
        factory = ThemeRegistry.get_factory(theme_name)
        print(f"\n{factory.get_theme_name()} styles:")
        print(f"  Button:    {factory.create_button().get_style()}")
        print(f"  Panel:     {factory.create_panel().get_style()}")
        print(f"  Input:     {factory.create_text_input().get_style()}")

    # Example 4: Custom theme registration
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Registering a Custom Theme")
    print("=" * 70)

    class OceanThemeFactory(ThemeFactory):
        def create_button(self):
            return LightButton()

        def create_panel(self):
            return LightPanel()

        def create_text_input(self):
            return LightTextInput()

        def get_theme_name(self):
            return "Ocean Theme"

    ThemeRegistry.register_theme("ocean", OceanThemeFactory)
    print(f"Available themes: {ThemeRegistry.list_themes()}")

    ocean_factory = ThemeRegistry.get_factory("ocean")
    app = ApplicationUI(ocean_factory)
    app.render_login_form()

    print("\n\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. THEME CONSISTENCY:
   - All components from one factory share the same visual style
   - Can't accidentally mix dark buttons with light panels

2. EASY THEME SWITCHING:
   - Change one factory, all components update
   - No if/else scattered through rendering code

3. EXTENSIBILITY:
   - Add new themes without modifying existing code
   - Register custom themes at runtime

4. REAL-WORLD EXAMPLES:
   - VS Code themes (Dark+, Light+, High Contrast)
   - Android Material Design themes
   - Web CSS theme systems
   - Operating system appearance settings
""")
