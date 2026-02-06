# Command Pattern Tutorial

## Table of Contents
1. [Introduction](#introduction)
2. [Core Concepts](#core-concepts)
3. [Pattern Structure](#pattern-structure)
4. [Implementation Examples](#implementation-examples)
5. [Advanced Features](#advanced-features)
6. [Command vs Strategy Pattern](#command-vs-strategy-pattern)
7. [Real-World Applications](#real-world-applications)
8. [Best Practices](#best-practices)
9. [Common Pitfalls](#common-pitfalls)
10. [Exercises](#exercises)

---

## Introduction

### What is the Command Pattern?

The Command pattern is a behavioral design pattern that **encapsulates a request as an object**. This encapsulation allows you to:

- **Parameterize** objects with operations
- **Queue** operations for later execution
- **Log** operations for auditing or crash recovery
- **Support undoable** operations
- **Create macro commands** (composite operations)

### Problem It Solves

Imagine you're building a text editor, smart home system, or restaurant POS system. You need to:

1. Execute various operations (edit text, control devices, process orders)
2. Support undo/redo functionality
3. Queue operations for later execution
4. Log operations for audit trails
5. Create complex operations from simpler ones

**Without the Command pattern**, you'd have tight coupling between the invoker (button, menu item) and the receiver (document, device, order system). Each invoker would need to know specific details about receivers.

**With the Command pattern**, invokers work with a common command interface, completely decoupled from receivers.

### Key Benefits

```
┌─────────────────────────────────────────────────────────────┐
│ BENEFITS OF COMMAND PATTERN                                 │
├─────────────────────────────────────────────────────────────┤
│ ✓ Decoupling: Invoker doesn't know about receiver          │
│ ✓ Flexibility: Easy to add new commands                    │
│ ✓ Undo/Redo: Commands can reverse themselves                │
│ ✓ Queuing: Commands can be queued and executed later       │
│ ✓ Logging: Command history provides audit trail            │
│ ✓ Macros: Composite commands for complex operations        │
│ ✓ Testability: Commands can be tested independently        │
└─────────────────────────────────────────────────────────────┘
```

---

## Core Concepts

### Encapsulating Requests as Objects

The fundamental idea is to **turn requests into standalone objects** that contain all information about the request:

```python
# Traditional approach: Direct method call
light.turn_on()

# Command pattern: Request as object
command = LightOnCommand(light)
command.execute()
```

This simple transformation enables powerful capabilities:

```python
# Store commands
commands = [cmd1, cmd2, cmd3]

# Queue commands
queue.add(command)

# Undo commands
command.undo()

# Log commands
logger.log(command)
```

### The Four Key Participants

```
┌──────────────┐         ┌──────────────┐
│   CLIENT     │────────>│   RECEIVER   │
│              │         │  (Light)     │
└──────────────┘         └──────────────┘
       │                        ▲
       │ creates                │ acts on
       ▼                        │
┌──────────────┐         ┌──────────────┐
│   COMMAND    │         │              │
│  Interface   │<────────│   INVOKER    │
└──────────────┘         │  (Switch)    │
       ▲                 └──────────────┘
       │ implements
       │
┌──────────────┐
│  CONCRETE    │
│  COMMAND     │
│ (LightOn)    │
└──────────────┘
```

1. **Command Interface**: Declares `execute()` and `undo()` methods
2. **Concrete Command**: Implements command interface, binds receiver to action
3. **Receiver**: Knows how to perform the actual work
4. **Invoker**: Asks command to execute the request
5. **Client**: Creates and configures commands

---

## Pattern Structure

### Basic Structure

```python
from abc import ABC, abstractmethod

# 1. COMMAND INTERFACE
class Command(ABC):
    @abstractmethod
    def execute(self):
        """Execute the command."""
        pass

    @abstractmethod
    def undo(self):
        """Undo the command."""
        pass

# 2. RECEIVER
class Receiver:
    def action(self):
        """Perform the actual work."""
        print("Receiver: Performing action")

# 3. CONCRETE COMMAND
class ConcreteCommand(Command):
    def __init__(self, receiver: Receiver):
        self.receiver = receiver

    def execute(self):
        self.receiver.action()

    def undo(self):
        # Reverse the action
        pass

# 4. INVOKER
class Invoker:
    def __init__(self):
        self.command = None

    def set_command(self, command: Command):
        self.command = command

    def execute_command(self):
        self.command.execute()

# 5. CLIENT CODE
receiver = Receiver()
command = ConcreteCommand(receiver)
invoker = Invoker()
invoker.set_command(command)
invoker.execute_command()
```

### With Command History

```python
class InvokerWithHistory:
    def __init__(self):
        self.history: List[Command] = []
        self.current_position = -1

    def execute_command(self, command: Command):
        # Clear redo stack if in middle of history
        if self.current_position < len(self.history) - 1:
            self.history = self.history[:self.current_position + 1]

        command.execute()
        self.history.append(command)
        self.current_position += 1

    def undo(self):
        if self.current_position >= 0:
            self.history[self.current_position].undo()
            self.current_position -= 1

    def redo(self):
        if self.current_position < len(self.history) - 1:
            self.current_position += 1
            self.history[self.current_position].execute()
```

---

## Implementation Examples

### Example 1: Light Switch (command_01_basic.py)

**Demonstrates**: Basic command structure, undo support, null object pattern

```python
# Run: python command_01_basic.py
```

**Key Takeaways**:
- Simple on/off commands
- Undo reverses the last action
- NoCommand prevents null checks (Null Object Pattern)
- Invoker (Switch) is completely decoupled from receiver (Light)

### Example 2: Text Editor (command_02_editor.py)

**Demonstrates**: Multiple command types, command history, undo/redo, macro commands

```python
# Run: python command_02_editor.py
```

**Key Takeaways**:
- Commands store state for undo (DeleteCommand stores deleted text)
- History stack enables full undo/redo
- MacroCommand groups multiple operations
- Complex document operations remain organized

### Example 3: Remote Control (command_03_remote.py)

**Demonstrates**: Multiple receivers, slot programming, state restoration, command queue

```python
# Run: python command_03_remote.py
```

**Key Takeaways**:
- One remote controls multiple device types
- Fan commands store previous speed for proper undo
- Macro commands create "scenes" (Party Mode)
- Command queue enables automation

---

## Advanced Features

### 1. State Restoration

Commands should store enough state to properly undo themselves:

```python
class CeilingFanHighCommand(Command):
    def __init__(self, fan: CeilingFan):
        self.fan = fan
        self.prev_speed = None  # Store previous state

    def execute(self):
        self.prev_speed = self.fan.get_speed()  # Save state
        self.fan.high()

    def undo(self):
        # Restore previous state, not just toggle
        if self.prev_speed == Speed.HIGH:
            self.fan.high()
        elif self.prev_speed == Speed.MEDIUM:
            self.fan.medium()
        elif self.prev_speed == Speed.LOW:
            self.fan.low()
        else:
            self.fan.off()
```

**Why this matters**: Simple toggle-based undo fails when:
- Multiple commands affect the same object
- State has more than two values
- Order of operations matters

### 2. Macro Commands (Composite Commands)

Group multiple commands to execute as a single unit:

```python
class MacroCommand(Command):
    def __init__(self, commands: List[Command], name: str = "Macro"):
        self.commands = commands
        self.name = name

    def execute(self):
        print(f"Executing {self.name}")
        for command in self.commands:
            command.execute()

    def undo(self):
        print(f"Undoing {self.name}")
        # Undo in REVERSE order
        for command in reversed(self.commands):
            command.undo()
```

**Use cases**:
- Party Mode: Lights on, music on, AC to 72°F
- Format Document: Select all, apply font, adjust spacing
- Order Meal: Burger, fries, drink together

### 3. Command Queue

Queue commands for delayed or scheduled execution:

```python
class CommandQueue:
    def __init__(self):
        self.queue: List[tuple] = []

    def add_command(self, command: Command, delay: float = 0):
        """Add command with optional delay."""
        self.queue.append((command, delay))

    def execute_all(self):
        """Execute all queued commands."""
        for command, delay in self.queue:
            if delay > 0:
                time.sleep(delay)
            command.execute()
        self.queue.clear()
```

**Use cases**:
- Home automation: Morning routine (lights, coffee maker, thermostat)
- Task scheduling: Batch operations at off-peak hours
- Animation: Sequence of timed actions

### 4. Command Logging and Persistence

Save commands for crash recovery or replay:

```python
class CommandLogger:
    def __init__(self, log_file: str):
        self.log_file = log_file

    def log_command(self, command: Command):
        """Log command to file."""
        with open(self.log_file, 'a') as f:
            f.write(f"{command.__class__.__name__}\n")

    def replay_commands(self) -> List[Command]:
        """Load and replay logged commands."""
        commands = []
        with open(self.log_file, 'r') as f:
            for line in f:
                # Recreate command from log
                command = self.deserialize_command(line.strip())
                commands.append(command)
        return commands
```

**Use cases**:
- Database transactions: Replay command log after crash
- Audit trails: Who did what and when
- Testing: Record user session, replay for testing

### 5. Transaction Support

Wrap multiple commands with commit/rollback:

```python
class Transaction:
    def __init__(self):
        self.commands: List[Command] = []
        self.committed = False

    def add_command(self, command: Command):
        """Add command to transaction."""
        if not self.committed:
            self.commands.append(command)

    def commit(self):
        """Execute all commands atomically."""
        try:
            for command in self.commands:
                command.execute()
            self.committed = True
        except Exception as e:
            # Rollback on error
            self.rollback()
            raise e

    def rollback(self):
        """Undo all executed commands."""
        for command in reversed(self.commands):
            command.undo()
```

---

## Command vs Strategy Pattern

Both patterns encapsulate algorithms, but serve different purposes:

### Key Differences

| Aspect | Command | Strategy |
|--------|---------|----------|
| **Purpose** | Encapsulate requests/actions | Encapsulate algorithms |
| **Focus** | What to do + when to do it | How to do it |
| **Undo Support** | Yes (stores state) | No |
| **History** | Maintains command history | No history |
| **Receiver** | Commands act on receivers | Strategies are self-contained |
| **Usage** | User actions, operations | Algorithm selection |

### Visual Comparison

```
COMMAND PATTERN
===============
Button Click ──> SaveCommand ──> Document.save()
     │               │
     └─── Can undo   └─── Acts on receiver
     └─── Can queue
     └─── Can log

STRATEGY PATTERN
================
Context ──> SortStrategy ──> algorithm.sort()
    │           │
    └─── Chooses strategy  └─── Self-contained algorithm
```

### When to Use Each

**Use Command when**:
- Need to parameterize objects with operations
- Want to queue, log, or schedule operations
- Need undo/redo functionality
- Building transaction systems
- Creating macro operations

**Use Strategy when**:
- Need to switch algorithms at runtime
- Have multiple ways to perform same operation
- Want to avoid conditional statements for algorithm selection
- Algorithms are self-contained (no receiver needed)

### Example Comparison

```python
# COMMAND: User actions on a document
save_command = SaveCommand(document)
save_command.execute()  # Can undo, log, queue
save_command.undo()

# STRATEGY: Choose sorting algorithm
sorter = DataSorter(QuickSortStrategy())
sorter.sort(data)  # Just sorts, no undo
sorter.set_strategy(MergeSortStrategy())
sorter.sort(data)  # Different algorithm
```

### Can They Work Together?

Yes! Commands can use strategies:

```python
class ExportCommand(Command):
    def __init__(self, document: Document, export_strategy: ExportStrategy):
        self.document = document
        self.export_strategy = export_strategy

    def execute(self):
        # Command pattern for undo/redo/logging
        # Strategy pattern for algorithm choice
        self.export_strategy.export(self.document)
```

---

## Real-World Applications

### 1. GUI Applications

**Text Editors**: Word, VS Code, Notepad++
- Every edit operation is a command
- Undo/redo stack is command history
- Macros record and replay commands

**Graphics Editors**: Photoshop, GIMP, Figma
- Draw, transform, filter operations as commands
- Layer operations
- Non-destructive editing

### 2. Home Automation

**Smart Home Systems**: Alexa, Google Home, HomeKit
- Device control commands (lights, thermostats, locks)
- Scenes as macro commands (Movie Mode, Goodnight)
- Scheduled automation (command queue)
- Voice command history

### 3. Database Systems

**Transaction Management**
- SQL statements as commands
- BEGIN TRANSACTION, COMMIT, ROLLBACK
- Query history and audit logs
- Database migration tools (up/down commands)

### 4. Game Development

**Action Systems**
- Player actions (move, attack, use item)
- Undo/redo for puzzle games
- Replay systems (watch replays)
- AI decision making

### 5. Enterprise Systems

**Workflow Management**
- Task automation
- Approval workflows
- Scheduled jobs
- Event sourcing architecture

### 6. Testing and DevOps

**Test Automation**
- UI test commands
- API test scenarios
- Load test scripts

**Infrastructure as Code**
- Deployment commands
- Configuration management
- Rollback capabilities

---

## Best Practices

### 1. Keep Commands Small and Focused

```python
# GOOD: Single responsibility
class SaveDocumentCommand(Command):
    def execute(self):
        self.document.save()

# BAD: Too many responsibilities
class SaveAndFormatAndPrintCommand(Command):
    def execute(self):
        self.document.format()
        self.document.save()
        self.document.print()
```

**Instead, use macro commands** for complex operations:

```python
save_and_print = MacroCommand([
    FormatCommand(doc),
    SaveCommand(doc),
    PrintCommand(doc)
])
```

### 2. Store Necessary State for Undo

```python
class DeleteCommand(Command):
    def __init__(self, document: Document, position: int, length: int):
        self.document = document
        self.position = position
        self.length = length
        self.deleted_text = ""  # Store for undo

    def execute(self):
        # Save what we're deleting
        self.deleted_text = self.document.get_text(self.position, self.length)
        self.document.delete(self.position, self.length)

    def undo(self):
        # Restore saved state
        self.document.insert(self.position, self.deleted_text)
```

### 3. Use Null Object Pattern

```python
class NoCommand(Command):
    """Does nothing - prevents null checks."""
    def execute(self):
        pass

    def undo(self):
        pass

# Usage
class Invoker:
    def __init__(self):
        self.command = NoCommand()  # No null checks needed!

    def execute(self):
        self.command.execute()  # Always safe to call
```

### 4. Consider Command Description

```python
class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

    def get_description(self) -> str:
        """Useful for UI, logging, debugging."""
        return self.__class__.__name__

# Usage: Display in undo menu
for command in history:
    print(f"Undo: {command.get_description()}")
```

### 5. Handle Command Failure

```python
class RobustCommand(Command):
    def execute(self):
        try:
            self.receiver.action()
            self.success = True
        except Exception as e:
            self.success = False
            self.error = e
            raise

    def undo(self):
        if self.success:
            # Only undo if execute succeeded
            self.receiver.undo_action()
```

### 6. Clear Redo Stack on New Command

```python
def execute_command(self, command: Command):
    # If we're in the middle of history, discard redo
    if self.current_position < len(self.history) - 1:
        self.history = self.history[:self.current_position + 1]

    command.execute()
    self.history.append(command)
    self.current_position += 1
```

---

## Common Pitfalls

### 1. Forgetting to Store State for Undo

```python
# WRONG: Can't restore original value
class IncrementCommand(Command):
    def __init__(self, counter: Counter):
        self.counter = counter

    def execute(self):
        self.counter.increment()

    def undo(self):
        self.counter.decrement()  # Assumes +1/-1, breaks if increment changes

# RIGHT: Store actual state
class IncrementCommand(Command):
    def __init__(self, counter: Counter, amount: int):
        self.counter = counter
        self.amount = amount
        self.prev_value = None

    def execute(self):
        self.prev_value = self.counter.get_value()
        self.counter.increment(self.amount)

    def undo(self):
        self.counter.set_value(self.prev_value)
```

### 2. Command Side Effects

```python
# PROBLEMATIC: File deletion can't be undone
class DeleteFileCommand(Command):
    def execute(self):
        os.remove(self.file_path)  # GONE FOREVER!

    def undo(self):
        # Can't restore deleted file!
        pass

# BETTER: Move to trash first
class DeleteFileCommand(Command):
    def execute(self):
        self.backup_path = trash.move(self.file_path)

    def undo(self):
        trash.restore(self.backup_path, self.file_path)
```

### 3. Not Handling Macro Command Failures

```python
class ImprovedMacroCommand(Command):
    def execute(self):
        self.executed_commands = []
        try:
            for command in self.commands:
                command.execute()
                self.executed_commands.append(command)
        except Exception as e:
            # Auto-rollback on failure
            for cmd in reversed(self.executed_commands):
                cmd.undo()
            raise e
```

### 4. Memory Leaks from Large History

```python
class BoundedHistory:
    def __init__(self, max_size: int = 100):
        self.history = []
        self.max_size = max_size

    def add_command(self, command: Command):
        self.history.append(command)
        # Keep only last N commands
        if len(self.history) > self.max_size:
            self.history.pop(0)
```

### 5. Confusing Command with Strategy

```python
# This is Strategy, not Command (no receiver, no undo)
class SortCommand:  # MISLEADING NAME
    def execute(self, data):
        return sorted(data)

# True Command pattern
class SortCommand(Command):
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
        self.prev_order = None

    def execute(self):
        self.prev_order = self.data_manager.get_data().copy()
        self.data_manager.sort()

    def undo(self):
        self.data_manager.set_data(self.prev_order)
```

---

## Exercises

### Exercise 1: Restaurant Order System (command_05_exercise.py)

**Objective**: Build a complete POS system with:
- Order creation and modification
- Kitchen order queue
- Undo/redo for order changes
- Macro commands for meal combos

```bash
python command_05_exercise.py
```

Follow the TODO comments to implement:
1. Menu item commands (Burger, Pizza, Salad, Drink)
2. Complete order command (macro)
3. Waiter class with undo/redo
4. Kitchen queue system

### Exercise 2: Drawing Application (Bonus)

**Challenge**: Create a simple drawing app with:
- Commands: DrawLine, DrawCircle, DrawRectangle
- Undo/redo for drawing operations
- Clear canvas command
- Save/load drawing history

**Hints**:
```python
class DrawCommand(Command):
    def __init__(self, canvas: Canvas, shape: Shape):
        self.canvas = canvas
        self.shape = shape

    def execute(self):
        self.canvas.add_shape(self.shape)

    def undo(self):
        self.canvas.remove_shape(self.shape)
```

### Exercise 3: Calculator with History (Bonus)

**Challenge**: Build a calculator that:
- Supports +, -, *, / operations
- Maintains operation history
- Supports undo/redo
- Shows calculation history

**Hints**:
```python
class AddCommand(Command):
    def __init__(self, calculator: Calculator, value: float):
        self.calculator = calculator
        self.value = value
        self.prev_result = None

    def execute(self):
        self.prev_result = self.calculator.get_result()
        self.calculator.add(self.value)

    def undo(self):
        self.calculator.set_result(self.prev_result)
```

---

## Summary

### Key Takeaways

1. **Encapsulation**: Commands encapsulate requests as objects
2. **Decoupling**: Invoker and receiver are completely decoupled
3. **Undo/Redo**: Commands store state for reversal
4. **History**: Command stack enables unlimited undo/redo
5. **Macros**: Composite commands for complex operations
6. **Queuing**: Commands can be scheduled for later execution
7. **Logging**: Command history provides audit trail

### When to Use Command Pattern

Use Command pattern when you need to:
- ✓ Support undo/redo operations
- ✓ Queue or schedule operations
- ✓ Log or audit operations
- ✓ Build transaction systems
- ✓ Create macro/composite operations
- ✓ Decouple sender from receiver
- ✓ Parameterize objects with operations

### Related Patterns

- **Memento**: Works with Command for undo (stores object state)
- **Composite**: Macro commands use Composite pattern
- **Chain of Responsibility**: Can be used with Command for request handling
- **Strategy**: Similar structure, different intent

---

## Further Reading

### Books
- "Design Patterns" by Gang of Four (original source)
- "Head First Design Patterns" by Freeman & Freeman (great examples)
- "Refactoring to Patterns" by Joshua Kerievsky

### Online Resources
- [Refactoring.Guru - Command Pattern](https://refactoring.guru/design-patterns/command)
- [SourceMaking - Command Pattern](https://sourcemaking.com/design_patterns/command)

### Practice Projects
1. **Text Editor**: Full-featured with undo/redo
2. **Home Automation System**: Control multiple devices
3. **Game Engine**: Player actions and replay system
4. **Workflow Engine**: Task automation with rollback
5. **Drawing Application**: Graphics commands with history

---

## Appendix: Complete Example

See the example files for complete, runnable implementations:

- `command_01_basic.py` - Light switch basics
- `command_02_editor.py` - Text editor with history
- `command_03_remote.py` - Universal remote control
- `command_05_exercise.py` - Restaurant order system (exercise)

Run any example:
```bash
python command_01_basic.py
python command_02_editor.py
python command_03_remote.py
```

---

**Happy Coding!**

*Remember: The Command pattern turns requests into objects, enabling powerful capabilities like undo/redo, queuing, logging, and macros. Master this pattern, and you'll write more flexible, maintainable code.*
