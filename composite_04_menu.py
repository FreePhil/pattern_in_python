"""
COMPOSITE PATTERN - Menu System

This example demonstrates the Composite pattern with a GUI menu system
where menu items (leaves) and sub-menus (composites) share a common
interface. This is one of the most classic Composite pattern examples.

Key concepts:
- MenuItems are leaves (no children)
- Menus are composites (contain items and sub-menus)
- Both support display(), get_count(), and search operations
"""

from abc import ABC, abstractmethod
from typing import List, Optional


# ============================================================
# COMPONENT - Common interface for menus and items
# ============================================================

class MenuComponent(ABC):
    """Abstract component for menu system"""

    def __init__(self, name: str):
        self.name = name
        self.enabled = True

    @abstractmethod
    def display(self, indent: int = 0):
        pass

    @abstractmethod
    def get_count(self) -> int:
        """Get total number of items (including nested)"""
        pass

    @abstractmethod
    def find(self, name: str) -> Optional['MenuComponent']:
        """Find a component by name"""
        pass

    def add(self, component: 'MenuComponent'):
        raise NotImplementedError("Cannot add to a menu item")

    def remove(self, component: 'MenuComponent'):
        raise NotImplementedError("Cannot remove from a menu item")

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False


# ============================================================
# LEAF - MenuItem
# ============================================================

class MenuItem(MenuComponent):
    """Leaf node - a clickable menu item"""

    def __init__(self, name: str, shortcut: str = "", action: str = ""):
        super().__init__(name)
        self.shortcut = shortcut
        self.action = action

    def display(self, indent: int = 0):
        prefix = "  " * indent
        status = "" if self.enabled else " (disabled)"
        shortcut = f"  [{self.shortcut}]" if self.shortcut else ""
        print(f"{prefix}- {self.name}{shortcut}{status}")

    def get_count(self) -> int:
        return 1

    def find(self, name: str) -> Optional[MenuComponent]:
        if self.name.lower() == name.lower():
            return self
        return None

    def click(self):
        if self.enabled:
            action = self.action or self.name
            print(f"  Executing: {action}")
        else:
            print(f"  {self.name} is disabled")


class Separator(MenuComponent):
    """A visual separator line in the menu"""

    def __init__(self):
        super().__init__("---")

    def display(self, indent: int = 0):
        prefix = "  " * indent
        print(f"{prefix}  ----------------------")

    def get_count(self) -> int:
        return 0

    def find(self, name: str) -> Optional[MenuComponent]:
        return None


# ============================================================
# COMPOSITE - Menu (contains items and sub-menus)
# ============================================================

class Menu(MenuComponent):
    """Composite node - a menu that contains items and sub-menus"""

    def __init__(self, name: str):
        super().__init__(name)
        self.children: List[MenuComponent] = []

    def add(self, component: MenuComponent):
        self.children.append(component)

    def remove(self, component: MenuComponent):
        self.children.remove(component)

    def display(self, indent: int = 0):
        prefix = "  " * indent
        status = "" if self.enabled else " (disabled)"
        count = self.get_count()
        print(f"{prefix}+ {self.name} ({count} items){status}")

        if self.enabled:
            for child in self.children:
                child.display(indent + 1)

    def get_count(self) -> int:
        total = 0
        for child in self.children:
            total += child.get_count()
        return total

    def find(self, name: str) -> Optional[MenuComponent]:
        if self.name.lower() == name.lower():
            return self
        for child in self.children:
            result = child.find(name)
            if result:
                return result
        return None

    def get_all_items(self) -> List[MenuItem]:
        """Get all menu items (flattened)"""
        items = []
        for child in self.children:
            if isinstance(child, MenuItem):
                items.append(child)
            elif isinstance(child, Menu):
                items.extend(child.get_all_items())
        return items

    def get_enabled_items(self) -> List[MenuItem]:
        """Get only enabled menu items"""
        return [item for item in self.get_all_items() if item.enabled]


# ============================================================
# BUILDER - Convenient menu construction
# ============================================================

