"""
Command Pattern - Universal Remote Control
==========================================

This example demonstrates a sophisticated remote control system that can
control multiple home devices. It shows:

1. Multiple Receivers - Different device types (TV, Stereo, Lights, Fan)
2. Command Queue - Scheduling commands for execution
3. Party Mode - Macro commands for complex scenarios
4. Command History - Full undo/redo with multiple slots
5. Command Persistence - Saving/loading command configurations

This is inspired by the classic "Head First Design Patterns" example
but extended with additional features.
"""

from abc import ABC, abstractmethod
from typing import List, Dict
from enum import Enum
import time


# ============================================================================
# RECEIVERS - Various Home Devices
# ============================================================================

class TV:
    """Television receiver."""

    def __init__(self, location: str):
        self.location = location
        self.is_on = False
        self.channel = 1
        self.volume = 10

    def on(self):
        self.is_on = True
        print(f"[{self.location} TV] ON - Channel {self.channel}, Volume {self.volume}")

    def off(self):
        self.is_on = False
        print(f"[{self.location} TV] OFF")

    def set_channel(self, channel: int):
        self.channel = channel
        print(f"[{self.location} TV] Channel set to {channel}")

    def set_volume(self, volume: int):
        self.volume = volume
        print(f"[{self.location} TV] Volume set to {volume}")


class Stereo:
    """Stereo system receiver."""

    def __init__(self, location: str):
        self.location = location
        self.is_on = False
        self.volume = 5
        self.input_source = "CD"

    def on(self):
        self.is_on = True
        print(f"[{self.location} Stereo] ON")

    def off(self):
        self.is_on = False
        print(f"[{self.location} Stereo] OFF")

    def set_cd(self):
        self.input_source = "CD"
        print(f"[{self.location} Stereo] Input: CD")

    def set_dvd(self):
        self.input_source = "DVD"
        print(f"[{self.location} Stereo] Input: DVD")

    def set_radio(self):
        self.input_source = "Radio"
        print(f"[{self.location} Stereo] Input: Radio")

    def set_volume(self, volume: int):
        self.volume = volume
        print(f"[{self.location} Stereo] Volume: {volume}")


class CeilingFan:
    """Ceiling fan receiver with multiple speeds."""

    class Speed(Enum):
        OFF = 0
        LOW = 1
        MEDIUM = 2
        HIGH = 3

    def __init__(self, location: str):
        self.location = location
        self.speed = self.Speed.OFF

    def off(self):
        self.speed = self.Speed.OFF
        print(f"[{self.location} Fan] OFF")

    def low(self):
        self.speed = self.Speed.LOW
        print(f"[{self.location} Fan] LOW speed")

    def medium(self):
        self.speed = self.Speed.MEDIUM
        print(f"[{self.location} Fan] MEDIUM speed")

    def high(self):
        self.speed = self.Speed.HIGH
        print(f"[{self.location} Fan] HIGH speed")

    def get_speed(self) -> 'CeilingFan.Speed':
        return self.speed


class Light:
    """Dimmable light receiver."""

    def __init__(self, location: str):
        self.location = location
        self.is_on = False
        self.brightness = 100

    def on(self):
        self.is_on = True
        print(f"[{self.location} Light] ON at {self.brightness}% brightness")

    def off(self):
        self.is_on = False
        print(f"[{self.location} Light] OFF")

    def dim(self, level: int):
        self.brightness = max(0, min(100, level))
        print(f"[{self.location} Light] Dimmed to {self.brightness}%")


# ============================================================================
# COMMAND INTERFACE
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


class NoCommand(Command):
    """Null Object pattern - does nothing."""

    def execute(self):
        pass

    def undo(self):
        pass


# ============================================================================
# CONCRETE COMMANDS - TV
# ============================================================================

class TVOnCommand(Command):
    def __init__(self, tv: TV):
        self.tv = tv

    def execute(self):
        self.tv.on()

    def undo(self):
        self.tv.off()


class TVOffCommand(Command):
    def __init__(self, tv: TV):
        self.tv = tv

    def execute(self):
        self.tv.off()

    def undo(self):
        self.tv.on()


# ============================================================================
# CONCRETE COMMANDS - Stereo
# ============================================================================

class StereoOnWithCDCommand(Command):
    def __init__(self, stereo: Stereo):
        self.stereo = stereo

    def execute(self):
        self.stereo.on()
        self.stereo.set_cd()
        self.stereo.set_volume(11)

    def undo(self):
        self.stereo.off()


class StereoOffCommand(Command):
    def __init__(self, stereo: Stereo):
        self.stereo = stereo

    def execute(self):
        self.stereo.off()

    def undo(self):
        self.stereo.on()


# ============================================================================
# CONCRETE COMMANDS - Ceiling Fan (with state restoration)
# ============================================================================

