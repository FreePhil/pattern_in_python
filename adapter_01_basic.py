"""
ADAPTER PATTERN - Basic Tutorial Example

The Adapter Pattern allows incompatible interfaces to work together.
It acts as a bridge between two incompatible interfaces.

Real-world analogy: A power adapter that allows a US plug to fit into a European socket.
"""

# Target Interface - What the client expects
class EuropeanSocket:
    """European socket provides 230V"""
    def voltage(self):
        return 230

    def live(self):
        return 1

    def neutral(self):
        return -1


# Adaptee - The existing interface we want to adapt
class USASocket:
    """USA socket provides 120V"""
    def voltage(self):
        return 120

    def live(self):
        return 1

    def neutral(self):
        return -1


# Adapter - Makes USASocket work like EuropeanSocket
class SocketAdapter:
    """Adapter that makes USA socket compatible with European devices"""
    def __init__(self, usa_socket):
        self.usa_socket = usa_socket

    def voltage(self):
        # Convert 120V to 230V
        return 230

    def live(self):
        return self.usa_socket.live()

    def neutral(self):
        return self.usa_socket.neutral()


# Client code - Expects European socket
class EuropeanDevice:
    """A device that works with European sockets (230V)"""
    def __init__(self, socket):
        self.socket = socket

    def charge(self):
        voltage = self.socket.voltage()
        print(f"Device charging with {voltage}V")
        if voltage == 230:
            print("✓ Charging successfully!")
        else:
            print("✗ Incompatible voltage!")


if __name__ == "__main__":
    print("=== Adapter Pattern - Basic Example ===\n")

    # European device with European socket - works directly
    print("1. European device with European socket:")
    eu_socket = EuropeanSocket()
    device1 = EuropeanDevice(eu_socket)
    device1.charge()

    print("\n" + "="*50 + "\n")

    # European device with USA socket using adapter
    print("2. European device with USA socket (using adapter):")
    usa_socket = USASocket()
    adapter = SocketAdapter(usa_socket)
    device2 = EuropeanDevice(adapter)
    device2.charge()

    print("\n" + "="*50 + "\n")

    # Without adapter - would fail
    print("3. European device with USA socket (NO adapter):")
    device3 = EuropeanDevice(usa_socket)
    device3.charge()
