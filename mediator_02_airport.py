"""
Mediator Pattern - Air Traffic Control Tower
=============================================

This example demonstrates the Mediator pattern in a safety-critical system
where aircraft cannot communicate directly but must coordinate through
a central authority.

Key concepts:
1. Safety through centralized coordination
2. Complex state management in mediator
3. Event-driven communication
4. Priority handling
"""

from abc import ABC, abstractmethod
from enum import Enum
from typing import List, Optional, Set
from datetime import datetime
import time


# ============================================================================
# WITHOUT MEDIATOR - Dangerous Direct Communication
# ============================================================================

class PlaneWithoutMediator:
    """Aircraft attempting to coordinate directly - DANGEROUS!"""

    def __init__(self, call_sign: str):
        self.call_sign = call_sign
        self.altitude = 0
        self.status = "grounded"
        self.nearby_planes: List['PlaneWithoutMediator'] = []

    def add_nearby_plane(self, plane: 'PlaneWithoutMediator'):
        self.nearby_planes.append(plane)

    def request_takeoff(self):
        """Try to coordinate with other planes - chaos!"""
        print(f"{self.call_sign}: Checking with nearby planes...")

        for plane in self.nearby_planes:
            if plane.status == "taking_off":
                print(f"{self.call_sign}: Waiting, {plane.call_sign} is taking off")
                return False

        print(f"{self.call_sign}: Looks clear, taking off!")
        self.status = "taking_off"
        return True


def demonstrate_without_mediator():
    """Show the chaos of direct aircraft communication"""
    print("=" * 70)
    print("WITHOUT MEDIATOR - Direct Aircraft Communication (DANGEROUS!)")
    print("=" * 70)

    plane1 = PlaneWithoutMediator("AA101")
    plane2 = PlaneWithoutMediator("UA202")
    plane3 = PlaneWithoutMediator("DL303")

    # Each plane must know about others
    plane1.add_nearby_plane(plane2)
    plane1.add_nearby_plane(plane3)
    plane2.add_nearby_plane(plane1)
    plane2.add_nearby_plane(plane3)

    print("\nTwo planes trying to take off simultaneously:")
    plane1.request_takeoff()
    plane2.request_takeoff()  # Race condition!

    print("\nProblems:")
    print("- Race conditions and conflicts")
    print("- No centralized authority")
    print("- Each plane needs to know about all others")
    print("- No coordination of shared resources (runways)")
    print("- Impossible to enforce rules centrally")


# ============================================================================
# WITH MEDIATOR - Air Traffic Control Tower
# ============================================================================

class FlightStatus(Enum):
    """Aircraft status states"""
    GROUNDED = "grounded"
    TAXIING = "taxiing"
    TAKING_OFF = "taking_off"
    AIRBORNE = "airborne"
    LANDING = "landing"
    EMERGENCY = "emergency"


class ATCMediator(ABC):
    """Abstract Air Traffic Control mediator"""

    @abstractmethod
    def request_takeoff(self, aircraft: 'Aircraft') -> bool:
        pass

    @abstractmethod
    def request_landing(self, aircraft: 'Aircraft') -> bool:
        pass

    @abstractmethod
    def report_position(self, aircraft: 'Aircraft', altitude: int, heading: int):
        pass

    @abstractmethod
    def declare_emergency(self, aircraft: 'Aircraft'):
        pass


class Aircraft:
    """Aircraft that communicates only through ATC"""

    def __init__(self, call_sign: str, atc: ATCMediator):
        self.call_sign = call_sign
        self.atc = atc
        self.altitude = 0
        self.heading = 0
        self.status = FlightStatus.GROUNDED

    def request_takeoff(self):
        """Request takeoff clearance from ATC"""
        print(f"[{self.call_sign}] Requesting takeoff clearance...")
        if self.atc.request_takeoff(self):
            self.status = FlightStatus.TAKING_OFF
            print(f"[{self.call_sign}] Taking off!")
            self.altitude = 1000
            self.status = FlightStatus.AIRBORNE
            self.atc.report_position(self, self.altitude, self.heading)
        else:
            print(f"[{self.call_sign}] Takeoff denied, standing by...")

    def request_landing(self):
        """Request landing clearance from ATC"""
        print(f"[{self.call_sign}] Requesting landing clearance...")
        if self.atc.request_landing(self):
            self.status = FlightStatus.LANDING
            print(f"[{self.call_sign}] Cleared to land!")
            self.altitude = 0
            self.status = FlightStatus.GROUNDED
        else:
            print(f"[{self.call_sign}] Landing denied, entering holding pattern...")

    def change_altitude(self, new_altitude: int):
        """Change altitude and report to ATC"""
        old_altitude = self.altitude
        self.altitude = new_altitude
        print(f"[{self.call_sign}] Changing altitude: {old_altitude}ft -> {new_altitude}ft")
        self.atc.report_position(self, self.altitude, self.heading)

    def declare_emergency(self):
        """Declare emergency - ATC coordinates response"""
        print(f"[{self.call_sign}] MAYDAY MAYDAY MAYDAY!")
        self.status = FlightStatus.EMERGENCY
        self.atc.declare_emergency(self)

    def receive_instruction(self, instruction: str):
        """Receive instruction from ATC"""
        print(f"[{self.call_sign}] ATC: {instruction}")


