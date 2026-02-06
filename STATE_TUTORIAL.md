# State Pattern Tutorial

## What is the State Pattern?

The **State Pattern** allows an object to alter its behavior when its internal state changes. The object will appear to change its class. Instead of using complex conditional statements, the pattern encapsulates each state as a separate class.

### Real-World Analogy
Think of a light switch. When it's OFF, flipping the switch turns it ON. When it's ON, flipping the switch turns it OFF. The same action (flip) produces different results depending on the state. The switch "changes its behavior" based on its state.

---

## When to Use the State Pattern?

Use the State Pattern when:

1. ✅ An object's behavior depends on its state
2. ✅ You have multiple states with different behaviors
3. ✅ State-dependent behavior is scattered across methods with conditionals
4. ✅ State transitions are complex
5. ✅ You want to avoid large conditional statements (`if/elif/else` or `switch`)
6. ✅ States need to be added or modified frequently

---

## Tutorial Files (Run in Order)

### 1. `state_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Simple light switch (ON/OFF states) demonstrating core concepts.

```bash
python state_01_basic.py
```

**What you'll learn:**
- Basic state pattern structure
- State encapsulation
- State transitions
- Comparison with if/else approach

---

### 2. `state_02_vending.py`
**Difficulty:** ⭐⭐ Intermediate

Classic vending machine with multiple states and transitions.

```bash
python state_02_vending.py
```

**What you'll learn:**
- Multiple states (Idle, HasMoney, Dispensing, OutOfStock)
- Complex state transitions
- State-dependent validations
- Real-world business logic

---

### 3. `state_03_document.py`
**Difficulty:** ⭐⭐ Intermediate

Document workflow system (Draft, Moderation, Published, Archived).

```bash
python state_03_document.py
```

**What you'll learn:**
- Workflow management
- Role-based permissions
- State-based access control
- Timestamp tracking

---

### 4. `state_04_player.py`
**Difficulty:** ⭐⭐ Intermediate

Media player with playback states (Stopped, Playing, Paused).

```bash
python state_04_player.py
```

**What you'll learn:**
- User interface states
- State transition diagrams
- Button behavior changes
- Practical UI application

---

### 5. `state_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build a traffic light system with timed state transitions.

```bash
python state_05_exercise.py
```

**What you'll learn:**
- Timed state transitions
- Emergency overrides
- Multiple coordinated state machines
- Solution included!

---

## State Pattern Structure

```
┌──────────────┐
│   Context    │
│  (TrafficL.) │──┐
└──────────────┘  │ delegates to
                  │
                  ▼
            ┌──────────┐
            │  State   │
            │(abstract)│
            └─────┬────┘
                  │
      ┌───────────┼───────────┐
      │           │           │
┌─────▼────┐ ┌───▼────┐ ┌────▼─────┐
│RedState  │ │YellowS.│ │GreenState│
└──────────┘ └────────┘ └──────────┘

Context maintains reference to current state.
State classes handle state-specific behavior.
```

---

## Key Components

### 1. **State Interface**
Defines operations that all states must implement.

```python
class State:
    def handle_request(self, context):
        raise NotImplementedError()
```

### 2. **Concrete States**
Implement behavior for specific states.

```python
class ConcreteStateA(State):
    def handle_request(self, context):
        # State A behavior
        context.set_state(ConcreteStateB())

class ConcreteStateB(State):
    def handle_request(self, context):
        # State B behavior
        context.set_state(ConcreteStateA())
```

### 3. **Context**
Maintains current state and delegates requests.

```python
class Context:
    def __init__(self):
        self._state = ConcreteStateA()

    def set_state(self, state):
        self._state = state

    def request(self):
        self._state.handle_request(self)
```

---

## Without State Pattern vs With State Pattern

### ❌ Without State Pattern (If/Else Hell)

