# Mediator Pattern - Complete Tutorial

## Table of Contents
1. [Introduction](#introduction)
2. [The Problem](#the-problem)
3. [The Solution](#the-solution)
4. [Pattern Structure](#pattern-structure)
5. [When to Use](#when-to-use)
6. [Implementation Guide](#implementation-guide)
7. [Examples](#examples)
8. [Mediator vs Observer](#mediator-vs-observer)
9. [Best Practices](#best-practices)
10. [Common Pitfalls](#common-pitfalls)

---

## Introduction

The **Mediator Pattern** is a behavioral design pattern that defines an object that encapsulates how a set of objects interact. It promotes loose coupling by keeping objects from referring to each other explicitly, and it lets you vary their interaction independently.

### Key Concept
Instead of components communicating directly with each other (creating a web of dependencies), they communicate through a central mediator object.

### Real-World Analogy
Think of an **air traffic control tower**:
- Pilots don't communicate directly with each other
- All communication goes through the control tower
- The tower coordinates all aircraft movements
- This prevents chaos and ensures safety

---

## The Problem

### Without Mediator: Tangled Dependencies

When objects communicate directly with each other, you get:

```
Object A ←→ Object B
   ↕  ⤫      ↕
Object C ←→ Object D
```

**Problems:**
1. **Tight Coupling**: Each object must know about many other objects
2. **Complexity**: N*(N-1) connections for N objects
3. **Hard to Maintain**: Changes to one object affect many others
4. **Difficult to Test**: Can't test objects in isolation
5. **No Central Control**: Can't easily add cross-cutting features like logging, validation

### Code Example - Without Mediator

```python
class UserWithoutMediator:
    def __init__(self, name: str):
        self.name = name
        self.contacts: List['UserWithoutMediator'] = []  # Must track all others!

    def add_contact(self, user: 'UserWithoutMediator'):
        self.contacts.append(user)  # Manual connection management

    def send_message(self, message: str, recipient: 'UserWithoutMediator'):
        # Direct coupling - must know about recipient
        recipient.receive_message(message, self)

# Setting up 3 users requires 6 connections!
alice = UserWithoutMediator("Alice")
bob = UserWithoutMediator("Bob")
charlie = UserWithoutMediator("Charlie")

alice.add_contact(bob)
alice.add_contact(charlie)
bob.add_contact(alice)
bob.add_contact(charlie)
charlie.add_contact(alice)
charlie.add_contact(bob)
```

---

## The Solution

### With Mediator: Clean Architecture

```
Object A ↘
Object B → Mediator → Coordination Logic
Object C ↗
```

**Benefits:**
1. **Loose Coupling**: Objects only know about the mediator
2. **Simplicity**: N connections for N objects
3. **Easy to Maintain**: Changes localized to mediator
4. **Testable**: Objects can be tested independently
5. **Centralized Control**: Easy to add features like logging, validation, rules

### Code Example - With Mediator

```python
class ChatMediator(ABC):
    @abstractmethod
    def send_message(self, message: str, sender: 'User', recipient: Optional['User'] = None):
        pass

class User:
    def __init__(self, name: str, mediator: ChatMediator):
        self.name = name
        self.mediator = mediator  # Only knows about mediator!

    def send(self, message: str):
        self.mediator.send_message(message, self)  # Indirect communication

    def receive(self, message: str, sender: 'User'):
        print(f"{self.name} received: {message}")

class ChatRoom(ChatMediator):
    def __init__(self):
        self.users: List[User] = []

    def send_message(self, message: str, sender: User, recipient: Optional[User] = None):
        # Mediator coordinates all communication
        if recipient:
            recipient.receive(message, sender)
        else:
            for user in self.users:
                if user != sender:
                    user.receive(message, sender)

# Setting up 3 users requires only 3 connections!
chat_room = ChatRoom()
alice = User("Alice", chat_room)
bob = User("Bob", chat_room)
charlie = User("Charlie", chat_room)
```

---

## Pattern Structure

### UML Class Diagram

```
┌─────────────────┐
│    Mediator     │◄───────────────┐
│   <<abstract>>  │                │
├─────────────────┤                │
│ +notify(...)    │                │
└─────────────────┘                │
         △                         │
         │                         │
         │                         │
┌─────────────────┐         ┌──────────────┐
│ ConcreteMediator│         │  Component   │
├─────────────────┤         ├──────────────┤
│ -components     │◄────────┤ -mediator    │
│ +notify(...)    │         │ +operation() │
└─────────────────┘         └──────────────┘
                                    △
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
            ┌───────────┐   ┌───────────┐   ┌───────────┐
            │Component A│   │Component B│   │Component C│
            └───────────┘   └───────────┘   └───────────┘
```

### Components

1. **Mediator (Abstract)**: Defines interface for communicating with components
2. **ConcreteMediator**: Implements coordination logic, maintains references to components
3. **Component**: Base class that knows about its mediator
4. **ConcreteComponents**: Specific components that communicate through mediator

---

## When to Use

### Use Mediator When:

1. **Complex Interdependencies**: Components have complex communication patterns
2. **Many-to-Many Relationships**: Multiple objects need to coordinate
3. **Tight Coupling Problem**: Direct references make system rigid
4. **Reusability Needed**: Want to reuse components in different contexts
5. **Centralized Control Required**: Need to enforce rules, logging, validation

### Examples of Good Use Cases:

- **GUI Dialogs**: Form components that affect each other (validation, enabling/disabling)
- **Chat Systems**: Users communicating through a chat room
- **Air Traffic Control**: Aircraft coordinating through a tower
- **Smart Home Systems**: Devices coordinating through a hub
- **Game Networking**: Players communicating through a server
- **MVC/MVVM Frameworks**: Controller/ViewModel acts as mediator

### Don't Use Mediator When:

- **Simple Relationships**: Only 2-3 objects with simple interactions
- **One-Way Communication**: Use Observer pattern instead
- **Performance Critical**: Mediator adds indirection overhead
- **No Coordination Needed**: Objects are truly independent

---

## Implementation Guide

### Step 1: Define Abstract Mediator

```python
from abc import ABC, abstractmethod

class Mediator(ABC):
    """Abstract mediator interface"""

    @abstractmethod
    def notify(self, sender: 'Component', event: str, data: any = None):
        """Handle events from components"""
        pass
```

### Step 2: Create Base Component

```python
class Component(ABC):
    """Base component that communicates through mediator"""

    def __init__(self, mediator: Optional[Mediator] = None):
        self.mediator = mediator

    def set_mediator(self, mediator: Mediator):
        self.mediator = mediator

    def _notify(self, event: str, data: any = None):
        """Send event to mediator"""
        if self.mediator:
            self.mediator.notify(self, event, data)
```

### Step 3: Implement Concrete Components

```python
class Button(Component):
    """Concrete component - doesn't know about other components"""

    def click(self):
        print("Button clicked")
        self._notify("click")  # Just tell mediator

class TextField(Component):
    """Another concrete component"""

    def __init__(self, mediator: Optional[Mediator] = None):
        super().__init__(mediator)
        self.text = ""

    def set_text(self, text: str):
        self.text = text
        self._notify("text_changed", text)  # Just tell mediator
```

### Step 4: Implement Concrete Mediator

```python
class DialogMediator(Mediator):
    """Concrete mediator with coordination logic"""

    def __init__(self):
        self.button = Button(self)
        self.text_field = TextField(self)

    def notify(self, sender: Component, event: str, data: any = None):
        """Central coordination logic"""

        if event == "text_changed":
            # Enable button only if text is not empty
            self.button.enabled = len(data) > 0

        elif event == "click":
            # Submit the form
            self.submit(self.text_field.text)

    def submit(self, data: str):
        print(f"Form submitted: {data}")
```

### Step 5: Use the Pattern

```python
# Create mediator (which creates and wires components)
dialog = DialogMediator()

# Interact with components
dialog.text_field.set_text("Hello")  # Enables button
dialog.button.click()  # Submits form
```

---

## Examples

### Example 1: Chat Room (Basic)

**File:** `mediator_01_basic.py`

Demonstrates:
- Users communicating through a chat room
- Broadcast and direct messages
- Message filtering and history
- Adding features (logging, validation) without changing users

**Key Insight:** Users don't know about each other, only the chat room.

### Example 2: Air Traffic Control (Safety-Critical)

**File:** `mediator_02_airport.py`

Demonstrates:
- Aircraft coordinating through control tower
- Centralized resource management (runway)
- Emergency handling with priority
- Multiple towers coordinating (mediator of mediators)

**Key Insight:** Mediator is essential for safety - prevents chaos and conflicts.

### Example 3: UI Dialog (Event-Driven)

**File:** `mediator_03_ui.py`

Demonstrates:
- Form validation across multiple fields
- Conditional component visibility
- Enable/disable coordination
- Complex business rules in mediator

**Key Insight:** UI components remain simple, complexity in mediator.

### Example 4: Smart Home Hub (Exercise)

**File:** `mediator_05_exercise.py`

Exercise to implement:
- Smart devices communicating through hub
- Automation rules (motion → lights)
- Mode changes (home/away)
- Complex event coordination

---

## Mediator vs Observer

Both patterns reduce coupling, but serve different purposes:

### Observer Pattern

```
┌──────────┐
│ Subject  │──notifies──→ Observer 1
└──────────┘              Observer 2
                         Observer 3
```

**Characteristics:**
- **One-to-many** relationship
- **Uni-directional** (subject → observers)
- Subject doesn't know observers
- Observers are independent of each other
- **Event notification** pattern

**Use for:** Event systems, data binding, pub/sub

### Mediator Pattern

```
Component A ↘
Component B → Mediator → Coordination Logic
Component C ↗
```

**Characteristics:**
- **Many-to-many** relationship
- **Bi-directional** (components ↔ mediator)
- Mediator knows all components
- Components coordinate through mediator
- **Coordination** pattern

**Use for:** Complex interactions, workflows, dialogs

### Can Be Combined!

```python
class ChatRoomWithObserver(Mediator, Observable):
    """Mediator that also broadcasts events"""

    def send_message(self, message: str, sender: User):
        # Mediator behavior: route message
        for user in self.users:
            if user != sender:
                user.receive(message, sender)

        # Observer behavior: notify listeners
        self.notify_observers("message_sent", message)
```

### Comparison Table

| Aspect | Mediator | Observer |
|--------|----------|----------|
| **Relationship** | Many-to-many | One-to-many |
| **Direction** | Bi-directional | Uni-directional |
| **Awareness** | Mediator knows components | Subject doesn't know observers |
| **Purpose** | Coordination | Notification |
| **Complexity** | Centralized in mediator | Distributed |
| **Use Case** | Workflows, dialogs | Events, data binding |

---

## Best Practices

### 1. Keep Components Simple

**Good:**
```python
class Light(Component):
    def turn_on(self):
        self.is_on = True
        self._notify("turned_on")  # Just notify
```

**Bad:**
```python
class Light(Component):
    def turn_on(self):
        self.is_on = True
        # Don't put coordination logic in components!
        if self.thermostat.temp < 70:
            self.thermostat.increase_temp()
```

### 2. Don't Let Mediator Become a God Object

**Problem:** Mediator becomes too large and complex

**Solutions:**
- Split into multiple mediators (by domain)
- Extract coordination logic into strategy classes
- Use helper methods to organize code

```python
class SmartHomeHub(Mediator):
    def notify(self, sender: Component, event: str, data: any = None):
        # Delegate to specialized handlers
        if event.startswith("security_"):
            self._handle_security_event(sender, event, data)
        elif event.startswith("climate_"):
            self._handle_climate_event(sender, event, data)
        # ...
```

### 3. Use Dependency Injection

**Good:**
```python
class User:
    def __init__(self, name: str, mediator: ChatMediator):
        self.mediator = mediator  # Injected
```

**Bad:**
```python
class User:
    def __init__(self, name: str):
        self.mediator = ChatRoom()  # Hard-coded dependency
```

### 4. Make Events Explicit

**Good:**
```python
class Events:
    BUTTON_CLICKED = "button_clicked"
    TEXT_CHANGED = "text_changed"

self._notify(Events.BUTTON_CLICKED)  # Type-safe
```

**Bad:**
```python
self._notify("btn_clk")  # Typo-prone magic strings
```

### 5. Consider Using Event Objects

For complex events with multiple parameters:

```python
from dataclasses import dataclass

@dataclass
class Event:
    type: str
    source: Component
    data: any
    timestamp: datetime

class Component:
    def _notify(self, event_type: str, data: any = None):
        event = Event(event_type, self, data, datetime.now())
        self.mediator.notify(event)
```

### 6. Provide Clear Interfaces

```python
class SmartHomeHub(Mediator):
    # Clear public API
    def activate_away_mode(self): ...
    def activate_home_mode(self): ...
    def get_status_report(self): ...

    # Private coordination
    def _handle_motion_detected(self): ...
    def _handle_door_opened(self): ...
```

### 7. Document Coordination Rules

```python
class DialogMediator(Mediator):
    """
    Coordinates form validation:

    Rules:
    - Submit button enabled only when:
      * Username length >= 3
      * Password length >= 8
      * Passwords match
      * Terms accepted

    - Password confirmation field enabled only after password entered
    - Show strength indicator while typing password
    """
    def notify(self, sender: Component, event: str, data: any = None):
        # Implementation...
```

---

## Common Pitfalls

### 1. Mediator Becomes Too Complex

**Problem:**
```python
class MegaMediator(Mediator):
    def notify(self, sender, event, data):
        if event == "event1":
            # 100 lines of logic
        elif event == "event2":
            # 150 lines of logic
        # ... 50 more events
```

**Solution:** Split into multiple mediators or use helper methods

```python
class UserManagementMediator(Mediator):
    # Handles user-related coordination
    pass

class SecurityMediator(Mediator):
    # Handles security-related coordination
    pass
```

### 2. Components Still Reference Each Other

**Problem:**
```python
class Component1:
    def __init__(self, mediator, component2):
        self.mediator = mediator
        self.component2 = component2  # Don't do this!
```

**Solution:** Only reference the mediator

```python
class Component1:
    def __init__(self, mediator):
        self.mediator = mediator  # Only reference to mediator
```

### 3. Not Using the Mediator Consistently

**Problem:**
```python
# Sometimes through mediator
user.send_through_mediator(message)

# Sometimes direct
user.direct_message(other_user, message)  # Inconsistent!
```

**Solution:** Always use mediator for communication

### 4. Circular Dependencies in Initialization

**Problem:**
```python
mediator = Mediator()
component = Component(mediator)  # Component needs mediator
mediator.add_component(component)  # Mediator needs component
```

**Solution:** Use two-phase initialization or builder pattern

```python
# Option 1: Two-phase
component = Component()
mediator = Mediator()
component.set_mediator(mediator)

# Option 2: Builder
builder = DialogBuilder()
builder.add_button("Submit")
builder.add_text_field("Username")
dialog = builder.build()  # Wires everything internally
```

### 5. Over-Engineering Simple Interactions

**Problem:** Using mediator for 2 components with simple interaction

**Solution:** Use mediator only when complexity justifies it

```python
# Simple case - direct communication is fine
button.on_click = lambda: text_field.clear()

# Complex case - use mediator
# Multiple components with complex validation,
# conditional visibility, cross-field validation, etc.
```

---

## Performance Considerations

### Overhead

Mediator adds indirection:
```
Direct:   ComponentA → ComponentB          (1 call)
Mediator: ComponentA → Mediator → ComponentB  (2 calls)
```

**When it matters:**
- High-frequency communication (game loops, real-time systems)
- Performance-critical paths

**When it doesn't matter:**
- UI interactions (human-speed)
- Business logic (coordination is more important)
- Most applications (maintainability > micro-optimization)

### Optimization Tips

1. **Batch notifications**
```python
class Mediator:
    def begin_batch(self):
        self.batching = True

    def end_batch(self):
        self.batching = False
        self.process_batch()
```

2. **Cache coordination results**
```python
class Mediator:
    def __init__(self):
        self.validation_cache = {}

    def validate(self, data):
        cache_key = hash(data)
        if cache_key not in self.validation_cache:
            self.validation_cache[cache_key] = self._expensive_validation(data)
        return self.validation_cache[cache_key]
```

3. **Use async for I/O-bound coordination**
```python
class Mediator:
    async def notify(self, sender, event, data):
        # Coordinate asynchronously
        tasks = [self.handle1(), self.handle2()]
        await asyncio.gather(*tasks)
```

---

## Testing

### Testing Components in Isolation

```python
class MockMediator(Mediator):
    def __init__(self):
        self.events = []

    def notify(self, sender, event, data):
        self.events.append((sender, event, data))

def test_button():
    mock_mediator = MockMediator()
    button = Button(mock_mediator)

    button.click()

    assert len(mock_mediator.events) == 1
    assert mock_mediator.events[0][1] == "click"
```

### Testing Mediator Logic

```python
def test_mediator_coordination():
    mediator = DialogMediator()

    # Initially button is disabled
    assert not mediator.button.enabled

    # Enter text
    mediator.text_field.set_text("Hello")

    # Button should now be enabled
    assert mediator.button.enabled
```

### Integration Testing

```python
def test_full_workflow():
    mediator = DialogMediator()

    # Simulate user interaction
    mediator.text_field.set_text("username")
    mediator.password_field.set_text("password123")
    mediator.terms_checkbox.toggle()

    # Should be able to submit
    assert mediator.submit_button.enabled

    # Click submit
    mediator.submit_button.click()

    # Verify submission happened
    assert mediator.submitted_data is not None
```

---

## Real-World Examples

### 1. MVC/MVVM Frameworks

**Controller/ViewModel acts as mediator:**
```python
class LoginController(Mediator):
    def __init__(self):
        self.view = LoginView(self)
        self.model = UserModel()

    def notify(self, sender, event, data):
        if event == "login_button_clicked":
            username = self.view.username_field.text
            password = self.view.password_field.text
            self.model.authenticate(username, password)
```

### 2. Game Networking

**Server acts as mediator:**
```python
class GameServer(Mediator):
    def notify(self, player, event, data):
        if event == "player_moved":
            # Broadcast to other players
            for other_player in self.players:
                if other_player != player:
                    other_player.receive_update(data)
```

### 3. Workflow Engines

**Workflow engine acts as mediator:**
```python
class WorkflowEngine(Mediator):
    def notify(self, step, event, data):
        if event == "step_completed":
            next_step = self.get_next_step(step)
            next_step.execute(data)
```

---

## Summary

### Key Points

1. **Purpose**: Reduce coupling by centralizing communication
2. **Structure**: Components communicate through mediator, not directly
3. **Benefits**: Loose coupling, easy to maintain, centralized control
4. **Trade-offs**: Mediator can become complex
5. **Use When**: Complex interdependencies, many-to-many communication

### Quick Reference

**When to use Mediator:**
- Complex component interactions
- Need centralized control
- Want reusable components

**When to use Observer:**
- Event notifications
- One-to-many relationships
- Decentralized communication

**When to use neither:**
- Simple 1-to-1 relationships
- Components are truly independent

### Further Reading

- **Design Patterns** by Gang of Four (original source)
- **Head First Design Patterns** (accessible introduction)
- **Refactoring to Patterns** by Joshua Kerievsky
- Real implementations: Qt Signals/Slots, JavaFX Properties, WPF Commanding

---

## Practice Exercise

Try the smart home hub exercise in `mediator_05_exercise.py`:

1. Implement the device classes
2. Implement the hub mediator
3. Add automation rules:
   - Motion detected → Turn on lights
   - Door opened while armed → Trigger alarm
   - Temperature drops → Adjust thermostat
4. Implement home/away modes
5. Add your own creative automation!

**Challenge:** Implement a learning mode where the hub learns patterns and suggests automations.

---

## Conclusion

The Mediator pattern is powerful for managing complex interactions between objects. By centralizing communication logic, you get:

- **Cleaner code**: Components don't know about each other
- **Easier maintenance**: Changes localized to mediator
- **Better testability**: Components can be tested in isolation
- **Flexible design**: Easy to add new components or change interactions

Remember: **Use when coordination logic is complex, avoid when it's simple.**

Happy coding!
