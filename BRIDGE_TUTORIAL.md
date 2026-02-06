# Bridge Pattern Tutorial

## What is the Bridge Pattern?

The **Bridge Pattern** is a structural design pattern that separates **abstraction** from **implementation**, allowing both to vary independently. It uses composition over inheritance to achieve flexibility.

### Real-World Analogy
Think of a universal remote control (abstraction) that can control different devices (implementation). You can create new types of remotes OR new types of devices without affecting each other.

---

## When to Use the Bridge Pattern?

Use the Bridge Pattern when:

1. ✅ You want to avoid a permanent binding between abstraction and implementation
2. ✅ Both abstraction and implementation should be extensible by subclassing
3. ✅ You want to avoid class explosion (N abstractions × M implementations = N+M classes instead of N×M)
4. ✅ You want to hide implementation details from clients
5. ✅ You need to switch implementations at runtime
6. ✅ Changes in implementation should not affect clients

---

## Bridge vs Adapter: Key Difference

| Aspect | Adapter | Bridge |
|--------|---------|--------|
| **Intent** | Make incompatible interfaces work together | Separate abstraction from implementation |
| **When** | AFTER classes exist (retrofit) | DURING design (planned) |
| **Problem** | Incompatibility | Class explosion, flexibility |
| **Structure** | Single adapter wraps adaptee | Two hierarchies connected |

**Memory Trick:**
- **Adapter** = Retrofit 🔧 (fix existing incompatibility)
- **Bridge** = Blueprint 📐 (plan for future flexibility)

---

## Tutorial Files (Run in Order)

### 1. `bridge_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Remote control and devices example demonstrating the core concept.

```bash
python bridge_01_basic.py
```

**What you'll learn:**
- Basic bridge structure
- Abstraction vs Implementation hierarchies
- How both can vary independently

---

### 2. `bridge_02_messaging.py`
**Difficulty:** ⭐⭐ Intermediate

Real-world messaging system with different message types and senders.

```bash
python bridge_02_messaging.py
```

**What you'll learn:**
- Practical use case (Email, SMS, Push, Slack)
- How bridge prevents class explosion
- Runtime flexibility

---

### 3. `bridge_03_shapes.py`
**Difficulty:** ⭐⭐ Intermediate

Shape rendering with different renderers (Vector, Raster, ASCII, 3D).

```bash
python bridge_03_shapes.py
```

**What you'll learn:**
- Classic shape/renderer example
- Switching renderers at runtime
- Clear separation of concerns

---

### 4. `bridge_04_comparison.py`
**Difficulty:** ⭐⭐⭐ Advanced

Direct comparison of Bridge vs Adapter patterns.

```bash
python bridge_04_comparison.py
```

**What you'll learn:**
- When to use Bridge vs Adapter
- Side-by-side comparison
- Decision-making guidelines

---

### 5. `bridge_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build a notification system with multiple notification types and platforms.

```bash
python bridge_05_exercise.py
```

**What you'll learn:**
- Hands-on implementation
- Solution included with explanations
- Real-world application

---

## Bridge Pattern Structure

```
ABSTRACTION HIERARCHY          IMPLEMENTATION HIERARCHY
        │                              │
        │                              │
   ┌────▼────┐                    ┌────▼─────┐
   │Abstrac- │◆────Bridge────────▶│Implemen- │
   │tion     │   (composition)    │tation    │
   └────┬────┘                    └────┬─────┘
        │                              │
        │                              │
   ┌────▼────────┐              ┌──────▼───────┐
   │Refined      │              │Concrete      │
   │Abstraction  │              │Implementation│
   └─────────────┘              └──────────────┘

The two hierarchies can evolve independently!
```

---

## Key Components

### 1. **Implementation Interface**
Defines HOW things are done (the implementation details).

```python
class MessageSender:
    def send(self, recipient, content):
        pass
```

### 2. **Concrete Implementations**
Different ways to do the same thing.

```python
class EmailSender(MessageSender):
    def send(self, recipient, content):
        # Send via SMTP
        pass

class SMSSender(MessageSender):
    def send(self, recipient, content):
        # Send via Twilio
        pass
```

### 3. **Abstraction**
Defines WHAT operations are available (high-level logic).

```python
class Message:
    def __init__(self, sender):
        self.sender = sender  # Bridge!

    def send(self, recipient, content):
        pass
```

### 4. **Refined Abstractions**
Different variations of the abstraction.

```python
class UrgentMessage(Message):
    def send(self, recipient, content):
        return self.sender.send(recipient, "[URGENT] " + content)

class EncryptedMessage(Message):
    def send(self, recipient, content):
        encrypted = encrypt(content)
        return self.sender.send(recipient, encrypted)
```

---

## Class Explosion Problem

### Without Bridge Pattern

If you have:
- 3 message types (Urgent, Encrypted, Marketing)
- 3 senders (Email, SMS, Push)

You need: **3 × 3 = 9 classes**

