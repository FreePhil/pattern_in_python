"""
FACTORY METHOD PATTERN - Cross-Platform UI Component Factory

This example demonstrates how the Factory Method Pattern enables creating
platform-specific UI components (Windows, Mac, Linux) while maintaining
a consistent interface for the application.

Real-world scenario: A cross-platform application that needs native-looking
UI components on each operating system.
"""

import platform

# ============================================================
# PRODUCT INTERFACES
# ============================================================

class Button:
    """Abstract button component"""
    def render(self):
        raise NotImplementedError()

    def click(self):
        raise NotImplementedError()


class Dialog:
    """Abstract dialog component"""
    def show(self, message):
        raise NotImplementedError()

    def get_result(self):
        raise NotImplementedError()


class Menu:
    """Abstract menu component"""
    def render(self):
        raise NotImplementedError()

    def add_item(self, item):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - WINDOWS
# ============================================================

class WindowsButton(Button):
    """Windows-style button"""
    def __init__(self, label):
        self.label = label
        self.style = "flat, blue background"

    def render(self):
        return f"[Windows Button: {self.label}]"

    def click(self):
        return f"Windows button '{self.label}' clicked with mouse"


class WindowsDialog(Dialog):
    """Windows-style dialog"""
    def __init__(self):
        self.title = "Windows Dialog"
        self.result = None

    def show(self, message):
        output = [
            "+--------------------------------------------------+",
            "|  [X]  Windows Dialog                            |",
            "+--------------------------------------------------+",
            f"|                                                  |",
            f"|  {message:^48}  |",
            f"|                                                  |",
            "|            [  OK  ]    [ Cancel ]                |",
            "+--------------------------------------------------+"
        ]
        return "\n".join(output)

    def get_result(self):
        return "User clicked OK (Windows)"


class WindowsMenu(Menu):
    """Windows-style menu"""
    def __init__(self):
        self.items = []

    def render(self):
        output = ["+------------------------+"]
        for item in self.items:
            output.append(f"| {item:22} |")
        output.append("+------------------------+")
        return "\n".join(output)

    def add_item(self, item):
        self.items.append(item)


# ============================================================
# CONCRETE PRODUCTS - MAC
# ============================================================

class MacButton(Button):
    """Mac-style button"""
    def __init__(self, label):
        self.label = label
        self.style = "rounded, gradient"

    def render(self):
        return f"( {self.label} )"

    def click(self):
        return f"Mac button '{self.label}' clicked with smooth animation"


class MacDialog(Dialog):
    """Mac-style dialog"""
    def __init__(self):
        self.title = "Mac Dialog"
        self.result = None

    def show(self, message):
        output = [
            "  .-----------------------------------------.",
            " /  O  O  O                                  \\",
            "|                                             |",
            f"|          {message:^33}          |",
            "|                                             |",
            "|              ( OK )  ( Cancel )             |",
            " \\                                           /",
            "  '-----------------------------------------'"
        ]
        return "\n".join(output)

    def get_result(self):
        return "User clicked OK (Mac)"


class MacMenu(Menu):
    """Mac-style menu"""
    def __init__(self):
        self.items = []

    def render(self):
        output = [" .-----------------------.",]
        for item in self.items:
            output.append(f" | {item:21} |")
        output.append(" '-----------------------'")
        return "\n".join(output)

    def add_item(self, item):
        self.items.append(item)


# ============================================================
# CONCRETE PRODUCTS - LINUX
# ============================================================

class LinuxButton(Button):
    """Linux/GTK-style button"""
    def __init__(self, label):
        self.label = label
        self.style = "clean, minimal"

    def render(self):
        return f"[ {self.label} ]"

    def click(self):
        return f"Linux button '{self.label}' clicked"


