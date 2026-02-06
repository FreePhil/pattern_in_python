"""
STATE PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a traffic light system. Traffic lights cycle through
different states, and each state has different timing and transitions.

STATES:
- Red: Cars must stop (30 seconds)
- Yellow: Cars prepare to stop (5 seconds)
- Green: Cars can go (45 seconds)

REQUIREMENTS:
1. Implement state classes for each light color
2. Handle transitions between states
3. Each state should have a duration
4. Implement a timer that changes states automatically
5. Handle emergency override (all lights go to red)

Run this file to see the expected output!
"""

import time


# ============================================================
# STATE INTERFACE
# ============================================================

class TrafficLightState:
    """
    TODO: Define the interface for traffic light states

    Hints:
    - Should have methods for next(), emergency()
    - Should have duration property
    - Should have color/name
    """
    def __init__(self):
        self.duration = 0  # seconds

    def next(self, light):
        """Transition to next state"""
        raise NotImplementedError()

    def emergency(self, light):
        """Handle emergency (go to red)"""
        raise NotImplementedError()

    def get_color(self):
        """Get light color"""
        raise NotImplementedError()

    def can_cross(self):
        """Can pedestrians/cars cross?"""
        raise NotImplementedError()


# ============================================================
# CONCRETE STATES
# ============================================================

class RedLightState(TrafficLightState):
    """
    TODO: Implement red light state

    Hints:
    - Duration: 30 seconds
    - Next state: Green
    - Cars must stop
    """
    def __init__(self):
        super().__init__()
        self.duration = 30

    def next(self, light):
        print("🔴 → 🟢 Red to Green")
        light.set_state(GreenLightState())

    def emergency(self, light):
        print("🚨 Already RED (emergency state)")

    def get_color(self):
        return "🔴 RED"

    def can_cross(self):
        return {"cars": False, "pedestrians": True}


class YellowLightState(TrafficLightState):
    """
    TODO: Implement yellow light state

    Hints:
    - Duration: 5 seconds
    - Next state: Red
    - Cars should prepare to stop
    """
    def __init__(self):
        super().__init__()
        self.duration = 5

    def next(self, light):
        print("🟡 → 🔴 Yellow to Red")
        light.set_state(RedLightState())

    def emergency(self, light):
        print("🚨 EMERGENCY! Yellow to Red")
        light.set_state(RedLightState())

    def get_color(self):
        return "🟡 YELLOW"

    def can_cross(self):
        return {"cars": False, "pedestrians": False}  # Prepare to stop


class GreenLightState(TrafficLightState):
    """
    TODO: Implement green light state

    Hints:
    - Duration: 45 seconds
    - Next state: Yellow
    - Cars can go
    """
    def __init__(self):
        super().__init__()
        self.duration = 45

    def next(self, light):
        print("🟢 → 🟡 Green to Yellow")
        light.set_state(YellowLightState())

    def emergency(self, light):
        print("🚨 EMERGENCY! Green to Red")
        light.set_state(RedLightState())

    def get_color(self):
        return "🟢 GREEN"

    def can_cross(self):
        return {"cars": True, "pedestrians": False}


# ============================================================
# CONTEXT
# ============================================================

class TrafficLight:
    """
    TODO: Implement traffic light (context)

    Hints:
    - Has a current state
    - Can change state
    - Has location/name
    - Delegates actions to state
    """
    def __init__(self, location):
        self.location = location
        self._state = RedLightState()  # Start with red for safety
        self.cycle_count = 0

    def set_state(self, state):
        """Change the current state"""
        self._state = state

    def next(self):
        """Go to next state in cycle"""
        self._state.next(self)
        self.cycle_count += 1

    def emergency(self):
        """Emergency override - go to red"""
        self._state.emergency(self)

    def get_status(self):
        """Get current status"""
        return self._state.get_color()

    def get_duration(self):
        """Get duration of current state"""
        return self._state.duration

    def can_cross(self):
        """Check if crossing is allowed"""
        return self._state.can_cross()

    def show_info(self):
        """Display traffic light info"""
        crossing = self.can_cross()
        print(f"\n{'='*50}")
        print(f"📍 Location: {self.location}")
        print(f"   Status: {self.get_status()}")
        print(f"   Duration: {self.get_duration()} seconds")
        print(f"   Cars: {'✓ GO' if crossing['cars'] else '✗ STOP'}")
        print(f"   Pedestrians: {'✓ CROSS' if crossing['pedestrians'] else '✗ WAIT'}")
        print(f"   Cycles completed: {self.cycle_count}")
        print(f"{'='*50}")


# ============================================================
# TRAFFIC LIGHT CONTROLLER
# ============================================================