```
UrgentEmailMessage
UrgentSMSMessage
UrgentPushMessage
EncryptedEmailMessage
EncryptedSMSMessage
EncryptedPushMessage
MarketingEmailMessage
MarketingSMSMessage
MarketingPushMessage
```

### With Bridge Pattern

You need: **3 + 3 = 6 classes**

```
Message Types:        Senders:
- UrgentMessage       - EmailSender
- EncryptedMessage    - SMSSender
- MarketingMessage    - PushSender
```

**Benefit:** Add 1 new message type = +1 class (not +3)
**Benefit:** Add 1 new sender = +1 class (not +3)

---

## Common Use Cases

### 1. **GUI Frameworks**
- **Abstraction:** Window, Button, Menu
- **Implementation:** Windows API, macOS API, Linux X11

### 2. **Device Drivers**
- **Abstraction:** Device operations (open, close, read, write)
- **Implementation:** Platform-specific drivers

### 3. **Persistence Layers**
- **Abstraction:** Repository, Entity
- **Implementation:** SQL, NoSQL, File System

### 4. **Remote Controls**
- **Abstraction:** BasicRemote, AdvancedRemote
- **Implementation:** TV, Radio, DVD Player

### 5. **Messaging Systems**
- **Abstraction:** Message types
- **Implementation:** Delivery channels

---

## Best Practices

1. ✅ **Design upfront** - Bridge is a design decision, not a retrofit
2. ✅ **Use composition** - Implementation is a field in abstraction
3. ✅ **Keep hierarchies independent** - Changes in one shouldn't affect the other
4. ✅ **Name clearly** - Use descriptive names for both hierarchies
5. ✅ **Prefer interfaces** - Implementation should be an interface/abstract class

---

## Anti-Patterns to Avoid

❌ **Don't** use Bridge when Adapter is more appropriate (retrofitting)
❌ **Don't** create Bridge for only one implementation (YAGNI)
❌ **Don't** mix abstraction and implementation logic
❌ **Don't** make implementation public (it should be hidden)
❌ **Don't** use when you won't have multiple implementations

---

## Bridge Pattern Benefits

### ✅ Decoupling
Abstraction and implementation can vary independently.

### ✅ Extensibility
Easy to add new abstractions or implementations.

### ✅ Prevents Class Explosion
N+M classes instead of N×M classes.

### ✅ Runtime Binding
Can switch implementation at runtime.

### ✅ Single Responsibility
Abstraction handles high-level logic; implementation handles low-level details.

### ✅ Open/Closed Principle
Open for extension, closed for modification.

---

## Related Patterns

### **Adapter Pattern**
- Makes incompatible interfaces work together
- Usually applied after design
- Bridge is planned, Adapter is retrofitted

### **Strategy Pattern**
- Similar structure (composition)
- Strategy focuses on algorithms
- Bridge focuses on abstraction/implementation separation

### **Abstract Factory**
- Can create implementation objects for Bridge
- Often used together

### **State Pattern**
- Can use Bridge to separate state from context
- States can be implementations

---

## Quick Reference

| Aspect | Bridge |
|--------|--------|
| **Intent** | Decouple abstraction from implementation |
| **Problem** | Class explosion, tight coupling |
| **Solution** | Two hierarchies connected by composition |
| **When to use** | Multiple dimensions of variation |
| **Structure** | Abstraction HAS-A implementation |
| **Key benefit** | Independent variation |

---

## Practice Exercise Solution Tips

When working on `bridge_05_exercise.py`, remember:

1. **Identify the two dimensions:**
   - What varies? (Notification types)
   - How it's done? (Platforms)

2. **Create two hierarchies:**
   - Abstraction: Notification and its subtypes
   - Implementation: NotificationPlatform and its subtypes

3. **Connect with composition:**
   - Notification class has a platform field
   - Pass platform via constructor

4. **Make them independent:**
   - Add new platforms without changing notifications
   - Add new notifications without changing platforms

---

## Real-World Example: Cross-Platform GUI

```python
# Implementation (Platform)
class Renderer:
    def draw_button(self): pass

class WindowsRenderer(Renderer):
    def draw_button(self):
        return "Win32 Button"

class MacRenderer(Renderer):
    def draw_button(self):
        return "Cocoa Button"

# Abstraction (Widget)
class Button:
    def __init__(self, renderer):
        self.renderer = renderer

    def draw(self):
        return self.renderer.draw_button()

# Usage
win_button = Button(WindowsRenderer())
mac_button = Button(MacRenderer())
```

---

## Summary

The Bridge Pattern is essential for:
- ✅ Designing flexible, extensible systems
- ✅ Avoiding class explosion
- ✅ Separating interface from implementation
- ✅ Supporting multiple platforms/implementations
- ✅ Following SOLID principles

**Remember:** Bridge is about **planned separation**, not retrofitting!

Start with `bridge_01_basic.py` and work your way through the examples!
