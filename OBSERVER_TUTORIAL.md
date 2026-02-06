# Observer Pattern Tutorial

## What is the Observer Pattern?

The **Observer Pattern** is a behavioral design pattern that defines a one-to-many dependency between objects. When one object (the **Subject**) changes state, all its dependents (the **Observers**) are notified and updated automatically.

### Real-World Analogy
Think of a newspaper subscription. The newspaper publisher (Subject) doesn't send papers to random people. Only those who have subscribed (Observers) receive the paper. People can subscribe or unsubscribe at any time.

---

## When to Use the Observer Pattern?

Use the Observer Pattern when:

1. ✅ Changes in one object require changing others, and you don't know how many objects need to change
2. ✅ An object should notify other objects without making assumptions about who those objects are
3. ✅ You need a publish-subscribe mechanism in your application
4. ✅ You want loose coupling between interacting objects

---

## Tutorial Files (Run in Order)

### 1. `observer_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

YouTube channel subscription example demonstrating the core concept.

```bash
python observer_01_basic.py
```

**What you'll learn:**
- Basic subject/observer structure
- Attach, detach, and notify mechanics
- How observers react to subject changes

---

### 2. `observer_02_stock.py`
**Difficulty:** ⭐⭐ Intermediate

Stock market example with dashboards, alerts, and trading bots.

```bash
python observer_02_stock.py
```

**What you'll learn:**
- Multiple observer types reacting differently to the same event
- Using Python properties to trigger notifications
- Practical use case with stock price monitoring

---

### 3. `observer_03_event_system.py`
**Difficulty:** ⭐⭐ Intermediate

Generic event emitter system (pub/sub) with user accounts and shopping cart.

```bash
python observer_03_event_system.py
```

**What you'll learn:**
- Event-based variant (subscribe to specific events)
- How EventEmitter systems work (like Node.js)
- Using callbacks instead of observer classes

---

### 4. `observer_04_advanced.py`
**Difficulty:** ⭐⭐⭐ Advanced

Push vs Pull models, weak references, and property observers.

```bash
python observer_04_advanced.py
```

**What you'll learn:**
- Push Model (subject sends data) vs Pull Model (observer queries subject)
- Weak references to prevent memory leaks
- Python descriptors for automatic property observation

---

## Observer Pattern Structure

```
┌──────────────┐         ┌──────────────┐
│   Subject    │         │   Observer   │
│              │◄────────│  (Abstract)  │
│ + attach()   │  many   └──────▲───────┘
│ + detach()   │                │
│ + notify()   │         ┌──────┴───────┐
└──────────────┘         │  Concrete    │
       │                 │  Observer    │
       │ notifies        │              │
       └────────────────►│ + update()   │
                         └──────────────┘
```

---

## Key Components

### 1. **Subject (Observable)**
The object that holds state and notifies observers of changes.

```python
class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)
```

### 2. **Observer**
The interface for objects that should be notified of changes.

```python
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, subject):
        pass
```

### 3. **Concrete Observer**
Implements the update method to react to changes.

```python
class ConcreteObserver(Observer):
    def update(self, subject):
        print(f"State changed to: {subject.state}")
```

### 4. **Client**
Sets up the subject-observer relationships.

```python
subject = ConcreteSubject()
subject.attach(ObserverA())
subject.attach(ObserverB())

subject.state = "new value"  # Both observers notified!
```

---

## Push vs Pull Model

### Push Model ✅
Subject **pushes** data directly to observers.

```python
def notify(self):
    for observer in self._observers:
        observer.update(temperature=self.temp, humidity=self.humid)
```

**Advantages:**
- Simple, observers get everything immediately
- Observers don't need a reference to the subject

**Disadvantages:**
- May send unnecessary data
- Interface must include all possible data

---

### Pull Model
Subject notifies, observers **pull** what they need.

```python
def notify(self):
    for observer in self._observers:
        observer.update(self)  # Pass reference to subject

# Observer pulls only what it needs:
def update(self, subject):
    temp = subject.temperature  # Pull specific data
```

**Advantages:**
- Observers get only what they need
- More flexible, subject interface doesn't change

**Disadvantages:**
- Observers need a reference to the subject
- Slightly more complex

---

## Common Use Cases

1. **GUI Event Handling**
   - Button clicks, mouse events, keyboard input
   - Example: UI components reacting to user actions

2. **Data Binding / MVC**
   - Model changes automatically update the View
   - Example: Spreadsheet cells updating when source data changes

3. **Pub/Sub Messaging**
   - Decoupled event systems
   - Example: Microservice event buses

4. **Real-Time Notifications**
   - Stock prices, social media feeds, chat messages
   - Example: Push notifications to mobile devices

5. **Monitoring / Logging**
   - System metrics triggering alerts
   - Example: Server health dashboards

---

## Best Practices

1. ✅ **Use weak references** when observers might be garbage collected
2. ✅ **Avoid cascading updates** - observer A updating subject B which notifies observer C
3. ✅ **Keep update() lightweight** - heavy work should be deferred or async
4. ✅ **Consider order independence** - observers shouldn't depend on notification order
5. ✅ **Provide specific events** when possible (event emitter pattern) instead of generic notify

---

## Anti-Patterns to Avoid

❌ **Don't** create circular dependencies (A observes B, B observes A)
❌ **Don't** forget to detach observers (causes memory leaks)
❌ **Don't** perform heavy computation in update() (blocks the notification chain)
❌ **Don't** rely on notification order (observers should be independent)
❌ **Don't** modify the observer list during notification (causes iteration errors)

---

## Related Patterns

- **Mediator Pattern**: Centralizes communication instead of direct observer relationships
- **Event/Command Pattern**: Encapsulates the notification as an object
- **Chain of Responsibility**: Passes requests along a chain instead of broadcasting to all
- **Strategy Pattern**: Changes behavior, while Observer notifies about state changes

---

## Quick Reference

| Aspect | Observer |
|--------|----------|
| **Intent** | Define a one-to-many dependency so dependents are notified of state changes |
| **Problem** | Multiple objects need to react to changes in another object |
| **Solution** | Subject maintains a list of observers and notifies them |
| **When to use** | Event handling, data binding, notifications, monitoring |
| **Structure** | Subject with observer list, observers implement update() |

---

## Practice Exercise

Try creating your own observer for this scenario:

**Scenario**: A weather station that notifies different displays when measurements change.

```python
class WeatherStation:
    def __init__(self):
        self._observers = []
        self.temperature = 0
        self.humidity = 0

    # TODO: Implement attach, detach, notify

class PhoneDisplay:
    # TODO: Shows temperature on phone

class WebDashboard:
    # TODO: Shows full weather data on web
```

**Solution** can be found in the tutorial files!

---

## Summary

The Observer Pattern is essential for:
- ✅ Building event-driven systems
- ✅ Decoupling components that need to communicate
- ✅ Implementing real-time notifications and updates
- ✅ Following the Open/Closed Principle (add observers without changing the subject)
- ✅ Creating reactive, responsive applications

Start with `observer_01_basic.py` and work your way through the examples!
