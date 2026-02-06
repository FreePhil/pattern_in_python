"""
Facade Pattern - Computer Startup System

This example demonstrates how the Facade pattern can simplify complex
initialization sequences and system startup procedures.

Scenario: Starting a computer requires coordinating multiple hardware
and software subsystems in a specific order. The ComputerFacade provides
simple on/off methods.
"""

from time import sleep
from typing import List, Optional


# Subsystem 1: Hardware Components
class CPU:
    """Central Processing Unit"""

    def __init__(self):
        self.temperature = 0
        self.frequency = 0
        self.is_running = False

    def freeze(self):
        """Initial CPU state"""
        print("[CPU] Initializing in cold boot state")
        self.temperature = 25
        self.is_running = False

    def jump(self, address: str):
        """Jump to memory address"""
        print(f"[CPU] Jumping to address {address}")

    def execute(self):
        """Start executing instructions"""
        self.is_running = True
        self.frequency = 3.5
        self.temperature = 45
        print(f"[CPU] Executing at {self.frequency} GHz, temp: {self.temperature}°C")

    def shutdown(self):
        """Halt CPU operations"""
        print("[CPU] Halting processor")
        self.is_running = False
        self.frequency = 0


class Memory:
    """RAM Memory"""

    def __init__(self):
        self.size_gb = 16
        self.data = {}
        self.is_initialized = False

    def load(self, address: str, data: str):
        """Load data into memory"""
        self.data[address] = data
        print(f"[Memory] Loaded data at address {address}")

    def initialize(self):
        """Initialize memory modules"""
        print(f"[Memory] Initializing {self.size_gb}GB RAM")
        print("[Memory] Running memory test...")
        print("[Memory] Memory test passed")
        self.is_initialized = True

    def clear(self):
        """Clear memory"""
        print("[Memory] Clearing RAM")
        self.data = {}
        self.is_initialized = False


class HardDrive:
    """Storage Device"""

    def __init__(self):
        self.size_gb = 512
        self.boot_sector = "0x00000000"
        self.is_spinning = False

    def read(self, sector: str, size: int) -> str:
        """Read data from disk"""
        print(f"[HardDrive] Reading {size} bytes from sector {sector}")
        return f"boot_data_{sector}"

    def spin_up(self):
        """Start disk spinning"""
        print(f"[HardDrive] Spinning up {self.size_gb}GB drive")
        self.is_spinning = True

    def spin_down(self):
        """Stop disk spinning"""
        print("[HardDrive] Spinning down drive")
        self.is_spinning = False


# Subsystem 2: BIOS/Firmware
class BIOS:
    """Basic Input/Output System"""

    def __init__(self):
        self.version = "2.1.0"
        self.settings = {
            "boot_order": ["HardDrive", "USB", "Network"],
            "fast_boot": False,
            "secure_boot": True
        }

    def power_on_self_test(self) -> bool:
        """Run POST - Power-On Self Test"""
        print(f"\n[BIOS] Version {self.version}")
        print("[BIOS] Running POST (Power-On Self Test)...")

        tests = [
            "CPU check",
            "Memory check",
            "Keyboard check",
            "Video check",
            "Disk check"
        ]

        for test in tests:
            print(f"[BIOS]   {test}... OK")

        print("[BIOS] POST completed successfully")
        return True

    def load_boot_sector(self, hard_drive: HardDrive) -> str:
        """Load boot sector from disk"""
        print(f"[BIOS] Reading boot sector from {hard_drive.boot_sector}")
        boot_data = hard_drive.read(hard_drive.boot_sector, 512)
        return boot_data

    def initialize_hardware(self):
        """Initialize hardware devices"""
        print("[BIOS] Initializing hardware devices...")
        print("[BIOS]   USB controllers... OK")
        print("[BIOS]   Network adapter... OK")
        print("[BIOS]   Graphics card... OK")


