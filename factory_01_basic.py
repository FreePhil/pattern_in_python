"""
FACTORY METHOD PATTERN - Basic Tutorial Example

The Factory Method Pattern defines an interface for creating objects,
but lets subclasses decide which class to instantiate.

Real-world analogy: A logistics company has different types of transport
(Truck, Ship, Plane). The company doesn't care about the specific type,
just that it can deliver goods.

Key Concept: Defer object creation to subclasses.
"""

# ============================================================
# PRODUCT INTERFACE
# ============================================================

class Transport:
    """Abstract product - defines interface for transport"""
    def deliver(self, destination):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS
# ============================================================

class Truck(Transport):
    """Concrete product - delivers by land"""
    def deliver(self, destination):
        return f"🚚 Delivering by truck to {destination}"


class Ship(Transport):
    """Concrete product - delivers by sea"""
    def deliver(self, destination):
        return f"🚢 Delivering by ship to {destination}"


class Plane(Transport):
    """Concrete product - delivers by air"""
    def deliver(self, destination):
        return f"✈️  Delivering by plane to {destination}"


# ============================================================
# CREATOR (Factory)
# ============================================================

class Logistics:
    """Abstract creator - defines factory method"""
    def create_transport(self):
        """Factory method - subclasses override this"""
        raise NotImplementedError()

    def plan_delivery(self, destination):
        """Template method - uses factory method"""
        transport = self.create_transport()
        return transport.deliver(destination)


# ============================================================
# CONCRETE CREATORS
# ============================================================

class RoadLogistics(Logistics):
    """Concrete creator - creates trucks"""
    def create_transport(self):
        return Truck()


class SeaLogistics(Logistics):
    """Concrete creator - creates ships"""
    def create_transport(self):
        return Ship()


class AirLogistics(Logistics):
    """Concrete creator - creates planes"""
    def create_transport(self):
        return Plane()


# ============================================================
# WITHOUT FACTORY PATTERN (for comparison)
# ============================================================

def deliver_without_factory(transport_type, destination):
    """Without factory - uses if/elif"""
    if transport_type == "truck":
        return f"🚚 Delivering by truck to {destination}"
    elif transport_type == "ship":
        return f"🚢 Delivering by ship to {destination}"
    elif transport_type == "plane":
        return f"✈️  Delivering by plane to {destination}"
    else:
        return "Unknown transport type!"


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("      Factory Method Pattern - Basic Example")
    print("="*60)

    # Using factory method
    print("\n1. USING FACTORY METHOD")
    print("-" * 60)

    road = RoadLogistics()
    print(road.plan_delivery("New York"))

    sea = SeaLogistics()
    print(sea.plan_delivery("London"))

    air = AirLogistics()
    print(air.plan_delivery("Tokyo"))

    # Without factory (for comparison)
    print("\n\n2. WITHOUT FACTORY (if/elif approach)")
    print("-" * 60)

    print(deliver_without_factory("truck", "New York"))
    print(deliver_without_factory("ship", "London"))
    print(deliver_without_factory("plane", "Tokyo"))

    # Polymorphism advantage
    print("\n\n3. POLYMORPHISM ADVANTAGE")
    print("-" * 60)

    def process_delivery(logistics, destination):
        """Client code doesn't know specific logistics type"""
        result = logistics.plan_delivery(destination)
        print(result)

    companies = [RoadLogistics(), SeaLogistics(), AirLogistics()]
    destinations = ["Boston", "Sydney", "Dubai"]

    for company, dest in zip(companies, destinations):
        process_delivery(company, dest)

    print("\n\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. FACTORY METHOD:
   ✓ Defines interface for creating objects
   ✓ Subclasses decide which class to instantiate
   ✓ Defers instantiation to subclasses

2. COMPONENTS:
   - Product: Transport (interface)
   - ConcreteProduct: Truck, Ship, Plane
   - Creator: Logistics (abstract)
   - ConcreteCreator: RoadLogistics, SeaLogistics

3. BENEFITS:
   ✓ Loose coupling (client doesn't know concrete classes)
   ✓ Single Responsibility (creation logic separate)
   ✓ Open/Closed Principle (add new types without changing code)

4. WHEN TO USE:
   ✓ Don't know exact types ahead of time
   ✓ Want to provide extension points
   ✓ Want to delegate instantiation logic

5. PATTERN STRUCTURE:
   Creator (Logistics)
      ├── factory_method() → creates Product
      └── operation() → uses Product

   ConcreteCreator (RoadLogistics)
      └── factory_method() → creates Truck

6. VS IF/ELSE:
   ❌ if/elif: Hard to extend, violates Open/Closed
   ✅ Factory: Easy to add new types, follows SOLID
""")