```python
class TrafficLight:
    def __init__(self):
        self.state = "red"

    def next(self):
        if self.state == "red":
            self.state = "green"
            self.duration = 45
        elif self.state == "green":
            self.state = "yellow"
            self.duration = 5
        elif self.state == "yellow":
            self.state = "red"
            self.duration = 30

    def can_cross(self):
        if self.state == "red":
            return False
        elif self.state == "green":
            return True
        elif self.state == "yellow":
            return False

    def emergency(self):
        if self.state == "red":
            print("Already red")
        elif self.state == "green":
            self.state = "red"
        elif self.state == "yellow":
            self.state = "red"
```

**Problems:**
- ❌ Every method has state checking logic
- ❌ Hard to maintain as states increase
- ❌ State logic scattered across methods
- ❌ Difficult to test
- ❌ Violates Open/Closed Principle

### ✅ With State Pattern

```python
# State classes
class RedState:
    def next(self, light):
        light.set_state(GreenState())

    def can_cross(self):
        return False

    def emergency(self, light):
        print("Already red")

# Context
class TrafficLight:
    def __init__(self):
        self._state = RedState()

    def next(self):
        self._state.next(self)

    def can_cross(self):
        return self._state.can_cross()

    def emergency(self):
        self._state.emergency(self)
```

**Benefits:**
- ✅ Each state is a separate class
- ✅ Easy to add new states
- ✅ State logic encapsulated
- ✅ Easy to test
- ✅ Follows Open/Closed Principle

---

## Common State Pattern Examples

### 1. **TCP Connection**
```
Closed → Listen → Established → Close-Wait → Closed
```

### 2. **Order Processing**
```
Pending → Paid → Shipped → Delivered → Completed
          ↓
      Cancelled
```

### 3. **Game Character**
```
Idle → Walking → Running → Jumping → Landing → Idle
  ↓
Attacking → Idle
```

### 4. **Document Lifecycle**
```
Draft → Review → Approved → Published → Archived
         ↓
      Rejected → Draft
```

### 5. **Media Player**
```
Stopped → Playing → Paused → Stopped
           ↓
        Buffering → Playing
```

---

## State Transition Control

### Who Controls Transitions?

**Option 1: States Control Transitions** (Recommended)
```python
class RedState:
    def next(self, light):
        light.set_state(GreenState())  # State decides next state
```
✅ Encapsulates transition logic
✅ State knows its successor

**Option 2: Context Controls Transitions**
```python
class TrafficLight:
    def next(self):
        if isinstance(self._state, RedState):
            self.set_state(GreenState())
```
❌ Context needs to know all states
❌ Violates encapsulation

**Best Practice:** Let states control their own transitions.

---

## Benefits of State Pattern

### ✅ Eliminates Conditionals
No more large `if/elif/else` or `switch` statements.

### ✅ Localizes State-Specific Behavior
All logic for a state is in one place.

### ✅ Makes State Transitions Explicit
Clear, trackable state changes.

### ✅ Follows SOLID Principles
- **Single Responsibility**: Each state class has one job
- **Open/Closed**: Add states without modifying existing code

### ✅ Easy to Test
Test each state independently.

### ✅ Easy to Extend
Add new states by creating new classes.

---

## Drawbacks of State Pattern

### ❌ Increased Number of Classes
Each state becomes a class (can be many for complex systems).

### ❌ Can Be Overkill for Simple Cases
If you have 2-3 simple states, `if/else` might be simpler.

### ❌ State Explosion
Very complex systems might have too many states.

**Solution:** Combine with other patterns (Strategy, Command).

---

## State vs Strategy Pattern

Both patterns look similar but have different intents:

| Aspect | State | Strategy |
|--------|-------|----------|
| **Intent** | Change behavior based on state | Choose algorithm at runtime |
| **Who decides** | Object itself | Client |
| **Transitions** | States change during execution | Strategy usually stays same |
| **Awareness** | States know about each other | Strategies are independent |
| **Example** | Traffic light states | Sorting algorithms |