class LinuxDialog(Dialog):
    """Linux/GTK-style dialog"""
    def __init__(self):
        self.title = "Linux Dialog"
        self.result = None

    def show(self, message):
        output = [
            "┌──────────────────────────────────────────────┐",
            "│  Linux Dialog                            [X] │",
            "├──────────────────────────────────────────────┤",
            "│                                              │",
            f"│  {message:^44}│",
            "│                                              │",
            "│                 [ OK ] [Cancel]              │",
            "└──────────────────────────────────────────────┘"
        ]
        return "\n".join(output)

    def get_result(self):
        return "User clicked OK (Linux)"


class LinuxMenu(Menu):
    """Linux/GTK-style menu"""
    def __init__(self):
        self.items = []

    def render(self):
        output = ["┌─────────────────────┐"]
        for item in self.items:
            output.append(f"│ {item:19} │")
        output.append("└─────────────────────┘")
        return "\n".join(output)

    def add_item(self, item):
        self.items.append(item)


# ============================================================
# CREATOR (Factory)
# ============================================================

class UIFactory:
    """Abstract UI factory - defines factory methods for UI components"""

    def create_button(self, label):
        """Factory method for buttons"""
        raise NotImplementedError()

    def create_dialog(self):
        """Factory method for dialogs"""
        raise NotImplementedError()

    def create_menu(self):
        """Factory method for menus"""
        raise NotImplementedError()

    def render_application(self, app_name):
        """Template method - creates complete UI"""
        print(f"\n{'=' * 60}")
        print(f"Rendering {app_name} on {self.__class__.__name__}")
        print("=" * 60)

        # Create components using factory methods
        ok_button = self.create_button("OK")
        cancel_button = self.create_button("Cancel")
        dialog = self.create_dialog()
        menu = self.create_menu()

        # Build menu
        menu.add_item("File")
        menu.add_item("Edit")
        menu.add_item("View")
        menu.add_item("Help")

        # Render all components
        print("\nMenu:")
        print(menu.render())

        print("\nButtons:")
        print(ok_button.render())
        print(cancel_button.render())

        print("\nDialog:")
        print(dialog.show("Welcome to the application!"))

        print(f"\n{ok_button.click()}")
        print(dialog.get_result())


# ============================================================
# CONCRETE CREATORS
# ============================================================

class WindowsUIFactory(UIFactory):
    """Creates Windows-style UI components"""

    def create_button(self, label):
        return WindowsButton(label)

    def create_dialog(self):
        return WindowsDialog()

    def create_menu(self):
        return WindowsMenu()


class MacUIFactory(UIFactory):
    """Creates Mac-style UI components"""

    def create_button(self, label):
        return MacButton(label)

    def create_dialog(self):
        return MacDialog()

    def create_menu(self):
        return MacMenu()


class LinuxUIFactory(UIFactory):
    """Creates Linux-style UI components"""

    def create_button(self, label):
        return LinuxButton(label)

    def create_dialog(self):
        return LinuxDialog()

    def create_menu(self):
        return LinuxMenu()


# ============================================================
# AUTO-DETECTION
# ============================================================

def get_ui_factory():
    """Auto-detect platform and return appropriate factory"""
    system = platform.system().lower()

    if system == "windows":
        return WindowsUIFactory()
    elif system == "darwin":  # macOS
        return MacUIFactory()
    elif system == "linux":
        return LinuxUIFactory()
    else:
        # Default to Linux for unknown platforms
        return LinuxUIFactory()


# ============================================================
# APPLICATION CODE
# ============================================================

class Application:
    """Application that uses UI factory"""

    def __init__(self, factory):
        self.factory = factory
        self.components = {}

    def create_ui(self):
        """Create all UI components"""
        self.components['submit_btn'] = self.factory.create_button("Submit")
        self.components['cancel_btn'] = self.factory.create_button("Cancel")
        self.components['dialog'] = self.factory.create_dialog()
        self.components['main_menu'] = self.factory.create_menu()

        # Setup menu
        menu = self.components['main_menu']
        menu.add_item("New")
        menu.add_item("Open")
        menu.add_item("Save")
        menu.add_item("Exit")

    def run(self):
        """Run the application"""
        print("\n" + "=" * 60)
        print("APPLICATION RUNNING")
        print("=" * 60)

        print("\nMain Menu:")
        print(self.components['main_menu'].render())

        print("\nAction Buttons:")
        print(self.components['submit_btn'].render())
        print(self.components['cancel_btn'].render())

        print("\nUser Actions:")
        print(self.components['submit_btn'].click())
        print(self.components['dialog'].show("Form submitted successfully!"))


