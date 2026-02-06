"""
STATE PATTERN - Basic Tutorial Example

The State Pattern allows an object to alter its behavior when its internal
state changes. The object will appear to change its class.

Real-world analogy: A light switch. The same action (flip switch) has different
behavior depending on the current state (on/off). When off, flipping turns it on.
When on, flipping turns it off.

Key Concept: Instead of complex if/else statements based on state,
encapsulate each state as a separate class.
"""

# ============================================================
# STATE INTERFACE
# ============================================================

class State:
    """Base state interface - defines what all states can do"""
    def turn_on(self, light):
        raise NotImplementedError()

    def turn_off(self, light):
        raise NotImplementedError()


# ============================================================
# CONCRETE STATES
# ============================================================

class OnState(State):
    """State when light is ON"""
    def turn_on(self, light):
        print("💡 Light is already ON!")

    def turn_off(self, light):
        print("💡 Turning light OFF...")
        light.set_state(OffState())


class OffState(State):
    """State when light is OFF"""
    def turn_on(self, light):
        print("💡 Turning light ON...")
        light.set_state(OnState())

    def turn_off(self, light):
        print("💡 Light is already OFF!")


# ============================================================
# CONTEXT
# ============================================================

class Light:
    """Context - the object whose behavior changes based on state"""
    def __init__(self):
        # Start in OFF state
        self._state = OffState()

    def set_state(self, state):
        """Change the current state"""
        self._state = state

    def turn_on(self):
        """Delegate to current state"""
        self._state.turn_on(self)

    def turn_off(self):
        """Delegate to current state"""
        self._state.turn_off(self)


# ============================================================
# WITHOUT STATE PATTERN (for comparison)
# ============================================================

class LightWithoutStatePattern:
    """Same light, but using if/else instead of State Pattern"""
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        if self.is_on:
            print("💡 Light is already ON!")
        else:
            print("💡 Turning light ON...")
            self.is_on = True

    def turn_off(self):
        if self.is_on:
            print("💡 Turning light OFF...")
            self.is_on = False
        else:
            print("💡 Light is already OFF!")


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("         State Pattern - Basic Light Switch")
    print("="*60)

    # Using State Pattern
    print("\n1. WITH STATE PATTERN")
    print("-" * 60)

    light = Light()

    print("Action: Turn ON")
    light.turn_on()

    print("\nAction: Turn ON (again)")
    light.turn_on()

    print("\nAction: Turn OFF")
    light.turn_off()

    print("\nAction: Turn OFF (again)")
    light.turn_off()

    print("\nAction: Turn ON")
    light.turn_on()

    # Without State Pattern (for comparison)
    print("\n\n2. WITHOUT STATE PATTERN (if/else approach)")
    print("-" * 60)

    light2 = LightWithoutStatePattern()

    print("Action: Turn ON")
    light2.turn_on()

    print("\nAction: Turn ON (again)")
    light2.turn_on()

    print("\nAction: Turn OFF")
    light2.turn_off()

    print("\n\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. STATE ENCAPSULATION:
   ✓ Each state is a separate class (OnState, OffState)
   ✓ State-specific behavior is in state classes
   ✓ No if/else checking state in Light class

2. BEHAVIOR DELEGATION:
   ✓ Light delegates actions to current state
   ✓ State determines what happens
   ✓ State can change the context's state

3. BENEFITS:
   ✓ Cleaner than if/else for complex state logic
   ✓ Easy to add new states (just add new class)
   ✓ State-specific code is localized
   ✓ Follows Open/Closed Principle

4. WHEN TO USE:
   ✓ Object behavior changes based on state
   ✓ Multiple states with different behaviors
   ✓ Complex state transition logic
   ✓ Want to avoid large if/else or switch statements

5. STATE PATTERN vs IF/ELSE:
   - Simple example: if/else is fine
   - Complex states: State Pattern is better
   - Many states: State Pattern scales better
""")

    print("\n" + "="*60)
    print("💡 PATTERN STRUCTURE:")
    print("="*60)
    print("""
    Context (Light)
        │
        │ delegates to
        ▼
    State interface
        │
        ├── ConcreteStateA (OnState)
        └── ConcreteStateB (OffState)

Each state knows:
- What to do for each action
- How to transition to other states
""")