class TrafficLightController:
    """Controls multiple traffic lights"""
    def __init__(self):
        self.lights = []

    def add_light(self, light):
        """Add a traffic light to control"""
        self.lights.append(light)

    def emergency_all(self):
        """Set all lights to red (emergency)"""
        print("\n🚨 EMERGENCY! All lights to RED!")
        for light in self.lights:
            light.emergency()

    def cycle_all(self):
        """Cycle all lights to next state"""
        for light in self.lights:
            light.next()

    def show_all(self):
        """Show status of all lights"""
        print(f"\n{'='*60}")
        print("TRAFFIC LIGHT SYSTEM STATUS")
        print(f"{'='*60}")
        for light in self.lights:
            crossing = light.can_cross()
            cars = '✓' if crossing['cars'] else '✗'
            peds = '✓' if crossing['pedestrians'] else '✗'
            print(f"{light.location:20s} {light.get_status():12s} Cars:{cars} Peds:{peds}")
        print(f"{'='*60}")


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("       State Pattern - Traffic Light System")
    print("="*60)

    # Create traffic lights
    controller = TrafficLightController()

    light1 = TrafficLight("Main St & 1st Ave")
    light2 = TrafficLight("Main St & 2nd Ave")
    light3 = TrafficLight("Oak St & 1st Ave")

    controller.add_light(light1)
    controller.add_light(light2)
    controller.add_light(light3)

    # Test 1: Initial state
    print("\n" + "="*60)
    print("TEST 1: Initial State (All RED for safety)")
    print("="*60)
    controller.show_all()

    # Test 2: Normal cycle
    print("\n\n" + "="*60)
    print("TEST 2: Normal Traffic Light Cycle")
    print("="*60)

    states_to_show = ["Red", "Green", "Yellow", "Red", "Green"]

    for i, state_name in enumerate(states_to_show, 1):
        print(f"\n--- Cycle {i}: Expecting {state_name} ---")
        if i > 1:  # Don't cycle on first iteration (already red)
            controller.cycle_all()
        controller.show_all()
        time.sleep(0.5)  # Brief pause for readability

    # Test 3: Emergency override
    print("\n\n" + "="*60)
    print("TEST 3: Emergency Override")
    print("="*60)

    print("\nCurrent state:")
    controller.show_all()

    print("\nActivating emergency...")
    controller.emergency_all()

    controller.show_all()

    # Test 4: Individual light control
    print("\n\n" + "="*60)
    print("TEST 4: Individual Light Control")
    print("="*60)

    single_light = TrafficLight("Test Intersection")

    print("\nCycling through all states:")
    single_light.show_info()

    for i in range(1, 7):
        print(f"\nTransition {i}:")
        single_light.next()
        single_light.show_info()

    # Test 5: Emergency during different states
    print("\n\n" + "="*60)
    print("TEST 5: Emergency During Different States")
    print("="*60)

    test_light = TrafficLight("Emergency Test")

    print("\n1. Emergency during RED:")
    test_light.show_info()
    test_light.emergency()
    test_light.show_info()

    print("\n2. Emergency during GREEN:")
    test_light.set_state(GreenLightState())
    test_light.show_info()
    test_light.emergency()
    test_light.show_info()

    print("\n3. Emergency during YELLOW:")
    test_light.set_state(YellowLightState())
    test_light.show_info()
    test_light.emergency()
    test_light.show_info()

    # Summary
    print("\n\n" + "="*60)
    print("🔑 KEY LEARNING POINTS:")
    print("="*60)
    print("""
1. STATE-DEPENDENT BEHAVIOR:
   - Red: Cars stop, pedestrians cross (30s)
   - Yellow: Prepare to stop (5s)
   - Green: Cars go (45s)

2. STATE TRANSITIONS:
   Red → Green → Yellow → Red (normal cycle)
   Any → Red (emergency override)

3. ENCAPSULATION:
   ✓ Each state knows its duration
   ✓ Each state knows what's allowed (crossing rules)
   ✓ Each state knows next state

4. BENEFITS OF STATE PATTERN:
   ✓ Easy to add new states (e.g., Flashing Red, Pedestrian)
   ✓ State logic is encapsulated
   ✓ No complex if/else chains
   ✓ Each state can have different behavior for same action

5. WITHOUT STATE PATTERN:
   def next(self):
       if self.color == "red":
           self.color = "green"
           self.duration = 45
       elif self.color == "green":
           self.color = "yellow"
           self.duration = 5
       elif self.color == "yellow":
           self.color = "red"
           self.duration = 30
   # Gets messy with more states and logic!

6. WITH STATE PATTERN:
   ✓ state.next(self) - clean delegation
   ✓ Each state class is independent
   ✓ Easy to test, easy to maintain
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD EXTENSIONS:")
    print("="*60)
    print("""
You could extend this system with:

1. PedestrianCrossingState:
   - Triggered by button press
   - All traffic lights go red
   - Pedestrian signal turns green

2. FlashingRedState:
   - For late night or maintenance
   - Treat as stop sign

3. EmergencyVehicleState:
   - Prioritize emergency vehicle direction
   - Coordinated green lights

4. AdaptiveState:
   - Adjusts duration based on traffic sensors
   - Longer green for heavy traffic direction

5. SynchronizedController:
   - Coordinates multiple intersections
   - Creates "green waves" for smooth traffic flow
""")

    print("\n" + "="*60)
    print("🎯 Challenge:")
    print("="*60)
    print("""
Add a PedestrianRequestState:
- Triggered when pedestrian presses button
- Shortens current green/yellow
- Goes to red quickly
- Shows pedestrian walk signal
- Returns to normal cycle after pedestrian crosses
""")