# Subsystem 3: Operating System
class OperatingSystem:
    """OS Kernel and Services"""

    def __init__(self):
        self.name = "PyOS"
        self.version = "10.0"
        self.is_loaded = False
        self.services: List[str] = []

    def load_kernel(self):
        """Load OS kernel into memory"""
        print(f"\n[OS] Loading {self.name} {self.version} kernel")
        print("[OS] Kernel loaded successfully")

    def load_drivers(self):
        """Load device drivers"""
        print("[OS] Loading device drivers...")
        drivers = [
            "Graphics driver",
            "Audio driver",
            "Network driver",
            "Storage driver"
        ]

        for driver in drivers:
            print(f"[OS]   {driver}... OK")

    def start_system_services(self):
        """Start system services"""
        print("[OS] Starting system services...")

        services = [
            "Service Manager",
            "Network Service",
            "Security Service",
            "Print Spooler",
            "Event Logger"
        ]

        for service in services:
            self.services.append(service)
            print(f"[OS]   {service}... STARTED")

        self.is_loaded = True

    def load_user_profile(self, username: str):
        """Load user profile and settings"""
        print(f"[OS] Loading user profile for '{username}'")
        print("[OS] Restoring user settings")
        print("[OS] Loading desktop environment")

    def shutdown_services(self):
        """Stop all system services"""
        print("\n[OS] Stopping system services...")

        for service in reversed(self.services):
            print(f"[OS]   Stopping {service}... OK")

        self.services = []
        self.is_loaded = False

    def save_state(self):
        """Save system state"""
        print("[OS] Saving system state")
        print("[OS] Closing open files")


# Subsystem 4: Display/Graphics
class Display:
    """Display and Graphics System"""

    def __init__(self):
        self.resolution = (1920, 1080)
        self.is_on = False
        self.brightness = 100

    def initialize(self):
        """Initialize display"""
        print(f"[Display] Initializing {self.resolution[0]}x{self.resolution[1]} display")
        self.is_on = True

    def show_splash_screen(self):
        """Show boot splash screen"""
        print("[Display] Showing boot splash screen")
        print("[Display] " + "=" * 40)
        print("[Display]        Welcome to PyOS 10.0")
        print("[Display] " + "=" * 40)

    def show_login_screen(self):
        """Show login screen"""
        print("[Display] Showing login screen")

    def show_desktop(self):
        """Show user desktop"""
        print("[Display] Loading desktop environment")
        print("[Display] Desktop ready")

    def turn_off(self):
        """Turn off display"""
        print("[Display] Turning off display")
        self.is_on = False


# FACADE - Simplified Computer Interface
class ComputerFacade:
    """
    Facade that provides simple on/off methods for a complex computer system.
    Hides the intricate startup/shutdown sequences involving multiple subsystems.
    """

    def __init__(self):
        # Initialize all subsystems
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()
        self.bios = BIOS()
        self.os = OperatingSystem()
        self.display = Display()
        self.is_running = False

    def start(self, username: str = "user"):
        """
        Single method to start the computer.
        Orchestrates complex boot sequence across multiple subsystems.
        """
        if self.is_running:
            print("Computer is already running!")
            return

        print("\n" + "=" * 70)
        print("STARTING COMPUTER")
        print("=" * 70)

        try:
            # Stage 1: Hardware Initialization
            print("\nSTAGE 1: HARDWARE INITIALIZATION")
            print("-" * 70)
            self.cpu.freeze()
            self.memory.initialize()
            self.hard_drive.spin_up()

            # Stage 2: BIOS
            print("\nSTAGE 2: BIOS")
            print("-" * 70)
            if not self.bios.power_on_self_test():
                raise Exception("POST failed")

            self.bios.initialize_hardware()

            # Stage 3: Load Boot Sector
            print("\nSTAGE 3: BOOT LOADER")
            print("-" * 70)
            boot_data = self.bios.load_boot_sector(self.hard_drive)
            self.memory.load("0x00000000", boot_data)

            # Stage 4: Start CPU
            print("\nSTAGE 4: CPU STARTUP")
            print("-" * 70)
            self.cpu.jump("0x00000000")
            self.cpu.execute()

            # Stage 5: Load Operating System
            print("\nSTAGE 5: OPERATING SYSTEM")
            print("-" * 70)
            self.os.load_kernel()
            self.os.load_drivers()
            self.os.start_system_services()

            # Stage 6: Display
            print("\nSTAGE 6: USER INTERFACE")
            print("-" * 70)
            self.display.initialize()
            self.display.show_splash_screen()

            # Stage 7: User Session
            print("\nSTAGE 7: USER SESSION")
            print("-" * 70)
            self.os.load_user_profile(username)
            self.display.show_login_screen()
            self.display.show_desktop()

            self.is_running = True

            print("\n" + "=" * 70)
            print("COMPUTER STARTED SUCCESSFULLY")
            print("=" * 70)

        except Exception as e:
            print(f"\n[ERROR] Boot failed: {e}")
            self.emergency_shutdown()

    def shutdown(self):
        """
        Single method to shut down the computer.
        Orchestrates proper shutdown sequence across all subsystems.
        """
        if not self.is_running:
            print("Computer is not running!")
            return

        print("\n" + "=" * 70)
        print("SHUTTING DOWN COMPUTER")
        print("=" * 70)

        # Reverse order of startup
        print("\nClosing user session...")
        self.display.turn_off()

        self.os.save_state()
        self.os.shutdown_services()

        print("\nHalting hardware...")
        self.cpu.shutdown()
        self.hard_drive.spin_down()
        self.memory.clear()

        self.is_running = False

        print("\n" + "=" * 70)
        print("COMPUTER SHUT DOWN COMPLETE")
        print("=" * 70)

    def restart(self, username: str = "user"):
        """Restart the computer"""
        print("\n" + "=" * 70)
        print("RESTARTING COMPUTER")
        print("=" * 70)

        self.shutdown()
        print("\nWaiting for hardware to reset...")
        self.start(username)

    def emergency_shutdown(self):
        """Emergency shutdown without proper cleanup"""
        print("\n[WARNING] EMERGENCY SHUTDOWN")
        self.cpu.shutdown()
        self.hard_drive.spin_down()
        self.display.turn_off()
        self.is_running = False

    def get_status(self) -> dict:
        """Get system status"""
        return {
            "running": self.is_running,
            "cpu_frequency": self.cpu.frequency,
            "cpu_temperature": self.cpu.temperature,
            "memory_initialized": self.memory.is_initialized,
            "disk_spinning": self.hard_drive.is_spinning,
            "os_loaded": self.os.is_loaded,
            "services": len(self.os.services)
        }


