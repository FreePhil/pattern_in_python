"""
BRIDGE PATTERN - Basic Tutorial Example

The Bridge Pattern separates ABSTRACTION from IMPLEMENTATION,
allowing both to vary independently.

Real-world analogy: A universal remote control (abstraction) works with
different devices (implementation). You can change the remote or the device
independently without affecting the other.

Key Difference from Adapter:
- Adapter: Makes incompatible interfaces work together (after the fact)
- Bridge: Designed upfront to keep abstraction and implementation separate
"""

# ============================================================
# IMPLEMENTATION HIERARCHY (The "what we're controlling")
# ============================================================

class Device:
    """Implementation interface - defines HOW things are done"""
    def turn_on(self):
        raise NotImplementedError()

    def turn_off(self):
        raise NotImplementedError()

    def set_volume(self, volume):
        raise NotImplementedError()

    def get_info(self):
        raise NotImplementedError()


class TV(Device):
    """Concrete Implementation - TV"""
    def __init__(self):
        self.is_on = False
        self.volume = 30

    def turn_on(self):
        self.is_on = True
        return "TV is now ON"

    def turn_off(self):
        self.is_on = False
        return "TV is now OFF"

    def set_volume(self, volume):
        self.volume = max(0, min(100, volume))
        return f"TV volume set to {self.volume}"

    def get_info(self):
        status = "ON" if self.is_on else "OFF"
        return f"TV: {status}, Volume: {self.volume}"


class Radio(Device):
    """Concrete Implementation - Radio"""
    def __init__(self):
        self.is_on = False
        self.volume = 50

    def turn_on(self):
        self.is_on = True
        return "Radio is now ON"

    def turn_off(self):
        self.is_on = False
        return "Radio is now OFF"

    def set_volume(self, volume):
        self.volume = max(0, min(100, volume))
        return f"Radio volume set to {self.volume}"

    def get_info(self):
        status = "ON" if self.is_on else "OFF"
        return f"Radio: {status}, Volume: {self.volume}"


# ============================================================
# ABSTRACTION HIERARCHY (The "control interface")
# ============================================================

class RemoteControl:
    """Abstraction - defines WHAT operations are available"""
    def __init__(self, device):
        self.device = device  # Bridge to implementation

    def power_on(self):
        print(f"Remote: Powering on...")
        result = self.device.turn_on()
        print(f"  → {result}")

    def power_off(self):
        print(f"Remote: Powering off...")
        result = self.device.turn_off()
        print(f"  → {result}")

    def volume_up(self):
        print(f"Remote: Volume up")
        # Implementation details handled by device
        current_info = self.device.get_info()
        # Extract current volume and increase
        result = self.device.set_volume(self.device.volume + 10)
        print(f"  → {result}")

    def volume_down(self):
        print(f"Remote: Volume down")
        result = self.device.set_volume(self.device.volume - 10)
        print(f"  → {result}")


class AdvancedRemoteControl(RemoteControl):
    """Extended Abstraction - adds more features"""
    def mute(self):
        print(f"Remote: Muting device")
        self._previous_volume = self.device.volume
        result = self.device.set_volume(0)
        print(f"  → {result}")

    def unmute(self):
        print(f"Remote: Unmuting device")
        result = self.device.set_volume(self._previous_volume)
        print(f"  → {result}")


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("=== Bridge Pattern - Basic Example ===\n")

    # Create devices (implementations)
    tv = TV()
    radio = Radio()

    print("1. Basic Remote with TV:")
    print("-" * 50)
    remote1 = RemoteControl(tv)
    remote1.power_on()
    remote1.volume_up()
    remote1.volume_up()
    print(f"Status: {tv.get_info()}\n")

    print("2. Basic Remote with Radio:")
    print("-" * 50)
    remote2 = RemoteControl(radio)
    remote2.power_on()
    remote2.volume_down()
    print(f"Status: {radio.get_info()}\n")

    print("3. Advanced Remote with TV:")
    print("-" * 50)
    advanced_remote = AdvancedRemoteControl(tv)
    advanced_remote.power_on()
    advanced_remote.volume_up()
    advanced_remote.mute()
    print(f"Status: {tv.get_info()}")
    advanced_remote.unmute()
    print(f"Status: {tv.get_info()}\n")

    print("=" * 50)
    print("\n🔑 KEY CONCEPT:")
    print("The remote (abstraction) and device (implementation)")
    print("can vary independently. We can:")
    print("  ✓ Add new devices without changing remotes")
    print("  ✓ Add new remote types without changing devices")
    print("  ✓ Mix and match any remote with any device")
