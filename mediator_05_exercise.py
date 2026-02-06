"""
Mediator Pattern - Exercise: Smart Home Automation Hub
=======================================================

EXERCISE: Implement a smart home automation hub that coordinates various
smart devices. Devices should not communicate directly with each other,
but through the central hub.

Requirements:
1. Create a SmartHomeHub mediator
2. Implement various smart devices (lights, thermostat, security, etc.)
3. Devices report events to the hub
4. Hub coordinates automated responses
5. Implement automation rules (e.g., "when motion detected, turn on lights")

Example scenarios:
- Motion sensor triggers lights
- Door sensor triggers security system
- Temperature changes trigger thermostat
- Time-based automation (morning/evening routines)
- Energy-saving mode (coordinate all devices)
"""

from abc import ABC, abstractmethod
from enum import Enum
from typing import List, Dict, Optional, Callable
from datetime import datetime, time


# ============================================================================
# YOUR TASK: Implement the Smart Home System
# ============================================================================

class DeviceType(Enum):
    """Types of smart devices"""
    LIGHT = "light"
    THERMOSTAT = "thermostat"
    DOOR_SENSOR = "door_sensor"
    MOTION_SENSOR = "motion_sensor"
    SECURITY_SYSTEM = "security_system"
    SMART_LOCK = "smart_lock"


# TODO: Implement SmartHomeHub mediator
class SmartHomeHub(ABC):
    """
    Abstract mediator for smart home devices.

    The hub should:
    - Register devices
    - Receive events from devices
    - Coordinate automated responses
    - Implement automation rules
    - Provide status reporting
    """

    @abstractmethod
    def register_device(self, device: 'SmartDevice'):
        """Register a device with the hub"""
        pass

    @abstractmethod
    def notify(self, sender: 'SmartDevice', event: str, data: any = None):
        """Handle events from devices"""
        pass


# TODO: Implement base SmartDevice class
class SmartDevice(ABC):
    """
    Base class for all smart devices.

    Devices should:
    - Communicate only through the hub
    - Report state changes
    - Respond to hub commands
    - Not know about other devices
    """

    def __init__(self, device_id: str, device_type: DeviceType, hub: Optional[SmartHomeHub] = None):
        self.device_id = device_id
        self.device_type = device_type
        self.hub = hub
        self.enabled = True

    def set_hub(self, hub: SmartHomeHub):
        """Connect device to hub"""
        self.hub = hub

    def _notify_hub(self, event: str, data: any = None):
        """Send event to hub"""
        if self.hub and self.enabled:
            self.hub.notify(self, event, data)


# TODO: Implement specific device types

class SmartLight(SmartDevice):
    """
    Smart light that can be turned on/off and dimmed.

    Events to send:
    - "turned_on"
    - "turned_off"
    - "dimmed" (with brightness level)

    Commands to implement:
    - turn_on()
    - turn_off()
    - set_brightness(level)
    """

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.LIGHT, hub)
        # TODO: Add state variables (is_on, brightness, etc.)
        pass

    # TODO: Implement turn_on(), turn_off(), set_brightness()


class Thermostat(SmartDevice):
    """
    Smart thermostat that monitors and controls temperature.

    Events to send:
    - "temperature_changed" (with current temp)
    - "target_temperature_set" (with target temp)
    - "mode_changed" (heating/cooling/off)

    Commands to implement:
    - set_target_temperature(temp)
    - set_mode(mode)
    - get_current_temperature()
    """

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.THERMOSTAT, hub)
        # TODO: Add state variables (current_temp, target_temp, mode)
        pass

    # TODO: Implement methods


class MotionSensor(SmartDevice):
    """
    Motion sensor that detects movement.

    Events to send:
    - "motion_detected"
    - "motion_cleared"

    Commands to implement:
    - trigger_motion()
    - clear_motion()
    """

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.MOTION_SENSOR, hub)
        # TODO: Add state variables
        pass

    # TODO: Implement methods


class DoorSensor(SmartDevice):
    """
    Door sensor that detects open/closed state.

    Events to send:
    - "door_opened"
    - "door_closed"

    Commands to implement:
    - open_door()
    - close_door()
    """

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.DOOR_SENSOR, hub)
        # TODO: Add state variables
        pass

    # TODO: Implement methods