def demonstrate_without_facade():
    """Show complexity of starting computer without facade"""
    print("\n" + "=" * 70)
    print("WITHOUT FACADE - Manual boot sequence (35+ steps!)")
    print("=" * 70)

    print("\nClient must manually coordinate all subsystems:")
    print("""
    1. Create all subsystem objects
    2. cpu.freeze()
    3. memory.initialize()
    4. hard_drive.spin_up()
    5. bios.power_on_self_test()
    6. bios.initialize_hardware()
    7. boot_data = bios.load_boot_sector(hard_drive)
    8. memory.load("0x00000000", boot_data)
    9. cpu.jump("0x00000000")
    10. cpu.execute()
    11. os.load_kernel()
    12. os.load_drivers()
    13. os.start_system_services()
    14. display.initialize()
    15. display.show_splash_screen()
    16. os.load_user_profile(username)
    17. display.show_login_screen()
    18. display.show_desktop()
    ... plus error handling for each step!
    """)


def demonstrate_with_facade():
    """Show simplicity of using facade"""
    print("\n" + "=" * 70)
    print("WITH FACADE - Simple interface")
    print("=" * 70)

    # Create computer (facade)
    computer = ComputerFacade()

    # Start computer with ONE method call
    computer.start(username="john_doe")

    # Check status
    print("\n" + "-" * 70)
    status = computer.get_status()
    print(f"System Status: {status}")

    # Restart
    computer.restart()

    # Shutdown
    computer.shutdown()


def main():
    """Compare computer startup with and without facade"""

    print("\n" + "=" * 70)
    print("FACADE PATTERN - COMPUTER STARTUP SYSTEM")
    print("=" * 70)

    # Show the problem
    demonstrate_without_facade()

    # Show the solution
    demonstrate_with_facade()

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("""
Without Facade:
- Client must understand computer architecture
- Client must coordinate 35+ method calls
- Client must know correct initialization order
- Client must handle errors at each stage
- Easy to miss critical steps
- Startup logic scattered across client code

With Facade:
- Client calls: computer.start()
- All complexity hidden in facade
- Guaranteed correct sequence
- Centralized error handling
- Subsystem changes don't affect client
- Reusable startup logic

Real-world comparison:
- Without Facade = Manually assembling and configuring each PC component
- With Facade = Pressing the power button

The facade doesn't prevent you from accessing subsystems directly if needed
(for advanced configuration), but provides a simple interface for common use.
    """)


if __name__ == "__main__":
    main()
