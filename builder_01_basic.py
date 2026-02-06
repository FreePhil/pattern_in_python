"""
BUILDER PATTERN - Basic Tutorial Example

The Builder Pattern separates the construction of a complex object from its
representation, allowing the same construction process to create different
representations.

Real-world analogy: Building a meal at a restaurant. The chef (builder) prepares
different components (appetizer, main course, dessert, drink) step by step.
The same process can create different meals (vegetarian meal, meat meal, etc.).

Key Concept: Step-by-step construction of complex objects with many optional parts.
"""

# ============================================================
# PRODUCT
# ============================================================

class Computer:
    """The complex object we're building"""
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None
        self.os = None
        self.monitor = None

    def __str__(self):
        specs = []
        specs.append(f"CPU: {self.cpu}")
        specs.append(f"RAM: {self.ram}")
        specs.append(f"Storage: {self.storage}")
        if self.gpu:
            specs.append(f"GPU: {self.gpu}")
        specs.append(f"OS: {self.os}")
        if self.monitor:
            specs.append(f"Monitor: {self.monitor}")
        return "\n".join(specs)


# ============================================================
# BUILDER
# ============================================================

class ComputerBuilder:
    """Builder for constructing a Computer step by step"""
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self, cpu):
        """Set the CPU"""
        self.computer.cpu = cpu
        return self  # Return self for method chaining

    def set_ram(self, ram):
        """Set the RAM"""
        self.computer.ram = ram
        return self

    def set_storage(self, storage):
        """Set the storage"""
        self.computer.storage = storage
        return self

    def set_gpu(self, gpu):
        """Set the GPU (optional)"""
        self.computer.gpu = gpu
        return self

    def set_os(self, os):
        """Set the operating system"""
        self.computer.os = os
        return self

    def set_monitor(self, monitor):
        """Set the monitor (optional)"""
        self.computer.monitor = monitor
        return self

    def build(self):
        """Return the constructed computer"""
        return self.computer


# ============================================================
# DIRECTOR (Optional)
# ============================================================

class ComputerDirector:
    """Director knows how to build specific computer configurations"""
    def __init__(self, builder):
        self.builder = builder

    def build_gaming_pc(self):
        """Build a gaming PC configuration"""
        return (self.builder
                .set_cpu("Intel Core i9-13900K")
                .set_ram("32GB DDR5")
                .set_storage("2TB NVMe SSD")
                .set_gpu("NVIDIA RTX 4090")
                .set_os("Windows 11")
                .set_monitor("34\" Curved Gaming Monitor")
                .build())

    def build_office_pc(self):
        """Build an office PC configuration"""
        return (self.builder
                .set_cpu("Intel Core i5-13400")
                .set_ram("16GB DDR4")
                .set_storage("512GB SSD")
                .set_os("Windows 11 Pro")
                .set_monitor("24\" HD Monitor")
                .build())

    def build_budget_pc(self):
        """Build a budget PC configuration"""
        return (self.builder
                .set_cpu("AMD Ryzen 3 4100")
                .set_ram("8GB DDR4")
                .set_storage("256GB SSD")
                .set_os("Linux Ubuntu")
                .build())


# ============================================================
# WITHOUT BUILDER PATTERN (for comparison)
# ============================================================