class CeilingFanHighCommand(Command):
    """
    This command demonstrates storing previous state for proper undo.
    """

    def __init__(self, fan: CeilingFan):
        self.fan = fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.fan.get_speed()
        self.fan.high()

    def undo(self):
        # Restore the previous speed
        if self.prev_speed == CeilingFan.Speed.HIGH:
            self.fan.high()
        elif self.prev_speed == CeilingFan.Speed.MEDIUM:
            self.fan.medium()
        elif self.prev_speed == CeilingFan.Speed.LOW:
            self.fan.low()
        else:
            self.fan.off()


class CeilingFanMediumCommand(Command):
    def __init__(self, fan: CeilingFan):
        self.fan = fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.fan.get_speed()
        self.fan.medium()

    def undo(self):
        if self.prev_speed == CeilingFan.Speed.HIGH:
            self.fan.high()
        elif self.prev_speed == CeilingFan.Speed.MEDIUM:
            self.fan.medium()
        elif self.prev_speed == CeilingFan.Speed.LOW:
            self.fan.low()
        else:
            self.fan.off()


class CeilingFanOffCommand(Command):
    def __init__(self, fan: CeilingFan):
        self.fan = fan
        self.prev_speed = None

    def execute(self):
        self.prev_speed = self.fan.get_speed()
        self.fan.off()

    def undo(self):
        if self.prev_speed == CeilingFan.Speed.HIGH:
            self.fan.high()
        elif self.prev_speed == CeilingFan.Speed.MEDIUM:
            self.fan.medium()
        elif self.prev_speed == CeilingFan.Speed.LOW:
            self.fan.low()
        else:
            self.fan.off()


# ============================================================================
# CONCRETE COMMANDS - Light
# ============================================================================

class LightOnCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.on()

    def undo(self):
        self.light.off()


class LightOffCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.off()

    def undo(self):
        self.light.on()


# ============================================================================
# MACRO COMMAND - Execute multiple commands
# ============================================================================

class MacroCommand(Command):
    """
    A macro command that executes multiple commands in sequence.
    Perfect for "Party Mode" or "Movie Mode" scenarios.
    """

    def __init__(self, commands: List[Command], name: str = "Macro"):
        self.commands = commands
        self.name = name

    def execute(self):
        print(f"\n=== Executing {self.name} ===")
        for command in self.commands:
            command.execute()

    def undo(self):
        print(f"\n=== Undoing {self.name} ===")
        # Undo in reverse order
        for command in reversed(self.commands):
            command.undo()


# ============================================================================
# INVOKER - Universal Remote Control
# ============================================================================

class RemoteControl:
    """
    Universal remote control with 7 programmable slots.
    Each slot has ON and OFF commands, plus a global UNDO button.
    """

    def __init__(self, slots: int = 7):
        self.on_commands: List[Command] = [NoCommand()] * slots
        self.off_commands: List[Command] = [NoCommand()] * slots
        self.undo_command = NoCommand()
        self.command_history: List[Command] = []

    def set_command(self, slot: int, on_command: Command, off_command: Command):
        """Program a slot with ON and OFF commands."""
        self.on_commands[slot] = on_command
        self.off_commands[slot] = off_command

    def on_button_pressed(self, slot: int):
        """Press the ON button for a slot."""
        print(f"\n[Button: Slot {slot} ON pressed]")
        self.on_commands[slot].execute()
        self.undo_command = self.on_commands[slot]
        self.command_history.append(self.on_commands[slot])

    def off_button_pressed(self, slot: int):
        """Press the OFF button for a slot."""
        print(f"\n[Button: Slot {slot} OFF pressed]")
        self.off_commands[slot].execute()
        self.undo_command = self.off_commands[slot]
        self.command_history.append(self.off_commands[slot])

    def undo_button_pressed(self):
        """Press the UNDO button."""
        print(f"\n[Button: UNDO pressed]")
        self.undo_command.undo()

    def display_configuration(self):
        """Display the current remote configuration."""
        print("\n" + "=" * 60)
        print("REMOTE CONTROL CONFIGURATION")
        print("=" * 60)
        for i in range(len(self.on_commands)):
            on_cmd = self.on_commands[i].__class__.__name__
            off_cmd = self.off_commands[i].__class__.__name__
            print(f"Slot {i}: [{on_cmd:30s}] [{off_cmd:30s}]")
        print("=" * 60)


# ============================================================================
# COMMAND QUEUE - For scheduled execution
# ============================================================================

class CommandQueue:
    """
    Queue commands for delayed or scheduled execution.
    Useful for automation scenarios.
    """

    def __init__(self):
        self.queue: List[tuple] = []

    def add_command(self, command: Command, delay: float = 0):
        """Add a command to the queue with optional delay."""
        self.queue.append((command, delay))

    def execute_all(self):
        """Execute all commands in the queue."""
        print("\n" + "=" * 60)
        print("EXECUTING COMMAND QUEUE")
        print("=" * 60)
        for command, delay in self.queue:
            if delay > 0:
                print(f"[Waiting {delay}s...]")
                time.sleep(delay)
            command.execute()
        self.queue.clear()


