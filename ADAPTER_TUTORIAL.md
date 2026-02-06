# Adapter Pattern Tutorial

## What is the Adapter Pattern?

The **Adapter Pattern** is a structural design pattern that allows objects with incompatible interfaces to collaborate. It acts as a bridge between two incompatible interfaces.

### Real-World Analogy
Think of a power adapter that allows a US plug (120V) to work in a European socket (230V). The adapter converts one interface to another.

---

## When to Use the Adapter Pattern?

Use the Adapter Pattern when:

1. ✅ You want to use an existing class, but its interface doesn't match what you need
2. ✅ You want to create a reusable class that works with unrelated classes
3. ✅ You need to use several existing subclasses, but it's impractical to adapt their interface by subclassing each one
4. ✅ You're integrating third-party libraries with incompatible interfaces

---

## Tutorial Files (Run in Order)

### 1. `adapter_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Simple power socket example demonstrating the core concept.

```bash
python adapter_01_basic.py
```

**What you'll learn:**
- Basic adapter structure
- How adapters bridge incompatible interfaces
- The problem adapters solve

---

### 2. `adapter_02_payment.py`
**Difficulty:** ⭐⭐ Intermediate

Real-world payment processing example with multiple providers.

```bash
python adapter_02_payment.py
```

**What you'll learn:**
- Practical use case (PayPal, Stripe, Square integration)
- How adapters enable swappable implementations
- Working with third-party APIs

---

### 3. `adapter_03_logger.py`
**Difficulty:** ⭐⭐ Intermediate

Adapting various output mechanisms to work with a logger.

```bash
python adapter_03_logger.py
```

**What you'll learn:**
- File-like interface adaptation
- Socket, queue, and printer adapters
- How Python's duck typing works with adapters

---

### 4. `adapter_04_class_adapter.py`
**Difficulty:** ⭐⭐⭐ Advanced

Comparison of Object Adapter vs Class Adapter approaches.

```bash
python adapter_04_class_adapter.py
```

**What you'll learn:**
- Object Adapter (Composition) - HAS-A relationship
- Class Adapter (Inheritance) - IS-A relationship
- When to use each approach

---

## Adapter Pattern Structure

```
┌──────────────┐
│    Client    │
└──────┬───────┘
       │ uses
       ▼
┌──────────────┐         ┌──────────────┐
│    Target    │         │   Adaptee    │
│  Interface   │         │  (Existing)  │
└──────▲───────┘         └──────────────┘
       │                        ▲
       │ implements             │ wraps
       │                        │
┌──────┴───────┐         ┌──────┴───────┐
│   Adapter    ├─────────┤   Adaptee    │
│              │  has-a  │   Instance   │
└──────────────┘         └──────────────┘
```

---

## Key Components

### 1. **Target Interface**
The interface that the client expects and uses.

```python
class PaymentProcessor:
    def process_payment(self, amount, email):
        pass
```

### 2. **Adaptee**
The existing class with an incompatible interface.

```python
class PayPalAPI:
    def send_payment(self, email, dollars):
        # Different method name and parameter order!
        pass
```

### 3. **Adapter**
Converts the Adaptee's interface to the Target interface.

```python
class PayPalAdapter(PaymentProcessor):
    def __init__(self):
        self.paypal = PayPalAPI()

    def process_payment(self, amount, email):
        # Adapt the interface
        return self.paypal.send_payment(email, amount)
```

### 4. **Client**
Uses the Target interface, unaware of the Adapter.

```python
cart = ShoppingCart(PayPalAdapter())  # Works!
cart = ShoppingCart(StripeAdapter())  # Also works!
```

---

## Object Adapter vs Class Adapter

### Object Adapter (Recommended) ✅
Uses **composition** (HAS-A relationship)

```python
class Adapter(Target):
    def __init__(self, adaptee):
        self.adaptee = adaptee  # Composition

    def request(self):
        return self.adaptee.specific_request()
```

**Advantages:**
- More flexible
- Can adapt multiple objects
- Loose coupling
- Can adapt at runtime

---

### Class Adapter
Uses **inheritance** (IS-A relationship)

```python
class Adapter(Adaptee, Target):
    def request(self):
        return self.specific_request()
```

**Advantages:**
- Simpler code
- Can override adaptee methods

**Disadvantages:**
- Less flexible
- Tight coupling
- Can only adapt one class

---

## Common Use Cases

1. **Third-Party Library Integration**
   - Adapting external APIs to your interface
   - Example: Payment gateways, shipping providers

2. **Legacy Code Integration**
   - Making old code work with new systems
   - Example: Wrapping legacy database classes

3. **Interface Standardization**
   - Creating a uniform interface for different implementations
   - Example: Different logging mechanisms (file, socket, syslog)

4. **Testing**
   - Creating test doubles and mocks
   - Example: Adapting a real API to a test interface

---

## Best Practices

1. ✅ **Prefer Object Adapter** (composition) over Class Adapter (inheritance)
2. ✅ **Keep adapters simple** - they should only translate interfaces
3. ✅ **Name clearly** - use "Adapter" suffix (e.g., `PayPalAdapter`)
4. ✅ **One responsibility** - each adapter should adapt one class
5. ✅ **Don't add business logic** - adapters should only adapt, not transform data

---

## Anti-Patterns to Avoid

❌ **Don't** put business logic in adapters
❌ **Don't** create adapters for classes you control (just change the class)
❌ **Don't** over-use adapters (sometimes refactoring is better)
❌ **Don't** create "god adapters" that adapt multiple unrelated classes

---

## Related Patterns

- **Facade Pattern**: Simplifies a complex subsystem (different intent)
- **Decorator Pattern**: Adds behavior, maintains same interface
- **Proxy Pattern**: Same interface, controls access
- **Bridge Pattern**: Separates abstraction from implementation

---

## Quick Reference

| Aspect | Adapter |
|--------|---------|
| **Intent** | Convert interface of a class into another interface |
| **Problem** | Incompatible interfaces |
| **Solution** | Wrap the incompatible class |
| **When to use** | Integrating existing code with new systems |
| **Structure** | Wrapper around adaptee |

---

## Practice Exercise

Try creating your own adapter for this scenario:

**Scenario**: You have an old `TemperatureSensor` class that returns temperature in Fahrenheit, but your new smart home system expects temperature in Celsius.

```python
# Old class (Adaptee)
class TemperatureSensor:
    def get_fahrenheit(self):
        return 72.0

# Target Interface
class CelsiusSensor:
    def get_celsius(self):
        pass

# TODO: Create an adapter!
```

**Solution** can be found in your logger.py and adapter.py examples!

---

## Summary

The Adapter Pattern is essential for:
- ✅ Integrating third-party libraries
- ✅ Working with legacy code
- ✅ Creating flexible, maintainable systems
- ✅ Following the Open/Closed Principle

Start with `adapter_01_basic.py` and work your way through the examples!
