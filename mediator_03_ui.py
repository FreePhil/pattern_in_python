"""
Mediator Pattern - UI Dialog with Interdependent Components
============================================================

This example demonstrates the Mediator pattern in GUI applications where
multiple components need to coordinate their state and behavior.

Key concepts:
1. Complex component interdependencies
2. Event-driven communication
3. Validation coordination
4. State management across components
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Callable
from enum import Enum


# ============================================================================
# WITHOUT MEDIATOR - Tangled UI Components
# ============================================================================

class ButtonWithoutMediator:
    """Button that directly manipulates other components"""

    def __init__(self, label: str):
        self.label = label
        self.enabled = True
        self.text_field = None
        self.checkbox = None

    def click(self):
        if self.enabled:
            print(f"[{self.label}] Clicked")
            # Direct manipulation - tight coupling!
            if self.text_field:
                self.text_field.clear()
            if self.checkbox:
                self.checkbox.uncheck()


class TextFieldWithoutMediator:
    """Text field that directly affects other components"""

    def __init__(self, name: str):
        self.name = name
        self.text = ""
        self.button = None

    def set_text(self, text: str):
        self.text = text
        print(f"[{self.name}] Text: '{text}'")
        # Direct manipulation - tight coupling!
        if self.button:
            self.button.enabled = len(text) > 0


def demonstrate_without_mediator():
    """Show the problems with direct component coupling"""
    print("=" * 70)
    print("WITHOUT MEDIATOR - Tangled UI Components")
    print("=" * 70)

    button = ButtonWithoutMediator("Submit")
    text_field = TextFieldWithoutMediator("Username")

    # Components must know about each other - circular dependencies!
    button.text_field = text_field
    text_field.button = button

    print("\nInteractions:")
    text_field.set_text("John")  # Enables button
    button.click()  # Clears text field

    print("\nProblems:")
    print("- Circular dependencies between components")
    print("- Each component knows about others")
    print("- Hard to add new interactions")
    print("- Business logic scattered across UI components")
    print("- Difficult to test components in isolation")


# ============================================================================
# WITH MEDIATOR - Clean UI Architecture
# ============================================================================

class DialogMediator(ABC):
    """Abstract mediator for dialog components"""

    @abstractmethod
    def notify(self, sender: 'Component', event: str, data: any = None):
        """Components notify mediator of events"""
        pass


class Component(ABC):
    """Base component that communicates through mediator"""

    def __init__(self, name: str, mediator: Optional[DialogMediator] = None):
        self.name = name
        self.mediator = mediator
        self.enabled = True
        self.visible = True

    def set_mediator(self, mediator: DialogMediator):
        self.mediator = mediator


class Button(Component):
    """Button component - no knowledge of other components"""

    def __init__(self, label: str, mediator: Optional[DialogMediator] = None):
        super().__init__(label, mediator)
        self.label = label

    def click(self):
        if self.enabled:
            print(f"[Button:{self.label}] Clicked")
            # Just notify mediator - don't manipulate anything directly
            if self.mediator:
                self.mediator.notify(self, "click")

    def set_enabled(self, enabled: bool):
        self.enabled = enabled
        status = "enabled" if enabled else "disabled"
        print(f"[Button:{self.label}] {status}")


class TextField(Component):
    """Text field component"""

    def __init__(self, label: str, mediator: Optional[DialogMediator] = None):
        super().__init__(label, mediator)
        self.label = label
        self.text = ""

    def set_text(self, text: str):
        old_text = self.text
        self.text = text
        print(f"[TextField:{self.label}] Text changed: '{old_text}' -> '{text}'")
        # Notify mediator of change
        if self.mediator:
            self.mediator.notify(self, "text_changed", text)

    def clear(self):
        self.set_text("")


class CheckBox(Component):
    """Checkbox component"""

    def __init__(self, label: str, mediator: Optional[DialogMediator] = None):
        super().__init__(label, mediator)
        self.label = label
        self.checked = False

    def toggle(self):
        self.checked = not self.checked
        state = "checked" if self.checked else "unchecked"
        print(f"[CheckBox:{self.label}] {state}")
        if self.mediator:
            self.mediator.notify(self, "toggled", self.checked)

    def set_checked(self, checked: bool):
        if self.checked != checked:
            self.checked = checked
            state = "checked" if checked else "unchecked"
            print(f"[CheckBox:{self.label}] {state}")


class ListBox(Component):
    """List box component"""

    def __init__(self, label: str, items: List[str], mediator: Optional[DialogMediator] = None):
        super().__init__(label, mediator)
        self.label = label
        self.items = items
        self.selected_index = -1

    def select(self, index: int):
        if 0 <= index < len(self.items):
            self.selected_index = index
            print(f"[ListBox:{self.label}] Selected: {self.items[index]}")
            if self.mediator:
                self.mediator.notify(self, "selection_changed", self.items[index])

    def get_selected(self) -> Optional[str]:
        if self.selected_index >= 0:
            return self.items[self.selected_index]
        return None


# ============================================================================
# CONCRETE MEDIATOR - Registration Dialog
# ============================================================================

class RegistrationDialog(DialogMediator):
    """Mediator that coordinates a registration form"""

    def __init__(self):
        # Create components
        self.username_field = TextField("Username", self)
        self.password_field = TextField("Password", self)
        self.confirm_password_field = TextField("Confirm Password", self)
        self.terms_checkbox = CheckBox("Accept Terms", self)
        self.newsletter_checkbox = CheckBox("Subscribe to Newsletter", self)
        self.submit_button = Button("Submit", self)
        self.cancel_button = Button("Cancel", self)

        # Initialize state
        self.submit_button.set_enabled(False)

    def notify(self, sender: Component, event: str, data: any = None):
        """Central coordination logic"""

        if event == "text_changed":
            # Validate form whenever any text changes
            self._validate_form()

        elif event == "toggled" and sender == self.terms_checkbox:
            # Submit requires terms acceptance
            self._validate_form()

        elif event == "click" and sender == self.submit_button:
            self._submit_form()

        elif event == "click" and sender == self.cancel_button:
            self._cancel_form()

    def _validate_form(self):
        """Validation logic - only enabled when all conditions met"""
        username = self.username_field.text
        password = self.password_field.text
        confirm = self.confirm_password_field.text
        terms_accepted = self.terms_checkbox.checked

        # Check all conditions
        valid = (
            len(username) >= 3 and
            len(password) >= 8 and
            password == confirm and
            terms_accepted
        )

        # Update submit button
        self.submit_button.set_enabled(valid)

        # Provide feedback
        if len(username) > 0 and len(username) < 3:
            print("  [Validation] Username too short (min 3 characters)")
        if len(password) > 0 and len(password) < 8:
            print("  [Validation] Password too short (min 8 characters)")
        if len(confirm) > 0 and password != confirm:
            print("  [Validation] Passwords don't match")
        if len(username) >= 3 and len(password) >= 8 and password == confirm and not terms_accepted:
            print("  [Validation] Must accept terms to continue")

    def _submit_form(self):
        """Handle form submission"""
        print("\n" + "=" * 50)
        print("FORM SUBMITTED")
        print("=" * 50)
        print(f"Username: {self.username_field.text}")
        print(f"Newsletter: {'Yes' if self.newsletter_checkbox.checked else 'No'}")
        self._clear_form()

    def _cancel_form(self):
        """Handle cancellation"""
        print("\n[Dialog] Form cancelled")
        self._clear_form()

    def _clear_form(self):
        """Reset all fields"""
        self.username_field.clear()
        self.password_field.clear()
        self.confirm_password_field.clear()
        self.terms_checkbox.set_checked(False)
        self.newsletter_checkbox.set_checked(False)


# ============================================================================
# ADVANCED EXAMPLE - Filter Dialog with Complex Dependencies
# ============================================================================

class FilterType(Enum):
    BASIC = "basic"
    ADVANCED = "advanced"


class FilterDialog(DialogMediator):
    """Complex dialog with conditional component visibility"""

    def __init__(self):
        # Filter type selection
        self.filter_type_list = ListBox("Filter Type", ["Basic", "Advanced"], self)

        # Basic filters
        self.basic_search_field = TextField("Search", self)

        # Advanced filters
        self.name_field = TextField("Name", self)
        self.min_price_field = TextField("Min Price", self)
        self.max_price_field = TextField("Max Price", self)
        self.in_stock_checkbox = CheckBox("In Stock Only", self)

        # Action buttons
        self.apply_button = Button("Apply", self)
        self.reset_button = Button("Reset", self)

        # Initial state - show basic filters
        self._show_basic_filters()

    def notify(self, sender: Component, event: str, data: any = None):
        """Coordinate complex component interactions"""

        if event == "selection_changed" and sender == self.filter_type_list:
            # Switch between basic and advanced filters
            if data == "Basic":
                self._show_basic_filters()
            else:
                self._show_advanced_filters()

        elif event == "text_changed":
            # Enable apply button if any filter has value
            self._update_apply_button()

        elif event == "toggled":
            self._update_apply_button()

        elif event == "click" and sender == self.apply_button:
            self._apply_filters()

        elif event == "click" and sender == self.reset_button:
            self._reset_filters()

    def _show_basic_filters(self):
        """Show only basic filter components"""
        print("\n[Dialog] Showing basic filters")
        self.basic_search_field.visible = True

        self.name_field.visible = False
        self.min_price_field.visible = False
        self.max_price_field.visible = False
        self.in_stock_checkbox.visible = False

    def _show_advanced_filters(self):
        """Show only advanced filter components"""
        print("\n[Dialog] Showing advanced filters")
        self.basic_search_field.visible = False

        self.name_field.visible = True
        self.min_price_field.visible = True
        self.max_price_field.visible = True
        self.in_stock_checkbox.visible = True

    def _update_apply_button(self):
        """Enable apply button if any filter has a value"""
        has_value = False

        if self.basic_search_field.visible and self.basic_search_field.text:
            has_value = True

        if self.name_field.visible and (
            self.name_field.text or
            self.min_price_field.text or
            self.max_price_field.text or
            self.in_stock_checkbox.checked
        ):
            has_value = True

        self.apply_button.set_enabled(has_value)

    def _apply_filters(self):
        """Apply the current filters"""
        print("\n" + "=" * 50)
        print("APPLYING FILTERS")
        print("=" * 50)

        if self.basic_search_field.visible:
            print(f"Search: {self.basic_search_field.text}")
        else:
            print(f"Name: {self.name_field.text}")
            print(f"Price Range: {self.min_price_field.text} - {self.max_price_field.text}")
            print(f"In Stock: {self.in_stock_checkbox.checked}")

    def _reset_filters(self):
        """Reset all filters"""
        print("\n[Dialog] Resetting filters")
        self.basic_search_field.clear()
        self.name_field.clear()
        self.min_price_field.clear()
        self.max_price_field.clear()
        self.in_stock_checkbox.set_checked(False)


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_registration_dialog():
    """Demonstrate registration form with validation"""
    print("\n" + "=" * 70)
    print("WITH MEDIATOR - Registration Dialog")
    print("=" * 70)

    dialog = RegistrationDialog()

    print("\n--- Filling in form (validation happening) ---")
    dialog.username_field.set_text("Jo")  # Too short
    dialog.username_field.set_text("John")  # Valid

    dialog.password_field.set_text("pass")  # Too short
    dialog.password_field.set_text("password123")  # Valid

    dialog.confirm_password_field.set_text("password")  # Doesn't match
    dialog.confirm_password_field.set_text("password123")  # Matches

    print("\n--- Trying to submit without accepting terms ---")
    # Button is still disabled

    print("\n--- Accepting terms ---")
    dialog.terms_checkbox.toggle()  # Now submit is enabled

    print("\n--- Opting in to newsletter ---")
    dialog.newsletter_checkbox.toggle()

    print("\n--- Submitting form ---")
    dialog.submit_button.click()


def demonstrate_filter_dialog():
    """Demonstrate filter dialog with conditional visibility"""
    print("\n" + "=" * 70)
    print("WITH MEDIATOR - Filter Dialog with Conditional UI")
    print("=" * 70)

    dialog = FilterDialog()

    print("\n--- Using basic filters ---")
    dialog.basic_search_field.set_text("laptop")
    dialog.apply_button.click()

    print("\n--- Switching to advanced filters ---")
    dialog.filter_type_list.select(1)  # Select "Advanced"

    dialog.name_field.set_text("ThinkPad")
    dialog.min_price_field.set_text("500")
    dialog.max_price_field.set_text("1000")
    dialog.in_stock_checkbox.toggle()

    dialog.apply_button.click()

    print("\n--- Resetting and switching back to basic ---")
    dialog.reset_button.click()
    dialog.filter_type_list.select(0)  # Select "Basic"


def compare_approaches():
    """Compare architectures"""
    print("\n" + "=" * 70)
    print("ARCHITECTURE COMPARISON")
    print("=" * 70)

    print("\nWithout Mediator:")
    print("""
    Button ←→ TextField ←→ CheckBox
      ↕                        ↕
    ListBox ←→ ←→ ←→ ←→ ←→ ←→ Label

    Problems:
    - Components directly reference each other
    - Circular dependencies
    - Validation logic scattered across components
    - Hard to test in isolation
    - Difficult to add new interactions
    """)

    print("\nWith Mediator:")
    print("""
    Button
    TextField
    CheckBox     →  Mediator  →  Business Logic
    ListBox                       Validation
    Label                         State Management

    Benefits:
    - Components are independent
    - No circular dependencies
    - Centralized coordination logic
    - Easy to test components
    - Simple to add new interactions
    """)


def main():
    """Run all demonstrations"""
    demonstrate_without_mediator()
    demonstrate_registration_dialog()
    demonstrate_filter_dialog()
    compare_approaches()

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS")
    print("=" * 70)
    print("""
1. UI components should not directly reference each other
2. Mediator centralizes coordination and validation logic
3. Components remain simple and reusable
4. Easy to implement complex interactions (conditional visibility, validation)
5. Mediator pattern is widely used in GUI frameworks (MVC, MVVM)
6. Trade-off: Mediator can become large (consider splitting into smaller mediators)

Mediator vs Observer:
- Observer: One-to-many notification (publisher doesn't know subscribers)
- Mediator: Many-to-many coordination (mediator knows all components)
- Can be combined: Mediator can use Observer for notifications
    """)


if __name__ == "__main__":
    main()
