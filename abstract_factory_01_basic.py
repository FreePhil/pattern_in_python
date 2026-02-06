"""
ABSTRACT FACTORY PATTERN - Basic Tutorial Example

The Abstract Factory Pattern provides an interface for creating families of related
or dependent objects without specifying their concrete classes.

Real-world analogy: A furniture store that sells different style families
(Modern, Victorian, Art Deco). Each family has matching chair, sofa, and table.
You don't mix Victorian chairs with Modern sofas - you get a complete matching set.

Key Concept: Create families of related objects that are designed to work together.
"""

# ============================================================
# ABSTRACT PRODUCTS
# ============================================================

class Button:
    """Abstract product - Button interface"""
    def paint(self):
        raise NotImplementedError()


class Checkbox:
    """Abstract product - Checkbox interface"""
    def paint(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - WINDOWS FAMILY
# ============================================================

class WindowsButton(Button):
    """Concrete product - Windows-style button"""
    def paint(self):
        return "[Windows Button] Flat, blue, modern style"


class WindowsCheckbox(Checkbox):
    """Concrete product - Windows-style checkbox"""
    def paint(self):
        return "[Windows Checkbox] Square with checkmark"


# ============================================================
# CONCRETE PRODUCTS - MAC FAMILY
# ============================================================

class MacButton(Button):
    """Concrete product - Mac-style button"""
    def paint(self):
        return "[Mac Button] Rounded, sleek, minimalist"


class MacCheckbox(Checkbox):
    """Concrete product - Mac-style checkbox"""
    def paint(self):
        return "[Mac Checkbox] Circle with smooth animation"


# ============================================================
# CONCRETE PRODUCTS - LINUX FAMILY
# ============================================================

class LinuxButton(Button):
    """Concrete product - Linux-style button"""
    def paint(self):
        return "[Linux Button] Customizable, open-source theme"


class LinuxCheckbox(Checkbox):
    """Concrete product - Linux-style checkbox"""
    def paint(self):
        return "[Linux Checkbox] GTK-styled, configurable"


# ============================================================
# ABSTRACT FACTORY
# ============================================================

class GUIFactory:
    """Abstract factory - defines interface for creating UI families"""
    def create_button(self) -> Button:
        raise NotImplementedError()

    def create_checkbox(self) -> Checkbox:
        raise NotImplementedError()


# ============================================================
# CONCRETE FACTORIES
# ============================================================

class WindowsFactory(GUIFactory):
    """Concrete factory - creates Windows UI family"""
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()


class MacFactory(GUIFactory):
    """Concrete factory - creates Mac UI family"""
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()


class LinuxFactory(GUIFactory):
    """Concrete factory - creates Linux UI family"""
    def create_button(self) -> Button:
        return LinuxButton()

    def create_checkbox(self) -> Checkbox:
        return LinuxCheckbox()


# ============================================================
# CLIENT CODE
# ============================================================

class Application:
    """Client code - works with factories through abstract interface"""
    def __init__(self, factory: GUIFactory):
        self.factory = factory
        self.button = None
        self.checkbox = None

    def create_ui(self):
        """Create UI components using the factory"""
        self.button = self.factory.create_button()
        self.checkbox = self.factory.create_checkbox()

    def render(self):
        """Render the UI"""
        return f"{self.button.paint()}\n{self.checkbox.paint()}"


# ============================================================
# WITHOUT ABSTRACT FACTORY (for comparison)
# ============================================================

def create_ui_without_factory(os_type):
    """Without abstract factory - uses if/elif"""
    if os_type == "windows":
        button = WindowsButton()
        checkbox = WindowsCheckbox()
    elif os_type == "mac":
        button = MacButton()
        checkbox = MacCheckbox()
    elif os_type == "linux":
        button = LinuxButton()
        checkbox = LinuxCheckbox()
    else:
        raise ValueError("Unknown OS type")

    return button.paint() + "\n" + checkbox.paint()


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("      Abstract Factory Pattern - GUI Toolkit Example")
    print("="*70)

    # Method 1: Using Abstract Factory
    print("\n1. USING ABSTRACT FACTORY PATTERN")
    print("-" * 70)

    print("\nWindows Application:")
    windows_factory = WindowsFactory()
    app1 = Application(windows_factory)
    app1.create_ui()
    print(app1.render())

    print("\nMac Application:")
    mac_factory = MacFactory()
    app2 = Application(mac_factory)
    app2.create_ui()
    print(app2.render())

    print("\nLinux Application:")
    linux_factory = LinuxFactory()
    app3 = Application(linux_factory)
    app3.create_ui()
    print(app3.render())

    # Method 2: Without Abstract Factory (for comparison)
    print("\n\n2. WITHOUT ABSTRACT FACTORY (if/elif approach)")
    print("-" * 70)

    print("\nWindows UI:")
    print(create_ui_without_factory("windows"))

    print("\nMac UI:")
    print(create_ui_without_factory("mac"))

    # Method 3: Runtime factory selection
    print("\n\n3. RUNTIME FACTORY SELECTION (Practical example)")
    print("-" * 70)

    import platform

    def get_factory_for_os():
        """Select factory based on actual operating system"""
        system = platform.system()
        if system == "Windows":
            return WindowsFactory()
        elif system == "Darwin":  # macOS
            return MacFactory()
        else:  # Linux and others
            return LinuxFactory()

    factory = get_factory_for_os()
    app = Application(factory)
    app.create_ui()

    print(f"Detected OS: {platform.system()}")
    print("Rendering native UI:")
    print(app.render())

    # Method 4: Multiple applications with same factory
    print("\n\n4. FAMILY CONSISTENCY (Key advantage)")
    print("-" * 70)

    print("\nAll Windows components (consistent family):")
    win_factory = WindowsFactory()
    components = [
        win_factory.create_button(),
        win_factory.create_checkbox(),
        win_factory.create_button(),
        win_factory.create_checkbox()
    ]
    for i, component in enumerate(components, 1):
        print(f"  Component {i}: {component.paint()}")

    print("\nMixing components (BAD - inconsistent):")
    mixed = [
        WindowsButton(),
        MacCheckbox(),      # Wrong! Doesn't match
        LinuxButton(),      # Wrong! Doesn't match
        WindowsCheckbox()
    ]
    print("  Warning: UI looks inconsistent!")
    for i, component in enumerate(mixed, 1):
        print(f"  Component {i}: {component.paint()}")

    print("\n\n" + "="*70)
    print("KEY CONCEPTS:")
    print("="*70)
    print("""
1. ABSTRACT FACTORY:
   - Creates families of related objects
   - Ensures products are compatible
   - Client code is decoupled from concrete classes

2. COMPONENTS:
   - Abstract Products: Button, Checkbox
   - Concrete Products: WindowsButton, MacButton, etc.
   - Abstract Factory: GUIFactory
   - Concrete Factories: WindowsFactory, MacFactory
   - Client: Application

3. FAMILIES:
   - Windows Family: WindowsButton + WindowsCheckbox
   - Mac Family: MacButton + MacCheckbox
   - Linux Family: LinuxButton + LinuxCheckbox
   - All components in a family are compatible

4. BENEFITS:
   - Products in a family are guaranteed to work together
   - Easy to swap entire families (change one line)
   - Isolates concrete classes from client
   - Adding new families is easy

5. WHEN TO USE:
   - System needs multiple families of related products
   - Products must be used together
   - Want to enforce constraints (no mixing families)
   - Need to configure system with different product families

6. VS FACTORY METHOD:
   - Factory Method: Creates ONE product
   - Abstract Factory: Creates FAMILY of products

7. PATTERN STRUCTURE:
   AbstractFactory
      ├── create_button() → Button
      └── create_checkbox() → Checkbox

   WindowsFactory : AbstractFactory
      ├── create_button() → WindowsButton
      └── create_checkbox() → WindowsCheckbox
""")

    print("\n" + "="*70)
    print("PATTERN STRUCTURE:")
    print("="*70)
    print("""
    GUIFactory (Abstract Factory)
        ├── create_button()
        └── create_checkbox()
        ▲
        │ implements
        │
        ├── WindowsFactory
        │      ├── create_button() → WindowsButton
        │      └── create_checkbox() → WindowsCheckbox
        │
        ├── MacFactory
        │      ├── create_button() → MacButton
        │      └── create_checkbox() → MacCheckbox
        │
        └── LinuxFactory
               ├── create_button() → LinuxButton
               └── create_checkbox() → LinuxCheckbox

    Client (Application) only knows about abstract interfaces,
    not concrete implementations.
""")