class ControlTower(ATCMediator):
    """Concrete mediator - manages all aircraft coordination"""

    def __init__(self, airport_code: str):
        self.airport_code = airport_code
        self.runway_available = True
        self.active_aircraft: Set[Aircraft] = set()
        self.airspace_altitudes: dict[int, List[Aircraft]] = {}
        self.emergency_aircraft: Optional[Aircraft] = None

    def register_aircraft(self, aircraft: Aircraft):
        """Register aircraft with tower"""
        self.active_aircraft.add(aircraft)
        print(f"[ATC-{self.airport_code}] {aircraft.call_sign} registered")

    def request_takeoff(self, aircraft: Aircraft) -> bool:
        """Centralized takeoff authorization"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [ATC-{self.airport_code}] Takeoff request from {aircraft.call_sign}")

        # Check for emergency - all other traffic must wait
        if self.emergency_aircraft and self.emergency_aircraft != aircraft:
            print(f"[ATC-{self.airport_code}] Negative, emergency in progress")
            return False

        # Check runway availability
        if not self.runway_available:
            print(f"[ATC-{self.airport_code}] Negative, runway occupied")
            return False

        # Grant clearance
        self.runway_available = False
        print(f"[ATC-{self.airport_code}] {aircraft.call_sign}, cleared for takeoff")

        # Simulate runway occupation
        time.sleep(0.1)
        self.runway_available = True

        return True

    def request_landing(self, aircraft: Aircraft) -> bool:
        """Centralized landing authorization"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [ATC-{self.airport_code}] Landing request from {aircraft.call_sign}")

        # Emergency aircraft gets priority
        if self.emergency_aircraft == aircraft:
            print(f"[ATC-{self.airport_code}] EMERGENCY CLEARANCE - all traffic clear the runway!")
            self._clear_airspace_for_emergency()
            self.runway_available = True

        if not self.runway_available:
            print(f"[ATC-{self.airport_code}] Negative, runway occupied. Hold at current altitude.")
            return False

        self.runway_available = False
        print(f"[ATC-{self.airport_code}] {aircraft.call_sign}, cleared to land")

        time.sleep(0.1)
        self.runway_available = True

        if self.emergency_aircraft == aircraft:
            self.emergency_aircraft = None

        return True

    def report_position(self, aircraft: Aircraft, altitude: int, heading: int):
        """Track aircraft positions and manage separation"""
        # Remove from old altitude
        for alt, planes in self.airspace_altitudes.items():
            if aircraft in planes:
                planes.remove(aircraft)

        # Add to new altitude
        if altitude not in self.airspace_altitudes:
            self.airspace_altitudes[altitude] = []
        self.airspace_altitudes[altitude].append(aircraft)

        # Check for conflicts (same altitude)
        if len(self.airspace_altitudes[altitude]) > 1:
            print(f"[ATC-{self.airport_code}] TRAFFIC ALERT at {altitude}ft!")
            for plane in self.airspace_altitudes[altitude]:
                if plane != aircraft:
                    plane.receive_instruction(
                        f"Traffic alert! {aircraft.call_sign} at your altitude. Maintain visual separation."
                    )

    def declare_emergency(self, aircraft: Aircraft):
        """Handle emergency - coordinate all aircraft"""
        print(f"\n{'!' * 70}")
        print(f"[ATC-{self.airport_code}] EMERGENCY DECLARED: {aircraft.call_sign}")
        print(f"{'!' * 70}")

        self.emergency_aircraft = aircraft

        # Instruct all other aircraft
        for plane in self.active_aircraft:
            if plane != aircraft:
                plane.receive_instruction(
                    f"Emergency traffic: {aircraft.call_sign}. Standby for instructions."
                )

        # Clear path for emergency aircraft
        aircraft.receive_instruction("You are cleared for immediate landing on any runway. Emergency services alerted.")

    def _clear_airspace_for_emergency(self):
        """Coordinate other aircraft to clear airspace"""
        for plane in self.active_aircraft:
            if plane != self.emergency_aircraft and plane.status == FlightStatus.AIRBORNE:
                plane.receive_instruction("Divert to holding pattern, emergency landing in progress")

    def get_status_report(self):
        """Generate status report - centralized view"""
        print(f"\n[ATC-{self.airport_code}] STATUS REPORT")
        print(f"Runway: {'AVAILABLE' if self.runway_available else 'OCCUPIED'}")
        print(f"Active Aircraft: {len(self.active_aircraft)}")
        print(f"Emergency Status: {self.emergency_aircraft.call_sign if self.emergency_aircraft else 'None'}")
        print("Airspace:")
        for altitude in sorted(self.airspace_altitudes.keys(), reverse=True):
            planes = self.airspace_altitudes[altitude]
            if planes:
                plane_names = ", ".join(p.call_sign for p in planes)
                print(f"  {altitude}ft: {plane_names}")