class SecuritySystem(SmartDevice):
    """
    Security system that can be armed/disarmed.

    Events to send:
    - "armed"
    - "disarmed"
    - "alarm_triggered"

    Commands to implement:
    - arm()
    - disarm()
    - trigger_alarm()
    """

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.SECURITY_SYSTEM, hub)
        # TODO: Add state variables
        pass

    # TODO: Implement methods


# TODO: Implement concrete hub with automation rules
class MySmartHomeHub(SmartHomeHub):
    """
    Concrete implementation of smart home hub.

    Should implement automation rules like:
    1. When motion detected at night, turn on lights
    2. When door opens while armed, trigger alarm
    3. When temperature drops, adjust thermostat
    4. Morning routine: disarm security, adjust thermostat
    5. Evening routine: arm security, dim lights
    6. Away mode: turn off lights, arm security, lower thermostat
    """

    def __init__(self):
        self.devices: Dict[str, SmartDevice] = {}
        # TODO: Add any other state needed
        pass

    def register_device(self, device: SmartDevice):
        """Register a device"""
        # TODO: Implement
        pass

    def notify(self, sender: SmartDevice, event: str, data: any = None):
        """Handle events and trigger automation rules"""
        # TODO: Implement automation logic
        # Example:
        # if event == "motion_detected":
        #     # Turn on nearby lights
        #     pass
        pass

    # TODO: Add methods for automation rules
    # def activate_away_mode(self):
    # def activate_home_mode(self):
    # def morning_routine(self):
    # def evening_routine(self):


# ============================================================================
# SOLUTION (Hidden - Try implementing yourself first!)
# ============================================================================

class SmartLightSolution(SmartDevice):
    """Solution implementation"""

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.LIGHT, hub)
        self.is_on = False
        self.brightness = 100

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"[{self.device_id}] Light turned ON")
            self._notify_hub("turned_on")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print(f"[{self.device_id}] Light turned OFF")
            self._notify_hub("turned_off")

    def set_brightness(self, level: int):
        self.brightness = max(0, min(100, level))
        print(f"[{self.device_id}] Brightness set to {self.brightness}%")
        self._notify_hub("dimmed", self.brightness)


class ThermostatSolution(SmartDevice):
    """Solution implementation"""

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.THERMOSTAT, hub)
        self.current_temp = 70.0
        self.target_temp = 70.0
        self.mode = "off"  # heating, cooling, off

    def set_target_temperature(self, temp: float):
        self.target_temp = temp
        print(f"[{self.device_id}] Target temperature set to {temp}°F")
        self._notify_hub("target_temperature_set", temp)

    def set_mode(self, mode: str):
        self.mode = mode
        print(f"[{self.device_id}] Mode set to {mode}")
        self._notify_hub("mode_changed", mode)

    def simulate_temperature_change(self, temp: float):
        """Simulate external temperature change"""
        self.current_temp = temp
        print(f"[{self.device_id}] Current temperature: {temp}°F")
        self._notify_hub("temperature_changed", temp)


class MotionSensorSolution(SmartDevice):
    """Solution implementation"""

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.MOTION_SENSOR, hub)
        self.motion_active = False

    def trigger_motion(self):
        if not self.motion_active:
            self.motion_active = True
            print(f"[{self.device_id}] Motion DETECTED")
            self._notify_hub("motion_detected")

    def clear_motion(self):
        if self.motion_active:
            self.motion_active = False
            print(f"[{self.device_id}] Motion cleared")
            self._notify_hub("motion_cleared")


class DoorSensorSolution(SmartDevice):
    """Solution implementation"""

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.DOOR_SENSOR, hub)
        self.is_open = False

    def open_door(self):
        if not self.is_open:
            self.is_open = True
            print(f"[{self.device_id}] Door OPENED")
            self._notify_hub("door_opened")

    def close_door(self):
        if self.is_open:
            self.is_open = False
            print(f"[{self.device_id}] Door closed")
            self._notify_hub("door_closed")