class ComputerWithoutBuilder:
    """Computer without builder - requires all parameters upfront"""
    def __init__(self, cpu, ram, storage, gpu=None, os="Windows 11", monitor=None):
        self.cpu = cpu
        self.ram = ram
        self.storage = storage
        self.gpu = gpu
        self.os = os
        self.monitor = monitor

    def __str__(self):
        specs = []
        specs.append(f"CPU: {self.cpu}")
        specs.append(f"RAM: {self.ram}")
        specs.append(f"Storage: {self.storage}")
        if self.gpu:
            specs.append(f"GPU: {self.gpu}")
        specs.append(f"OS: {self.os}")
        if self.monitor:
            specs.append(f"Monitor: {self.monitor}")
        return "\n".join(specs)


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("         Builder Pattern - Basic Computer Example")
    print("="*60)

    # Method 1: Using builder directly
    print("\n1. USING BUILDER DIRECTLY (Step-by-step)")
    print("-" * 60)

    builder = ComputerBuilder()
    custom_pc = (builder
                 .set_cpu("AMD Ryzen 9 7950X")
                 .set_ram("64GB DDR5")
                 .set_storage("4TB NVMe SSD")
                 .set_gpu("AMD Radeon RX 7900 XTX")
                 .set_os("Windows 11 Pro")
                 .set_monitor("32\" 4K Monitor")
                 .build())

    print("Custom PC Configuration:")
    print(custom_pc)

    # Method 2: Using director (predefined configurations)
    print("\n\n2. USING DIRECTOR (Predefined configurations)")
    print("-" * 60)

    director = ComputerDirector(ComputerBuilder())

    print("Gaming PC:")
    gaming_pc = director.build_gaming_pc()
    print(gaming_pc)

    print("\n" + "-" * 60)
    print("Office PC:")
    office_pc = director.build_office_pc()
    print(office_pc)

    print("\n" + "-" * 60)
    print("Budget PC:")
    budget_pc = director.build_budget_pc()
    print(budget_pc)

    # Method 3: Without builder (for comparison)
    print("\n\n3. WITHOUT BUILDER PATTERN (Constructor with many params)")
    print("-" * 60)

    # Look how messy this is!
    legacy_pc = ComputerWithoutBuilder(
        "Intel Core i7-12700K",
        "32GB DDR4",
        "1TB SSD",
        "NVIDIA RTX 3070",
        "Windows 11",
        "27\" Monitor"
    )

    print("Legacy PC (long constructor):")
    print(legacy_pc)

    # What if we only want some parameters? Need to pass None for others!
    basic_pc = ComputerWithoutBuilder(
        "Intel Core i3",
        "8GB DDR4",
        "256GB SSD",
        None,  # No GPU
        "Linux",
        None   # No monitor
    )
    print("\nBasic PC (lots of None values):")
    print(basic_pc)

    print("\n\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. SEPARATION OF CONCERNS:
   ✓ Builder: knows HOW to build
   ✓ Director: knows WHAT to build
   ✓ Product: the complex object being built

2. STEP-BY-STEP CONSTRUCTION:
   ✓ Build object piece by piece
   ✓ Each step is optional
   ✓ Clear, readable code

3. METHOD CHAINING (Fluent Interface):
   ✓ Each method returns 'self'
   ✓ Allows: builder.set_cpu().set_ram().build()
   ✓ Reads like natural language

4. BENEFITS:
   ✓ Avoids telescoping constructors
   ✓ More readable than long parameter lists
   ✓ Can create different representations
   ✓ Object built in consistent state

5. WHEN TO USE:
   ✓ Object has many optional parameters
   ✓ Construction process is complex
   ✓ Want different representations of same object
   ✓ Want to enforce construction steps

6. BUILDER vs CONSTRUCTOR:
   ❌ Constructor: Computer(cpu, ram, storage, gpu, os, monitor)
      - Hard to remember parameter order
      - Many parameters = confusing
      - Optional params need None/default values

   ✅ Builder: builder.set_cpu().set_ram().build()
      - Clear what each parameter is
      - Easy to read
      - Optional params just not called
""")

    print("\n" + "="*60)
    print("💡 PATTERN STRUCTURE:")
    print("="*60)
    print("""
    Director
        │
        │ uses
        ▼
    Builder ──builds──> Product
        │
        ├── set_cpu()
        ├── set_ram()
        ├── set_storage()
        └── build()

Client can:
- Use Builder directly (custom configuration)
- Use Director (predefined configurations)
""")