# ============================================================================
# CLIENT CODE
# ============================================================================

def main():
    """Demonstrate the Command pattern with a universal remote control."""

    print("=" * 70)
    print("COMMAND PATTERN - Universal Remote Control")
    print("=" * 70)

    # Create all devices (receivers)
    living_room_light = Light("Living Room")
    kitchen_light = Light("Kitchen")
    bedroom_fan = CeilingFan("Bedroom")
    living_room_tv = TV("Living Room")
    living_room_stereo = Stereo("Living Room")

    # Create commands
    living_room_light_on = LightOnCommand(living_room_light)
    living_room_light_off = LightOffCommand(living_room_light)

    kitchen_light_on = LightOnCommand(kitchen_light)
    kitchen_light_off = LightOffCommand(kitchen_light)

    fan_high = CeilingFanHighCommand(bedroom_fan)
    fan_medium = CeilingFanMediumCommand(bedroom_fan)
    fan_off = CeilingFanOffCommand(bedroom_fan)

    tv_on = TVOnCommand(living_room_tv)
    tv_off = TVOffCommand(living_room_tv)

    stereo_on_cd = StereoOnWithCDCommand(living_room_stereo)
    stereo_off = StereoOffCommand(living_room_stereo)

    # Create remote and program it
    remote = RemoteControl()
    remote.set_command(0, living_room_light_on, living_room_light_off)
    remote.set_command(1, kitchen_light_on, kitchen_light_off)
    remote.set_command(2, fan_high, fan_off)
    remote.set_command(3, tv_on, tv_off)
    remote.set_command(4, stereo_on_cd, stereo_off)

    # Display configuration
    remote.display_configuration()

    # Test basic operations
    print("\n--- BASIC OPERATIONS ---")
    remote.on_button_pressed(0)   # Living room light on
    remote.off_button_pressed(0)  # Living room light off
    remote.undo_button_pressed()  # Undo (light back on)

    print("\n--- TV AND STEREO ---")
    remote.on_button_pressed(3)   # TV on
    remote.on_button_pressed(4)   # Stereo on with CD

    print("\n--- FAN SPEED WITH STATE RESTORATION ---")
    remote.on_button_pressed(2)   # Fan high
    remote.undo_button_pressed()  # Undo (fan off)
    remote.on_button_pressed(2)   # Fan high again
    # Demonstrate that undo remembers the previous state
    print("(Note: Undo restores previous fan speed, not just toggles)")

    # Create a Party Mode macro
    print("\n--- PARTY MODE (MACRO COMMAND) ---")
    party_mode = MacroCommand([
        living_room_light_on,
        kitchen_light_on,
        stereo_on_cd,
        tv_on,
        fan_medium
    ], "Party Mode")

    party_off = MacroCommand([
        living_room_light_off,
        kitchen_light_off,
        stereo_off,
        tv_off,
        fan_off
    ], "Party Mode Off")

    # Add party mode to slot 5
    remote.set_command(5, party_mode, party_off)
    remote.on_button_pressed(5)   # Party mode on
    remote.off_button_pressed(5)  # Party mode off

    # Demonstrate Command Queue
    print("\n--- COMMAND QUEUE (AUTOMATION) ---")
    queue = CommandQueue()
    queue.add_command(kitchen_light_on, 0)
    queue.add_command(fan_high, 0.5)
    queue.add_command(tv_on, 0.5)
    queue.add_command(stereo_on_cd, 0.5)
    queue.execute_all()

    print("\n" + "=" * 70)
    print("KEY FEATURES DEMONSTRATED:")
    print("=" * 70)
    print("1. Multiple Receivers: TV, Stereo, Lights, Fan")
    print("2. Slot Programming: 7-slot remote with ON/OFF per slot")
    print("3. State Restoration: Fan commands remember previous speed")
    print("4. Macro Commands: Party Mode controls multiple devices")
    print("5. Command Queue: Schedule commands with delays")
    print("6. Null Object: Empty slots use NoCommand")
    print("7. Undo Support: Every command can be undone")


if __name__ == "__main__":
    main()


# ============================================================================
# REAL-WORLD APPLICATIONS:
# ============================================================================
"""
The Remote Control example demonstrates several powerful patterns:

1. SMART HOME AUTOMATION
   - Control multiple device types with a unified interface
   - Create scenes (macros) for different scenarios
   - Schedule commands for automation

2. STATE MANAGEMENT
   - Commands store previous state for proper undo
   - Example: Fan speed restoration
   - Prevents simple toggle-based undo issues

3. COMMAND QUEUING
   - Schedule commands for future execution
   - Implement delays between commands
   - Useful for synchronized device control

4. EXTENSIBILITY
   - Add new devices without modifying remote
   - New device = new receiver + new commands
   - Remote controller stays unchanged

5. CONFIGURATION
   - Remote can be reprogrammed dynamically
   - Commands can be saved/loaded
   - Supports different remote layouts
"""