# ============================================================================
# ADVANCED EXAMPLE - Multiple Towers Coordinating
# ============================================================================

class RegionalAirspaceCoordinator:
    """Mediator for mediators - coordinates multiple control towers"""

    def __init__(self):
        self.towers: List[ControlTower] = []
        self.handoffs: dict[str, ControlTower] = {}

    def register_tower(self, tower: ControlTower):
        self.towers.append(tower)
        print(f"[Regional ATC] Tower {tower.airport_code} registered")

    def coordinate_handoff(self, aircraft: Aircraft, from_tower: ControlTower, to_tower: ControlTower):
        """Coordinate aircraft transfer between towers"""
        print(f"\n[Regional ATC] Coordinating handoff: {aircraft.call_sign}")
        print(f"  From: {from_tower.airport_code} -> To: {to_tower.airport_code}")

        from_tower.active_aircraft.remove(aircraft)
        to_tower.register_aircraft(aircraft)

        aircraft.receive_instruction(
            f"Contact {to_tower.airport_code} tower on frequency 123.45"
        )


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_basic_atc():
    """Basic ATC coordination"""
    print("\n" + "=" * 70)
    print("WITH MEDIATOR - Basic Air Traffic Control")
    print("=" * 70)

    # Create mediator
    tower = ControlTower("JFK")

    # Create aircraft - they only know about the tower
    flight1 = Aircraft("AA101", tower)
    flight2 = Aircraft("UA202", tower)
    flight3 = Aircraft("DL303", tower)

    tower.register_aircraft(flight1)
    tower.register_aircraft(flight2)
    tower.register_aircraft(flight3)

    print("\n--- Sequential Takeoffs (coordinated by tower) ---")
    flight1.request_takeoff()
    flight2.request_takeoff()

    print("\n--- Position Reporting ---")
    flight1.change_altitude(10000)
    flight2.change_altitude(10000)  # Same altitude - tower detects conflict!

    print("\n--- Landing ---")
    flight1.request_landing()

    tower.get_status_report()


def demonstrate_emergency():
    """Emergency handling through mediator"""
    print("\n" + "=" * 70)
    print("EMERGENCY COORDINATION")
    print("=" * 70)

    tower = ControlTower("LAX")

    flight1 = Aircraft("AA101", tower)
    flight2 = Aircraft("UA202", tower)
    flight3 = Aircraft("DL303", tower)

    tower.register_aircraft(flight1)
    tower.register_aircraft(flight2)
    tower.register_aircraft(flight3)

    # Normal operations
    flight1.request_takeoff()
    flight2.request_takeoff()
    flight3.request_takeoff()

    print("\n--- Emergency Declared ---")
    flight2.declare_emergency()

    print("\n--- Emergency Landing (gets priority) ---")
    flight2.request_landing()

    tower.get_status_report()


def demonstrate_multi_tower():
    """Multiple towers coordinating"""
    print("\n" + "=" * 70)
    print("MULTI-TOWER COORDINATION (Mediator of Mediators)")
    print("=" * 70)

    # Regional coordinator
    regional = RegionalAirspaceCoordinator()

    # Multiple towers
    jfk_tower = ControlTower("JFK")
    lga_tower = ControlTower("LGA")

    regional.register_tower(jfk_tower)
    regional.register_tower(lga_tower)

    # Aircraft starts at JFK
    flight = Aircraft("AA101", jfk_tower)
    jfk_tower.register_aircraft(flight)

    flight.request_takeoff()

    # Hand off to LGA tower
    regional.coordinate_handoff(flight, jfk_tower, lga_tower)

    # Now talks to LGA tower
    flight.atc = lga_tower
    flight.request_landing()


def compare_complexity():
    """Compare complexity with and without mediator"""
    print("\n" + "=" * 70)
    print("COMPLEXITY COMPARISON")
    print("=" * 70)

    print("\nWithout Mediator:")
    print("- Each aircraft must track all other aircraft")
    print("- No central authority to resolve conflicts")
    print("- Race conditions and safety risks")
    print("- Impossible to implement complex rules")
    print("- No emergency coordination")

    print("\nWith Mediator (ATC Tower):")
    print("- Aircraft only communicate with tower")
    print("- Tower has complete situational awareness")
    print("- Centralized conflict resolution")
    print("- Easy to enforce safety rules")
    print("- Emergency handling built-in")
    print("- Can coordinate multiple towers")


def main():
    """Run all demonstrations"""
    demonstrate_without_mediator()
    demonstrate_basic_atc()
    demonstrate_emergency()
    demonstrate_multi_tower()
    compare_complexity()

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("""
1. Mediator is essential for safety-critical systems
2. Centralized control enables complex coordination
3. Components remain simple - complexity in mediator
4. Easy to add features (logging, rules, priorities)
5. Mediator can become complex - needs good design
6. Real-world example: actual ATC systems work this way!
    """)


if __name__ == "__main__":
    main()