def build_application_menu() -> Menu:
    """Build a typical application menu bar"""

    # Main menu bar
    menu_bar = Menu("Menu Bar")

    # File menu
    file_menu = Menu("File")
    file_menu.add(MenuItem("New", "Ctrl+N", "Create new file"))
    file_menu.add(MenuItem("Open", "Ctrl+O", "Open file"))

    # Recent files sub-menu
    recent = Menu("Recent Files")
    recent.add(MenuItem("project.py"))
    recent.add(MenuItem("readme.md"))
    recent.add(MenuItem("config.json"))
    file_menu.add(recent)

    file_menu.add(Separator())
    file_menu.add(MenuItem("Save", "Ctrl+S", "Save file"))
    file_menu.add(MenuItem("Save As...", "Ctrl+Shift+S", "Save file as"))
    file_menu.add(Separator())
    file_menu.add(MenuItem("Exit", "Alt+F4", "Exit application"))

    # Edit menu
    edit_menu = Menu("Edit")
    edit_menu.add(MenuItem("Undo", "Ctrl+Z", "Undo last action"))
    edit_menu.add(MenuItem("Redo", "Ctrl+Y", "Redo last action"))
    edit_menu.add(Separator())
    edit_menu.add(MenuItem("Cut", "Ctrl+X", "Cut selection"))
    edit_menu.add(MenuItem("Copy", "Ctrl+C", "Copy selection"))
    edit_menu.add(MenuItem("Paste", "Ctrl+V", "Paste clipboard"))
    edit_menu.add(Separator())

    # Find sub-menu
    find_menu = Menu("Find & Replace")
    find_menu.add(MenuItem("Find", "Ctrl+F", "Find text"))
    find_menu.add(MenuItem("Replace", "Ctrl+H", "Find and replace"))
    find_menu.add(MenuItem("Find in Files", "Ctrl+Shift+F", "Search in files"))
    edit_menu.add(find_menu)

    # View menu
    view_menu = Menu("View")
    view_menu.add(MenuItem("Zoom In", "Ctrl++"))
    view_menu.add(MenuItem("Zoom Out", "Ctrl+-"))
    view_menu.add(MenuItem("Reset Zoom", "Ctrl+0"))
    view_menu.add(Separator())

    # Panels sub-menu
    panels_menu = Menu("Panels")
    panels_menu.add(MenuItem("Explorer"))
    panels_menu.add(MenuItem("Search"))
    panels_menu.add(MenuItem("Terminal"))
    panels_menu.add(MenuItem("Output"))
    view_menu.add(panels_menu)

    # Help menu
    help_menu = Menu("Help")
    help_menu.add(MenuItem("Documentation", "F1"))
    help_menu.add(MenuItem("Keyboard Shortcuts"))
    help_menu.add(Separator())
    help_menu.add(MenuItem("About"))

    # Assemble menu bar
    menu_bar.add(file_menu)
    menu_bar.add(edit_menu)
    menu_bar.add(view_menu)
    menu_bar.add(help_menu)

    return menu_bar


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Composite Pattern - Menu System")
    print("=" * 70)

    menu_bar = build_application_menu()

    # Example 1: Display full menu
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Full Menu Structure")
    print("=" * 70)
    print()
    menu_bar.display()

    # Example 2: Count items at different levels
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Item Counts (Uniform Interface)")
    print("=" * 70)

    print(f"\n  Total menu items: {menu_bar.get_count()}")

    file_menu = menu_bar.find("File")
    edit_menu = menu_bar.find("Edit")
    view_menu = menu_bar.find("View")
    help_menu = menu_bar.find("Help")

    print(f"  File menu items: {file_menu.get_count()}")
    print(f"  Edit menu items: {edit_menu.get_count()}")
    print(f"  View menu items: {view_menu.get_count()}")
    print(f"  Help menu items: {help_menu.get_count()}")

    # Example 3: Search for items
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Search Through Menu Hierarchy")
    print("=" * 70)

    searches = ["Save", "Find", "Terminal", "About", "NonExistent"]
    for name in searches:
        result = menu_bar.find(name)
        if result:
            print(f"\n  Found '{name}': {result.__class__.__name__}")
            if isinstance(result, MenuItem) and result.shortcut:
                print(f"  Shortcut: {result.shortcut}")
        else:
            print(f"\n  '{name}' not found")

    # Example 4: Disable a sub-menu
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Disable a Sub-Menu")
    print("=" * 70)

    find_menu = menu_bar.find("Find & Replace")
    print("\nBefore disabling 'Find & Replace':")
    find_menu.display(1)

    find_menu.disable()
    print("\nAfter disabling 'Find & Replace':")
    find_menu.display(1)
    print("  (Children are hidden when parent is disabled)")

    find_menu.enable()

    # Example 5: Get all keyboard shortcuts
    print("\n" + "=" * 70)
    print("EXAMPLE 5: All Keyboard Shortcuts")
    print("=" * 70)

    all_items = menu_bar.get_all_items()
    shortcuts = [(item.name, item.shortcut) for item in all_items if item.shortcut]

    print(f"\n  Found {len(shortcuts)} shortcuts:")
    for name, shortcut in shortcuts:
        print(f"  {shortcut:<18} {name}")

    # Example 6: Click a menu item
    print("\n" + "=" * 70)
    print("EXAMPLE 6: Clicking Menu Items")
    print("=" * 70)

    save_item = menu_bar.find("Save")
    print(f"\nClicking '{save_item.name}':")
    save_item.click()

    save_item.disable()
    print(f"\nClicking disabled '{save_item.name}':")
    save_item.click()
    save_item.enable()

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. UNIFORM INTERFACE:
   - Menu and MenuItem both support display(), get_count(), find()
   - Client code treats them identically
   - Recursive operations traverse the tree naturally

2. TREE STRUCTURE:
   - Menu bar contains menus
   - Menus contain items and sub-menus
   - Sub-menus can contain more items and sub-menus
   - Unlimited nesting depth

3. RECURSIVE OPERATIONS:
   - get_count() recursively counts all items
   - find() recursively searches the hierarchy
   - display() recursively renders the tree

4. REAL-WORLD EXAMPLES:
   - Application menu bars (VS Code, Chrome, Word)
   - Context menus (right-click menus)
   - Navigation trees (file explorers)
   - Nested dropdown menus in web apps
""")