class SecuritySystemSolution(SmartDevice):
    """Solution implementation"""

    def __init__(self, device_id: str, hub: Optional[SmartHomeHub] = None):
        super().__init__(device_id, DeviceType.SECURITY_SYSTEM, hub)
        self.is_armed = False
        self.alarm_active = False

    def arm(self):
        if not self.is_armed:
            self.is_armed = True
            print(f"[{self.device_id}] Security system ARMED")
            self._notify_hub("armed")

    def disarm(self):
        if self.is_armed:
            self.is_armed = False
            self.alarm_active = False
            print(f"[{self.device_id}] Security system disarmed")
            self._notify_hub("disarmed")

    def trigger_alarm(self):
        if self.is_armed and not self.alarm_active:
            self.alarm_active = True
            print(f"[{self.device_id}] ALARM TRIGGERED!")
            self._notify_hub("alarm_triggered")


class MySmartHomeHubSolution(SmartHomeHub):
    """Solution implementation with automation rules"""

    def __init__(self):
        self.devices: Dict[str, SmartDevice] = {}
        self.automation_enabled = True
        self.away_mode = False

    def register_device(self, device: SmartDevice):
        self.devices[device.device_id] = device
        print(f"[SmartHub] Registered {device.device_type.value}: {device.device_id}")

    def notify(self, sender: SmartDevice, event: str, data: any = None):
        """Central coordination logic"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"  [{timestamp}] [Hub] Event from {sender.device_id}: {event}")

        if not self.automation_enabled:
            return

        # Automation Rule 1: Motion detected -> Turn on lights
        if event == "motion_detected":
            self._handle_motion_detected()

        # Automation Rule 2: Door opened while armed -> Trigger alarm
        elif event == "door_opened":
            self._handle_door_opened()

        # Automation Rule 3: Temperature drops -> Adjust heating
        elif event == "temperature_changed":
            self._handle_temperature_change(data)

        # Automation Rule 4: Motion cleared for 5 min -> Turn off lights (simulated)
        elif event == "motion_cleared":
            print("  [Hub] Starting 5-minute timer to turn off lights...")

    def _handle_motion_detected(self):
        """Turn on lights when motion detected"""
        print("  [Hub] Automation: Turning on lights due to motion")
        for device in self.devices.values():
            if device.device_type == DeviceType.LIGHT:
                if hasattr(device, 'turn_on'):
                    device.turn_on()

    def _handle_door_opened(self):
        """Check security status when door opens"""
        for device in self.devices.values():
            if device.device_type == DeviceType.SECURITY_SYSTEM:
                if hasattr(device, 'is_armed') and device.is_armed:
                    print("  [Hub] Automation: Door opened while armed - TRIGGERING ALARM!")
                    if hasattr(device, 'trigger_alarm'):
                        device.trigger_alarm()

    def _handle_temperature_change(self, temp: float):
        """Adjust thermostat based on temperature"""
        if temp < 65:
            print(f"  [Hub] Automation: Temperature low ({temp}°F), adjusting heating")
            for device in self.devices.values():
                if device.device_type == DeviceType.THERMOSTAT:
                    if hasattr(device, 'set_mode'):
                        device.set_mode("heating")

    def activate_away_mode(self):
        """Away mode: secure the house"""
        print("\n[Hub] Activating AWAY MODE")
        self.away_mode = True

        # Turn off all lights
        for device in self.devices.values():
            if device.device_type == DeviceType.LIGHT:
                if hasattr(device, 'turn_off'):
                    device.turn_off()

        # Lower thermostat
        for device in self.devices.values():
            if device.device_type == DeviceType.THERMOSTAT:
                if hasattr(device, 'set_target_temperature'):
                    device.set_target_temperature(65)

        # Arm security
        for device in self.devices.values():
            if device.device_type == DeviceType.SECURITY_SYSTEM:
                if hasattr(device, 'arm'):
                    device.arm()

    def activate_home_mode(self):
        """Home mode: comfortable and secure"""
        print("\n[Hub] Activating HOME MODE")
        self.away_mode = False

        # Disarm security
        for device in self.devices.values():
            if device.device_type == DeviceType.SECURITY_SYSTEM:
                if hasattr(device, 'disarm'):
                    device.disarm()

        # Set comfortable temperature
        for device in self.devices.values():
            if device.device_type == DeviceType.THERMOSTAT:
                if hasattr(device, 'set_target_temperature'):
                    device.set_target_temperature(72)

    def get_status_report(self):
        """Generate system status report"""
        print("\n" + "=" * 60)
        print("SMART HOME STATUS REPORT")
        print("=" * 60)
        print(f"Away Mode: {self.away_mode}")
        print(f"Automation: {'Enabled' if self.automation_enabled else 'Disabled'}")
        print(f"\nDevices: {len(self.devices)}")
        for device in self.devices.values():
            print(f"  - {device.device_id} ({device.device_type.value})")


# ============================================================================
# TEST SCENARIOS
# ============================================================================

def test_basic_automation():
    """Test basic automation scenarios"""
    print("=" * 70)
    print("TEST: Basic Automation")
    print("=" * 70)

    # Create hub
    hub = MySmartHomeHubSolution()

    # Create devices
    living_room_light = SmartLightSolution("LivingRoomLight", hub)
    bedroom_light = SmartLightSolution("BedroomLight", hub)
    motion_sensor = MotionSensorSolution("HallwaySensor", hub)
    thermostat = ThermostatSolution("MainThermostat", hub)

    hub.register_device(living_room_light)
    hub.register_device(bedroom_light)
    hub.register_device(motion_sensor)
    hub.register_device(thermostat)

    print("\n--- Triggering Motion ---")
    motion_sensor.trigger_motion()  # Should turn on lights

    print("\n--- Temperature Drop ---")
    thermostat.simulate_temperature_change(62)  # Should trigger heating


def test_security_automation():
    """Test security-related automation"""
    print("\n" + "=" * 70)
    print("TEST: Security Automation")
    print("=" * 70)

    hub = MySmartHomeHubSolution()

    security = SecuritySystemSolution("MainSecurity", hub)
    front_door = DoorSensorSolution("FrontDoor", hub)

    hub.register_device(security)
    hub.register_device(front_door)

    print("\n--- Door opens (not armed) ---")
    front_door.open_door()  # No alarm

    print("\n--- Arming security ---")
    security.arm()

    print("\n--- Door opens (armed) ---")
    front_door.open_door()  # Should trigger alarm!


def test_mode_changes():
    """Test home/away mode automation"""
    print("\n" + "=" * 70)
    print("TEST: Home/Away Modes")
    print("=" * 70)

    hub = MySmartHomeHubSolution()

    light1 = SmartLightSolution("Light1", hub)
    light2 = SmartLightSolution("Light2", hub)
    thermostat = ThermostatSolution("Thermostat", hub)
    security = SecuritySystemSolution("Security", hub)

    hub.register_device(light1)
    hub.register_device(light2)
    hub.register_device(thermostat)
    hub.register_device(security)

    print("\n--- Turning on lights ---")
    light1.turn_on()
    light2.turn_on()

    print("\n--- Activating Away Mode ---")
    hub.activate_away_mode()  # Should turn off lights, arm security, lower temp

    print("\n--- Activating Home Mode ---")
    hub.activate_home_mode()  # Should disarm security, comfortable temp

    hub.get_status_report()


def main():
    """Run all tests"""
    print("\n" + "=" * 70)
    print("SMART HOME AUTOMATION HUB - EXERCISE")
    print("=" * 70)
    print("\nTry implementing the TODO sections first!")
    print("Then run the solution tests below.\n")

    test_basic_automation()
    test_security_automation()
    test_mode_changes()

    print("\n" + "=" * 70)
    print("EXERCISE COMPLETE!")
    print("=" * 70)
    print("""
Key Learning Points:

1. Mediator Pattern Benefits:
   - Devices don't know about each other
   - Easy to add new devices
   - Centralized automation logic
   - Complex interactions made simple

2. Real-World Application:
   - Smart home hubs work exactly like this
   - Easy to add new automation rules
   - Can implement complex scenarios

3. Extension Ideas:
   - Add scheduling/timers
   - Voice control integration
   - Energy monitoring
   - Scene management (movie mode, party mode)
   - Learning algorithms (patterns over time)

4. Mediator vs Observer:
   - Mediator: Bi-directional, centralized control
   - Observer: Uni-directional, decentralized
   - Both reduce coupling, different use cases
    """)


if __name__ == "__main__":
    main()
