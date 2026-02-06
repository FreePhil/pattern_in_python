"""
OBSERVER PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a smart home system. A TemperatureSensor (Subject)
monitors room temperature. Multiple smart devices (Observers) react
to temperature changes:

- AirConditioner: Turns ON when temp > 28°C, OFF when temp <= 24°C
- Heater: Turns ON when temp < 18°C, OFF when temp >= 22°C
- DisplayPanel: Always shows the current temperature
- SmartLogger: Records all temperature readings to a log

REQUIREMENTS:
1. Implement the observer classes with the described behavior
2. Each device should print its action when the temperature changes
3. The system should work without devices knowing about each other

Run this file to see the expected output!
"""

from abc import ABC, abstractmethod


# ============================================================
# EXISTING CODE (Don't modify these classes)
# ============================================================

class SmartDevice(ABC):
    """Base observer interface for smart home devices"""
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def update(self, temperature):
        """Called when the temperature changes"""
        pass


class TemperatureSensor:
    """Subject - monitors room temperature and notifies devices"""
    def __init__(self, room_name):
        self.room_name = room_name
        self._temperature = 20.0  # Starting temperature
        self._devices = []

    def add_device(self, device):
        """Register a smart device"""
        self._devices.append(device)
        print(f"  ✓ {device.name} connected to {self.room_name} sensor")

    def remove_device(self, device):
        """Unregister a smart device"""
        self._devices.remove(device)
        print(f"  ✗ {device.name} disconnected from {self.room_name} sensor")

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        """Set new temperature and notify all devices"""
        self._temperature = value
        self._notify_all()

    def _notify_all(self):
        """Notify all registered devices"""
        for device in self._devices:
            device.update(self._temperature)


# ============================================================
# YOUR TASK: Create smart device observers below!
# ============================================================

class AirConditioner(SmartDevice):
    """
    TODO: Air conditioner that reacts to temperature

    Hints:
    - Track whether the AC is currently on/off (self.is_on)
    - Turn ON when temperature > 28°C (if not already on)
    - Turn OFF when temperature <= 24°C (if currently on)
    - Print status: "  [AC] ..."
    """
    def __init__(self):
        super().__init__("Air Conditioner")
        self.is_on = False

    def update(self, temperature):
        if temperature > 28 and not self.is_on:
            self.is_on = True
            print(f"  [AC] Turning ON - Temperature is {temperature}°C (too hot!)")
        elif temperature <= 24 and self.is_on:
            self.is_on = False
            print(f"  [AC] Turning OFF - Temperature is {temperature}°C (cool enough)")


class Heater(SmartDevice):
    """
    TODO: Heater that reacts to temperature

    Hints:
    - Track whether the heater is currently on/off (self.is_on)
    - Turn ON when temperature < 18°C (if not already on)
    - Turn OFF when temperature >= 22°C (if currently on)
    - Print status: "  [HEATER] ..."
    """
    def __init__(self):
        super().__init__("Heater")
        self.is_on = False

    def update(self, temperature):
        if temperature < 18 and not self.is_on:
            self.is_on = True
            print(f"  [HEATER] Turning ON - Temperature is {temperature}°C (too cold!)")
        elif temperature >= 22 and self.is_on:
            self.is_on = False
            print(f"  [HEATER] Turning OFF - Temperature is {temperature}°C (warm enough)")


class DisplayPanel(SmartDevice):
    """
    TODO: Display that always shows current temperature

    Hints:
    - Simply display the temperature on every update
    - Format: "  [DISPLAY] Current temperature: XX.X°C"
    """
    def __init__(self):
        super().__init__("Display Panel")

    def update(self, temperature):
        print(f"  [DISPLAY] Current temperature: {temperature:.1f}°C")


class SmartLogger(SmartDevice):
    """
    TODO: Logger that records all temperature readings

    Hints:
    - Store each reading in a list (self.readings)
    - Print: "  [LOG] Recorded: XX.X°C (entry #N)"
    """
    def __init__(self):
        super().__init__("Smart Logger")
        self.readings = []

    def update(self, temperature):
        self.readings.append(temperature)
        print(f"  [LOG] Recorded: {temperature:.1f}°C (entry #{len(self.readings)})")


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class SmartHome:
    """Smart home controller"""
    def __init__(self, room_name):
        self.sensor = TemperatureSensor(room_name)

    def simulate_temperature_change(self, new_temp):
        """Simulate a temperature change in the room"""
        print(f"\n🌡️  Temperature changed to {new_temp}°C")
        print("-" * 50)
        self.sensor.temperature = new_temp


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("=== Observer Pattern - Smart Home Exercise ===\n")

    # Setup smart home
    home = SmartHome("Living Room")

    # Connect devices (observers)
    print("Connecting devices:")
    ac = AirConditioner()
    heater = Heater()
    display = DisplayPanel()
    logger = SmartLogger()

    home.sensor.add_device(display)
    home.sensor.add_device(ac)
    home.sensor.add_device(heater)
    home.sensor.add_device(logger)

    # Simulate temperature changes throughout the day
    print("\n" + "=" * 50)
    print("SIMULATING DAILY TEMPERATURE CHANGES")
    print("=" * 50)

    home.simulate_temperature_change(22.0)   # Normal - no action
    home.simulate_temperature_change(25.0)   # Still normal
    home.simulate_temperature_change(30.0)   # AC turns on
    home.simulate_temperature_change(27.0)   # AC still on
    home.simulate_temperature_change(23.0)   # AC turns off
    home.simulate_temperature_change(15.0)   # Heater turns on
    home.simulate_temperature_change(20.0)   # Heater still on
    home.simulate_temperature_change(22.0)   # Heater turns off

    # Remove a device and continue
    print(f"\n{'='*50}")
    print("Disconnecting Air Conditioner...")
    home.sensor.remove_device(ac)

    home.simulate_temperature_change(35.0)   # AC won't react (removed)

    # Show log
    print(f"\n{'='*60}")
    print("TEMPERATURE LOG")
    print("=" * 60)
    print(f"\nLogger recorded {len(logger.readings)} readings:")
    for i, temp in enumerate(logger.readings, 1):
        print(f"  {i}. {temp:.1f}°C")

    avg = sum(logger.readings) / len(logger.readings)
    print(f"\nAverage temperature: {avg:.1f}°C")
    print(f"Min: {min(logger.readings):.1f}°C | Max: {max(logger.readings):.1f}°C")

    print("\n✅ If you see temperature changes and device reactions above,")
    print("   your observers work correctly!")

    print("\n" + "=" * 60)
    print("KEY LEARNING POINTS:")
    print("=" * 60)
    print("\n1. The TemperatureSensor (Subject) doesn't know about device types:")
    print("   - It just calls update() on all registered devices")
    print("   - Each device decides how to react independently")

    print("\n2. Devices are loosely coupled:")
    print("   - AC doesn't know about the Heater")
    print("   - Display doesn't know about the Logger")
    print("   - They all react to the same event independently")

    print("\n3. Dynamic registration:")
    print("   - Devices can be added/removed at runtime")
    print("   - Removing the AC didn't affect other devices")

    print("\n4. Benefits:")
    print("   ✓ Open/Closed Principle - add new devices without changing sensor")
    print("   ✓ Single Responsibility - each device handles its own logic")
    print("   ✓ Loose coupling - subject and observers are independent")
    print("   ✓ Runtime flexibility - add/remove observers dynamically")

    print("\n" + "=" * 60)
    print("\n🎯 Challenge: Add a SmartBlinds observer that:")
    print("   - Closes blinds when temperature > 30°C (block sunlight)")
    print("   - Opens blinds when temperature drops below 25°C")