# ============================================================
# WITHOUT FACTORY PATTERN (for comparison)
# ============================================================

def create_ui_without_factory(platform_type):
    """Without factory - uses if/elif"""
    if platform_type == "windows":
        button = f"[Windows Button: OK]"
        dialog = "Windows-style dialog box"
    elif platform_type == "mac":
        button = f"( OK )"
        dialog = "Mac-style dialog box"
    elif platform_type == "linux":
        button = f"[ OK ]"
        dialog = "Linux-style dialog box"
    else:
        button = "Generic button"
        dialog = "Generic dialog"

    return button, dialog


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("      Factory Method Pattern - Cross-Platform UI Example")
    print("=" * 70)

    # Example 1: Render on all platforms
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Rendering on Different Platforms")
    print("=" * 70)

    factories = [
        WindowsUIFactory(),
        MacUIFactory(),
        LinuxUIFactory()
    ]

    for factory in factories:
        factory.render_application("MyApp")

    # Example 2: Auto-detect current platform
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Auto-Detect Current Platform")
    print("=" * 70)

    current_platform = platform.system()
    print(f"\nDetected platform: {current_platform}")

    auto_factory = get_ui_factory()
    print(f"Selected factory: {auto_factory.__class__.__name__}")

    auto_factory.render_application("Auto-Detected App")

    # Example 3: Full application
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Complete Application")
    print("=" * 70)

    # Create application with platform-specific factory
    app = Application(WindowsUIFactory())
    app.create_ui()
    app.run()

    app = Application(MacUIFactory())
    app.create_ui()
    app.run()

    # Example 4: Polymorphism demonstration
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Polymorphism - Same Code, Different UIs")
    print("=" * 70)

    def show_confirmation(factory, message):
        """Client code doesn't know which platform"""
        dialog = factory.create_dialog()
        ok_btn = factory.create_button("Confirm")
        cancel_btn = factory.create_button("Decline")

        print(dialog.show(message))
        print(ok_btn.render(), " ", cancel_btn.render())

    print("\nWindows Confirmation:")
    show_confirmation(WindowsUIFactory(), "Delete this file?")

    print("\n\nMac Confirmation:")
    show_confirmation(MacUIFactory(), "Delete this file?")

    print("\n\nLinux Confirmation:")
    show_confirmation(LinuxUIFactory(), "Delete this file?")

    # Example 5: Comparison
    print("\n\n" + "=" * 70)
    print("EXAMPLE 5: Factory vs Non-Factory Approach")
    print("=" * 70)

    print("\nWith Factory Pattern:")
    print("-" * 70)
    factory = MacUIFactory()
    btn = factory.create_button("Test")
    dlg = factory.create_dialog()
    print(f"Button: {btn.render()}")
    print(f"Can call methods: {btn.click()}")
    print("✓ Type-safe, polymorphic, extensible")

    print("\n\nWithout Factory Pattern:")
    print("-" * 70)
    button, dialog = create_ui_without_factory("mac")
    print(f"Button: {button}")
    print(f"Dialog: {dialog}")
    print("✗ Just strings, no polymorphism, hard to extend")

    print("\n\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. CROSS-PLATFORM CONSISTENCY:
   ✓ Same Application code works on all platforms
   ✓ Factory creates platform-specific components
   ✓ UI looks native on each platform
   ✓ No platform-specific code in Application

2. MULTIPLE FACTORY METHODS:
   ✓ create_button() - creates buttons
   ✓ create_dialog() - creates dialogs
   ✓ create_menu() - creates menus
   ✓ All return abstract types

3. RUNTIME PLATFORM DETECTION:
   ✓ Detect OS at runtime
   ✓ Select appropriate factory
   ✓ Application adapts automatically
   ✓ No recompilation needed

4. BENEFITS DEMONSTRATED:
   ✓ Platform independence in application code
   ✓ Easy to add new platforms (add new factory)
   ✓ Consistent component interfaces
   ✓ Native look and feel on each platform

5. REAL-WORLD APPLICATIONS:
   ✓ Cross-platform desktop apps (Electron, Qt)
   ✓ Mobile apps (React Native, Flutter)
   ✓ Game engines (different renderers)
   ✓ Theme systems (light/dark mode)
   ✓ UI component libraries

6. PATTERN STRUCTURE:
   UIFactory (abstract)
      ├── create_button() → returns Button
      ├── create_dialog() → returns Dialog
      └── create_menu() → returns Menu

   WindowsUIFactory (concrete)
      ├── create_button() → returns WindowsButton
      ├── create_dialog() → returns WindowsDialog
      └── create_menu() → returns WindowsMenu

   Application uses UIFactory interface only!

7. ABSTRACT FACTORY vs FACTORY METHOD:
   - This is actually closer to Abstract Factory
   - Multiple related products (Button, Dialog, Menu)
   - Ensures products are compatible
   - Factory Method focuses on single product

8. ADDING NEW PLATFORM:
   Just create new classes:
   - AndroidButton, AndroidDialog, AndroidMenu
   - AndroidUIFactory
   No changes to Application code!

9. WHY NOT if/elif?
   ❌ if/elif: Platform checks scattered everywhere
   ✅ Factory: Platform logic centralized in factory
   ❌ if/elif: Hard to test each platform
   ✅ Factory: Easy to test with mock factories

10. PYTHON-SPECIFIC FEATURES:
    ✓ platform.system() for OS detection
    ✓ Can use factory as context manager
    ✓ Can use decorators for platform-specific code
""")

    print("\n" + "=" * 70)
    print("PRACTICAL USAGE SCENARIOS:")
    print("=" * 70)
    print("""
1. DESKTOP APPLICATIONS:
   - Windows: Win32 API style
   - Mac: Aqua/Cocoa style
   - Linux: GTK/Qt style

2. MOBILE DEVELOPMENT:
   - iOS: UIKit components
   - Android: Material Design
   - Cross-platform frameworks

3. WEB FRAMEWORKS:
   - Different CSS themes
   - Component libraries
   - Responsive designs

4. GAME DEVELOPMENT:
   - DirectX renderer (Windows)
   - Metal renderer (Mac)
   - OpenGL renderer (Linux)
   - Vulkan renderer (All)

5. TESTING:
   - Mock UI for testing
   - Real UI for production
   - Headless UI for CI/CD

6. ACCESSIBILITY:
   - High contrast theme
   - Large text theme
   - Screen reader mode
""")

    print("\n" + "=" * 70)
    print("DESIGN INSIGHTS:")
    print("=" * 70)
    print("""
The Factory Method Pattern shines in UI development because:

1. SEPARATION OF CONCERNS:
   - Application logic separated from UI creation
   - Platform-specific code isolated in factories
   - Easy to maintain and test

2. EXTENSIBILITY:
   - Add new platforms without modifying app
   - Add new components to all platforms
   - Open/Closed Principle in action

3. CONSISTENCY:
   - All components from same factory are compatible
   - Prevents mixing Windows buttons with Mac dialogs
   - Ensures visual coherence

4. TESTABILITY:
   - Mock factory for unit tests
   - Test each platform independently
   - No platform dependencies in tests

This is why frameworks like Qt, wxWidgets, and React Native
use similar patterns for cross-platform development!
""")