```python
# STATE: Object changes its own state
light.next()  # Light transitions Red → Green → Yellow

# STRATEGY: Client chooses strategy
sorter = Sorter(QuickSort())  # Client picks algorithm
sorter.set_strategy(MergeSort())  # Client changes it
```

---

## Implementation Tips

### 1. **Singleton States**
If states have no instance variables, use singletons:

```python
class RedState:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

### 2. **State Factory**
Create states from a factory:

```python
class StateFactory:
    @staticmethod
    def create_state(state_name):
        states = {
            'red': RedState(),
            'yellow': YellowState(),
            'green': GreenState()
        }
        return states.get(state_name)
```

### 3. **State Context Passing**
States can access context:

```python
class State:
    def enter(self, context):
        """Called when entering state"""
        pass

    def exit(self, context):
        """Called when leaving state"""
        pass
```

---

## Real-World Applications

### 1. **Game Development**
Character states (idle, walking, jumping, attacking).

### 2. **Workflow Systems**
Document approval, order processing, ticketing systems.

### 3. **Network Protocols**
TCP connections, HTTP requests, WebSocket states.

### 4. **UI Components**
Buttons (enabled, disabled, loading), forms (editing, submitting, success).

### 5. **Hardware Control**
Device states (off, standby, running, error).

### 6. **Embedded Systems**
Traffic lights, elevators, vending machines.

---

## Python-Specific Considerations

### Using Enums for State Tracking (Optional)

```python
from enum import Enum, auto

class LightState(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()

# Can use with State Pattern for type safety
```

### Using `__call__` for Actions

```python
class State:
    def __call__(self, context, action):
        """States can be callable"""
        method = getattr(self, action, None)
        if method:
            return method(context)
```

---

## Best Practices

### ✅ DO:
1. **Use when you have 3+ states** with different behaviors
2. **Let states control transitions** (encapsulation)
3. **Keep state classes simple** (single responsibility)
4. **Document state diagram** (visual aid)
5. **Test each state independently**

### ❌ DON'T:
1. **Don't use for simple 2-state systems** (`if/else` is fine)
2. **Don't put business logic in context** (delegate to states)
3. **Don't create state explosion** (combine related states)
4. **Don't make states depend on each other** (except transitions)
5. **Don't forget edge cases** (invalid transitions)

---

## Common Pitfalls

### Pitfall 1: Forgetting to Handle All Actions in All States
```python
# ✅ GOOD: Handle all actions
class State:
    def play(self, player):
        pass  # Define behavior or print "not allowed"

# ❌ BAD: Missing methods cause AttributeError
```

### Pitfall 2: Circular Dependencies
```python
# ❌ BAD: States import each other
from state_b import StateB

class StateA:
    def next(self, context):
        context.set_state(StateB())

# ✅ GOOD: Forward references or lazy imports
class StateA:
    def next(self, context):
        from state_b import StateB
        context.set_state(StateB())
```

### Pitfall 3: Too Many States
```python
# If you have 20+ states, consider:
# - Hierarchical states (sub-states)
# - Combining similar states
# - Using data-driven approach
```

---

## Quick Reference

| Aspect | State Pattern |
|--------|---------------|
| **Type** | Behavioral |
| **Intent** | Change behavior based on state |
| **Structure** | Context + State interface + Concrete states |
| **Benefits** | Eliminates conditionals, encapsulation |
| **Use when** | 3+ states with different behaviors |
| **Avoid when** | Simple 2-state toggle |

---

## Summary

The State Pattern is essential for:
- ✅ Managing complex state-dependent behavior
- ✅ Eliminating large conditional statements
- ✅ Making state transitions explicit
- ✅ Following SOLID principles
- ✅ Building maintainable, testable code

**Remember:** If your code has lots of `if state == ...` checks scattered everywhere, consider using the State Pattern!

Start with `state_01_basic.py` and work your way through the examples!
