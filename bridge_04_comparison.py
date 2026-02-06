"""
BRIDGE PATTERN vs ADAPTER PATTERN - Understanding the Difference

Both are structural patterns, but they have DIFFERENT INTENTS:

ADAPTER: Makes incompatible interfaces work together (AFTER design)
BRIDGE: Separates abstraction from implementation (DURING design)

This file demonstrates both patterns side-by-side.
"""

print("="*70)
print("PART 1: ADAPTER PATTERN - Retrofitting Compatibility")
print("="*70)

# ADAPTER SCENARIO: You have existing classes with incompatible interfaces
# and need to make them work together.

class OldPrinter:
    """Existing class we can't modify"""
    def print_text(self, text):
        return f"[Old Printer] Printing: {text}"


class ModernLogger:
    """Our new interface that expects write() method"""
    def log(self, writer, message):
        # Expects writer to have write() method
        return writer.write(message)


# ADAPTER: Makes OldPrinter compatible with ModernLogger
class PrinterAdapter:
    """Adapts OldPrinter to work like a writer"""
    def __init__(self, printer):
        self.printer = printer

    def write(self, message):
        # Adapt print_text() to write()
        return self.printer.print_text(message)


# Using the Adapter
print("\nAdapter Pattern in Action:")
print("-" * 70)

old_printer = OldPrinter()
adapter = PrinterAdapter(old_printer)
logger = ModernLogger()

result = logger.log(adapter, "Hello via Adapter!")
print(result)

print("\n✓ Adapter made OldPrinter (print_text) work with ModernLogger (write)")
print("✓ Created AFTER the classes existed to fix incompatibility")

print("\n" + "="*70)
print("PART 2: BRIDGE PATTERN - Planned Separation")
print("="*70)

# BRIDGE SCENARIO: You design from the start to keep abstraction
# and implementation separate.

# Implementation hierarchy
class OutputDevice:
    """Implementation interface - HOW to output"""
    def output(self, message):
        raise NotImplementedError()


class Console(OutputDevice):
    """Concrete implementation"""
    def output(self, message):
        return f"[Console] {message}"


class FileWriter(OutputDevice):
    """Concrete implementation"""
    def output(self, message):
        return f"[File] Writing to disk: {message}"


class NetworkSender(OutputDevice):
    """Concrete implementation"""
    def output(self, message):
        return f"[Network] Sending over socket: {message}"


# Abstraction hierarchy
class LoggerBase:
    """Abstraction - WHAT kind of logging"""
    def __init__(self, device):
        self.device = device  # Bridge!

    def log(self, message):
        raise NotImplementedError()


class InfoLogger(LoggerBase):
    """Refined abstraction"""
    def log(self, message):
        return self.device.output(f"[INFO] {message}")


class ErrorLogger(LoggerBase):
    """Refined abstraction"""
    def log(self, message):
        return self.device.output(f"[ERROR] {message}")


# Using the Bridge
print("\nBridge Pattern in Action:")
print("-" * 70)

# Mix and match any logger type with any device
info_console = InfoLogger(Console())
error_file = ErrorLogger(FileWriter())
error_network = ErrorLogger(NetworkSender())

print(info_console.log("Application started"))
print(error_file.log("Database connection failed"))
print(error_network.log("Critical system failure"))

print("\n✓ Bridge designed from the start to separate concerns")
print("✓ Logger types and output devices can vary independently")

print("\n" + "="*70)
print("KEY DIFFERENCES SUMMARY")
print("="*70)

print("""
┌─────────────────┬──────────────────────────┬──────────────────────────┐
│     Aspect      │         ADAPTER          │          BRIDGE          │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Intent          │ Make incompatible        │ Separate abstraction     │
│                 │ interfaces work together │ from implementation      │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ When designed   │ AFTER classes exist      │ BEFORE/DURING design     │
│                 │ (Retrofit)               │ (Planned)                │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Problem solved  │ Incompatibility          │ Class explosion,         │
│                 │                          │ tight coupling           │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Structure       │ Single adapter wraps     │ Two hierarchies          │
│                 │ one adaptee              │ connected by bridge      │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Number of       │ Usually 1 interface      │ 2 interfaces             │
│ interfaces      │                          │ (abstraction + impl)     │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Flexibility     │ Fixes specific problem   │ Both hierarchies can     │
│                 │                          │ evolve independently     │
├─────────────────┼──────────────────────────┼──────────────────────────┤
│ Use case        │ Integrating 3rd party    │ Multiple platforms,      │
│                 │ libraries, legacy code   │ multiple implementations │
└─────────────────┴──────────────────────────┴──────────────────────────┘
""")

print("\n" + "="*70)
print("PRACTICAL EXAMPLES")
print("="*70)

print("""
ADAPTER Examples:
  ✓ Making PayPal API work with your payment interface
  ✓ Adapting old database driver to new ORM
  ✓ Converting temperature sensor output (F to C)
  ✓ Wrapping socket to look like a file

BRIDGE Examples:
  ✓ GUI framework (abstraction) + rendering engine (implementation)
  ✓ Remote control (abstraction) + devices (implementation)
  ✓ Message type (abstraction) + sending method (implementation)
  ✓ Shape (abstraction) + renderer (implementation)
""")

print("\n" + "="*70)
print("WHEN TO USE WHICH?")
print("="*70)

print("""
Use ADAPTER when:
  → You have EXISTING classes with incompatible interfaces
  → You need to use a third-party library
  → You're working with legacy code
  → The goal is to make things COMPATIBLE

Use BRIDGE when:
  → You're DESIGNING a new system
  → You want to avoid class explosion
  → Both abstraction and implementation should vary independently
  → The goal is to maintain FLEXIBILITY
""")

print("\n" + "="*70)
print("🎯 MEMORY TRICK:")
print("="*70)
print("""
ADAPTER = "Retrofit" 🔧
  → Fix incompatibility AFTER the fact
  → Like buying an adapter for your phone charger

BRIDGE = "Blueprint" 📐
  → Plan separation DURING design
  → Like designing a universal remote control system
""")
