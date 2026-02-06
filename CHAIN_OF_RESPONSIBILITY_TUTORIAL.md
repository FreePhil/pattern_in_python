# Chain of Responsibility Pattern Tutorial

## What is the Chain of Responsibility Pattern?

The **Chain of Responsibility Pattern** is a behavioral design pattern that lets you pass requests along a chain of handlers. Each handler decides either to process the request or to pass it to the next handler in the chain.

### Real-World Analogy
Think of a customer support call center. Your call first goes to an automated system. If it can't help, it routes you to a junior agent. If the issue is too complex, it escalates to a senior agent, then to a manager. Each level either handles your issue or passes it along.

---

## When to Use the Chain of Responsibility Pattern?

Use the Chain of Responsibility Pattern when:

1. ✅ More than one object may handle a request, and the handler isn't known in advance
2. ✅ You want to issue a request to one of several objects without specifying the receiver explicitly
3. ✅ The set of handlers should be configured dynamically
4. ✅ You want to decouple senders and receivers of requests

---

## Tutorial Files (Run in Order)

### 1. `chain_of_responsibility_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Simple purchase approval example demonstrating the core concept.

```bash
python chain_of_responsibility_01_basic.py
```

**What you'll learn:**
- Basic chain structure with abstract handler
- How requests flow through the chain
- How handlers decide to process or pass along

---

### 2. `chain_of_responsibility_02_support.py`
**Difficulty:** ⭐⭐ Intermediate

Customer support ticket routing through escalation levels.

```bash
python chain_of_responsibility_02_support.py
```

**What you'll learn:**
- Practical use case (support ticket escalation)
- Tickets with severity levels
- Building a complete support system with the pattern

---

### 3. `chain_of_responsibility_03_middleware.py`
**Difficulty:** ⭐⭐ Intermediate

Web middleware pipeline for HTTP request processing.

```bash
python chain_of_responsibility_03_middleware.py
```

**What you'll learn:**
- How real web frameworks use this pattern
- Logging, authentication, rate limiting middleware
- Pipeline variant where every handler processes the request

---

### 4. `chain_of_responsibility_04_advanced.py`
**Difficulty:** ⭐⭐⭐ Advanced

Comparison of Classic Chain, Pipeline Chain, and Dynamic Chain approaches.

```bash
python chain_of_responsibility_04_advanced.py
```

**What you'll learn:**
- Classic Chain (stop at first match) vs Pipeline (all process)
- Dynamic chains with runtime handler modification
- Functional approach with simple handler functions

---

## Chain of Responsibility Pattern Structure

```
┌──────────────┐
│    Client    │
└──────┬───────┘
       │ sends request
       ▼
┌──────────────┐    next    ┌──────────────┐    next    ┌──────────────┐
│  Handler A   ├───────────►│  Handler B   ├───────────►│  Handler C   │
│  (can_handle │            │  (can_handle │            │  (can_handle │
│   or pass)   │            │   or pass)   │            │   or pass)   │
└──────────────┘            └──────────────┘            └──────────────┘
```

---

## Key Components

### 1. **Handler (Abstract)**
Defines the interface for handling requests and the chain link.

```python
from abc import ABC, abstractmethod

class Handler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        self._next_handler = handler
        return handler  # Enable chaining

    @abstractmethod
    def handle(self, request):
        pass
```

### 2. **Concrete Handler**
Processes the request or passes it to the next handler.

```python
class ConcreteHandler(Handler):
    def handle(self, request):
        if self.can_process(request):
            return self.process(request)
        elif self._next_handler:
            return self._next_handler.handle(request)
        return None
```

### 3. **Client**
Sends requests to the first handler in the chain.

```python
# Build the chain
h1 = HandlerA()
h2 = HandlerB()
h3 = HandlerC()

h1.set_next(h2).set_next(h3)

# Send request to the chain
result = h1.handle(request)
```

---

## Classic Chain vs Pipeline Chain

### Classic Chain ✅
Request **stops** at the first handler that can process it.

```python
def handle(self, request):
    if self.can_handle(request):
        return self.process(request)  # Stop here
    elif self._next:
        return self._next.handle(request)
    return None
```

**Use cases:** Event handling, exception handling, request routing

---

### Pipeline Chain
**Every** handler processes the request and passes it along.

```python
def handle(self, request):
    result = self.process(request)   # Always process
    if self._next:
        return self._next.handle(result)  # Always pass
    return result
```

**Use cases:** Middleware, data transformation, logging

---

## Common Use Cases

1. **Middleware/Request Processing**
   - Authentication, logging, rate limiting
   - Example: Web framework middleware stacks

2. **Event Handling**
   - GUI event propagation (click → button → panel → window)
   - Example: DOM event bubbling in browsers

3. **Approval Workflows**
   - Multi-level approval chains
   - Example: Purchase orders, leave requests

4. **Logging Systems**
   - Multiple log destinations based on severity
   - Example: Console, file, email, Slack notifications

5. **Exception Handling**
   - Try/catch chains in many languages
   - Example: Error recovery strategies

---

## Best Practices

1. ✅ **Keep handlers focused** - each handler should have one responsibility
2. ✅ **Allow chain configuration** - make it easy to reorder or add handlers
3. ✅ **Provide a default handler** - catch-all at the end of the chain
4. ✅ **Return the handler from set_next()** - enables fluent chaining syntax
5. ✅ **Consider both variants** - classic (stop at first) vs pipeline (process all)

---

## Anti-Patterns to Avoid

❌ **Don't** create handlers that are too granular (excessive chain length)
❌ **Don't** forget to handle the case when no handler processes the request
❌ **Don't** create circular chains (handler A → B → C → A)
❌ **Don't** put business logic in the chain wiring - keep it in handlers

---

## Related Patterns

- **Command Pattern**: Encapsulates a request as an object (Chain of Responsibility passes a request along handlers)
- **Decorator Pattern**: Similar chain structure but adds behavior rather than choosing a handler
- **Composite Pattern**: Can work together - child components pass requests to parents
- **Observer Pattern**: Notifies multiple objects vs passing to one handler at a time

---

## Quick Reference

| Aspect | Chain of Responsibility |
|--------|------------------------|
| **Intent** | Avoid coupling sender to receiver by giving multiple objects a chance to handle the request |
| **Problem** | A request needs to be handled, but you don't know which handler should process it |
| **Solution** | Pass the request along a chain of handlers |
| **When to use** | Multi-level processing, middleware, approval workflows |
| **Structure** | Linked list of handler objects |

---

## Practice Exercise

Try creating your own chain for this scenario:

**Scenario**: A discount system that applies different discount levels based on customer loyalty.

```python
# Bronze customers: 5% discount
# Silver customers: 10% discount
# Gold customers: 15% discount
# Platinum customers: 20% discount

class Customer:
    def __init__(self, name, loyalty_points):
        self.name = name
        self.loyalty_points = loyalty_points

# TODO: Create a chain of discount handlers!
# Points: 0-99 = Bronze, 100-499 = Silver,
#          500-999 = Gold, 1000+ = Platinum
```

**Solution** approach can be found in the tutorial files!

---

## Summary

The Chain of Responsibility Pattern is essential for:
- ✅ Decoupling request senders from receivers
- ✅ Building flexible processing pipelines
- ✅ Implementing middleware and filter systems
- ✅ Creating configurable approval workflows
- ✅ Following the Single Responsibility Principle

Start with `chain_of_responsibility_01_basic.py` and work your way through the examples!
