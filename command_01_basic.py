"""
Command Pattern - Basic Example: Light Switch
==============================================

The Command pattern encapsulates a request as an object, allowing you to:
- Parameterize clients with different requests
- Queue or log requests
- Support undoable operations

This example demonstrates the basic structure with a simple light switch.

Key Components:
1. Command Interface - Defines execute() and undo() methods
2. Concrete Commands - Implement specific actions (LightOnCommand, LightOffCommand)
3. Receiver - The object that performs the actual work (Light)
4. Invoker - Asks the command to carry out the request (Switch)
"""

from abc import ABC, abstractmethod


# ============================================================================
# RECEIVER - The object that knows how to perform the actual work
# ============================================================================

class Light:
    """The receiver class that contains the business logic."""

    def __init__(self, location: str):
        self.location = location
        self.is_on = False

    def turn_on(self):
        """Turn the light on."""
        self.is_on = True
        print(f"[{self.location}] Light is ON")

    def turn_off(self):
        """Turn the light off."""
        self.is_on = False
        print(f"[{self.location}] Light is OFF")


# ============================================================================
# COMMAND INTERFACE - Defines the contract for all commands
# ============================================================================

class Command(ABC):
    """Abstract base class for all commands."""

    @abstractmethod
    def execute(self):
        """Execute the command."""
        pass

    @abstractmethod
    def undo(self):
        """Undo the command."""
        pass


# ============================================================================
# CONCRETE COMMANDS - Implement specific operations
# ============================================================================

class LightOnCommand(Command):
    """Command to turn a light on."""

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        """Turn the light on."""
        self.light.turn_on()

    def undo(self):
        """Undo by turning the light off."""
        self.light.turn_off()


class LightOffCommand(Command):
    """Command to turn a light off."""

    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        """Turn the light off."""
        self.light.turn_off()

    def undo(self):
        """Undo by turning the light back on."""
        self.light.turn_on()


# ============================================================================
# NULL OBJECT PATTERN - For unassigned commands
# ============================================================================

class NoCommand(Command):
    """A null command that does nothing (Null Object Pattern)."""

    def execute(self):
        pass

    def undo(self):
        pass


# ============================================================================
# INVOKER - Stores and executes commands
# ============================================================================

class Switch:
    """
    The invoker class that executes commands.
    It doesn't know about the receiver or what the command does.
    """

    def __init__(self):
        self.on_command = NoCommand()
        self.off_command = NoCommand()
        self.last_command = NoCommand()

    def set_commands(self, on_command: Command, off_command: Command):
        """Set the commands for the switch."""
        self.on_command = on_command
        self.off_command = off_command

    def press_on(self):
        """Execute the on command."""
        self.on_command.execute()
        self.last_command = self.on_command

    def press_off(self):
        """Execute the off command."""
        self.off_command.execute()
        self.last_command = self.off_command

    def press_undo(self):
        """Undo the last command."""
        print("Undoing last command...")
        self.last_command.undo()


# ============================================================================
# CLIENT CODE
# ============================================================================

def main():
    """Demonstrate the Command pattern with a light switch."""

    print("=" * 60)
    print("COMMAND PATTERN - Basic Light Switch Example")
    print("=" * 60)

    # Create receivers
    living_room_light = Light("Living Room")
    bedroom_light = Light("Bedroom")

    # Create commands for living room
    living_room_on = LightOnCommand(living_room_light)
    living_room_off = LightOffCommand(living_room_light)

    # Create commands for bedroom
    bedroom_on = LightOnCommand(bedroom_light)
    bedroom_off = LightOffCommand(bedroom_light)

    # Create invoker (switch)
    switch = Switch()

    print("\n--- Living Room Light Control ---")
    switch.set_commands(living_room_on, living_room_off)

    switch.press_on()      # Turn on
    switch.press_off()     # Turn off
    switch.press_undo()    # Undo (turn back on)
    switch.press_undo()    # Undo again (turn off)

    print("\n--- Bedroom Light Control ---")
    switch.set_commands(bedroom_on, bedroom_off)

    switch.press_on()      # Turn on
    switch.press_undo()    # Undo (turn off)
    switch.press_on()      # Turn on again

    print("\n" + "=" * 60)
    print("KEY BENEFITS DEMONSTRATED:")
    print("=" * 60)
    print("1. Decoupling: Switch doesn't know about Light class")
    print("2. Encapsulation: Each command encapsulates a request")
    print("3. Undo Support: Easy to implement undo functionality")
    print("4. Flexibility: Easy to add new commands without changing Switch")
    print("5. Null Object: NoCommand prevents null checks")


if __name__ == "__main__":
    main()


# ============================================================================
# EXPECTED OUTPUT:
# ============================================================================
"""
============================================================
COMMAND PATTERN - Basic Light Switch Example
============================================================

--- Living Room Light Control ---
[Living Room] Light is ON
[Living Room] Light is OFF
Undoing last command...
[Living Room] Light is ON
Undoing last command...
[Living Room] Light is OFF

--- Bedroom Light Control ---
[Bedroom] Light is ON
Undoing last command...
[Bedroom] Light is OFF
[Bedroom] Light is ON

============================================================
KEY BENEFITS DEMONSTRATED:
============================================================
1. Decoupling: Switch doesn't know about Light class
2. Encapsulation: Each command encapsulates a request
3. Undo Support: Easy to implement undo functionality
4. Flexibility: Easy to add new commands without changing Switch
5. Null Object: NoCommand prevents null checks
"""
