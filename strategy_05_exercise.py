"""
Strategy Pattern - Exercise: Navigation System

EXERCISE: Implement a navigation system with different route calculation strategies.

REQUIREMENTS:
1. Create strategies for different transportation modes:
   - Car: Fastest route, considers traffic, highways preferred
   - Walk: Shortest distance, pedestrian paths, avoid highways
   - Bicycle: Bike lanes preferred, moderate distance, avoid busy roads
   - Public Transit: Bus/train routes, considers schedules, walking to stops

2. Each strategy should:
   - Calculate route distance
   - Estimate travel time
   - Consider mode-specific factors
   - Provide turn-by-turn directions

3. Implement a Navigator context class that:
   - Uses different strategies
   - Allows runtime strategy switching
   - Displays route information

4. Add features:
   - Route comparison between different modes
   - Time-of-day considerations (traffic, transit schedules)
   - Weather impact on certain modes

This exercise demonstrates:
- Multiple strategies with different algorithms
- Runtime strategy selection
- Strategy pattern avoiding complex conditionals
- Real-world application design
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Tuple
from datetime import datetime, time
from enum import Enum


# Enums for better type safety
class Weather(Enum):
    SUNNY = "sunny"
    RAINY = "rainy"
    SNOWY = "snowy"


class TimeOfDay(Enum):
    MORNING_RUSH = "morning_rush"
    MIDDAY = "midday"
    EVENING_RUSH = "evening_rush"
    NIGHT = "night"


@dataclass
class Location:
    """Represents a geographic location."""
    name: str
    latitude: float
    longitude: float


@dataclass
class RouteSegment:
    """Represents a segment of a route."""
    instruction: str
    distance_km: float
    duration_minutes: float


@dataclass
class Route:
    """Complete route information."""
    segments: List[RouteSegment]
    total_distance_km: float
    total_duration_minutes: float
    transportation_mode: str
    estimated_cost: float = 0.0

    def __str__(self) -> str:
        hours = int(self.total_duration_minutes // 60)
        minutes = int(self.total_duration_minutes % 60)

        result = f"\n{'=' * 70}\n"
        result += f"Route via {self.transportation_mode}\n"
        result += f"{'=' * 70}\n"
        result += f"Total Distance: {self.total_distance_km:.2f} km\n"
        result += f"Estimated Time: {hours}h {minutes}m\n"
        result += f"Estimated Cost: ${self.estimated_cost:.2f}\n"
        result += f"\nDirections:\n"
        result += f"{'-' * 70}\n"

        for i, segment in enumerate(self.segments, 1):
            result += f"{i}. {segment.instruction}\n"
            result += f"   ({segment.distance_km:.2f} km, ~{segment.duration_minutes:.0f} min)\n"

        return result


# ============================================================================
# YOUR TASK: Implement the following classes
# ============================================================================

# Strategy Interface
class RouteStrategy(ABC):
    """Abstract base class for route calculation strategies."""

    @abstractmethod
    def calculate_route(
        self,
        start: Location,
        destination: Location,
        time_of_day: TimeOfDay,
        weather: Weather
    ) -> Route:
        """Calculate route from start to destination."""
        pass

    @abstractmethod
    def get_mode_name(self) -> str:
        """Return the name of this transportation mode."""
        pass

    @abstractmethod
    def is_available(self, weather: Weather) -> bool:
        """Check if this mode is available in current weather."""
        pass


# ============================================================================
# SOLUTION: Concrete Strategy Implementations
# ============================================================================

class CarRouteStrategy(RouteStrategy):
    """Strategy for car navigation - prioritizes speed and highways."""

    def __init__(self, avoid_tolls: bool = False):
        self.avoid_tolls = avoid_tolls

    def calculate_route(
        self,
        start: Location,
        destination: Location,
        time_of_day: TimeOfDay,
        weather: Weather
    ) -> Route:
        """Calculate car route considering traffic and road conditions."""

        # Calculate base distance (simplified using coordinate difference)
        base_distance = self._calculate_distance(start, destination)

        # Cars can use highways for longer distances
        distance_km = base_distance * 1.15  # Highway routes are often longer but faster

        # Calculate base speed
        base_speed_kmh = 60  # Average city driving

        # Adjust for time of day (traffic)
        if time_of_day == TimeOfDay.MORNING_RUSH or time_of_day == TimeOfDay.EVENING_RUSH:
            base_speed_kmh *= 0.6  # Slow down in rush hour
        elif time_of_day == TimeOfDay.NIGHT:
            base_speed_kmh *= 1.2  # Faster at night

        # Adjust for weather
        if weather == Weather.RAINY:
            base_speed_kmh *= 0.8
        elif weather == Weather.SNOWY:
            base_speed_kmh *= 0.5

        duration_minutes = (distance_km / base_speed_kmh) * 60

        # Generate turn-by-turn directions
        segments = [
            RouteSegment("Head east on Main St", distance_km * 0.1, duration_minutes * 0.1),
            RouteSegment("Turn right onto Highway 101", distance_km * 0.6, duration_minutes * 0.6),
            RouteSegment("Take exit 42 toward Downtown", distance_km * 0.2, duration_minutes * 0.2),
            RouteSegment(f"Arrive at {destination.name}", distance_km * 0.1, duration_minutes * 0.1),
        ]

        # Calculate cost (fuel + tolls)
        fuel_cost = distance_km * 0.15  # $0.15 per km
        toll_cost = 0 if self.avoid_tolls else 5.50
        total_cost = fuel_cost + toll_cost

        return Route(
            segments=segments,
            total_distance_km=distance_km,
            total_duration_minutes=duration_minutes,
            transportation_mode=self.get_mode_name(),
            estimated_cost=total_cost
        )

    def get_mode_name(self) -> str:
        return "Car (Driving)"

    def is_available(self, weather: Weather) -> bool:
        # Cars work in all weather (though slower in bad weather)
        return True

    def _calculate_distance(self, start: Location, dest: Location) -> float:
        """Simplified distance calculation."""
        # In reality, would use Haversine formula or routing API
        lat_diff = abs(start.latitude - dest.latitude)
        lon_diff = abs(start.longitude - dest.longitude)
        return ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111  # Rough km conversion


class WalkRouteStrategy(RouteStrategy):
    """Strategy for walking navigation - shortest distance, pedestrian paths."""

    def calculate_route(
        self,
        start: Location,
        destination: Location,
        time_of_day: TimeOfDay,
        weather: Weather
    ) -> Route:
        """Calculate walking route using pedestrian paths."""

        # Walking uses shortest distance
        distance_km = self._calculate_distance(start, destination)

        # Average walking speed
        walking_speed_kmh = 5.0

        # Adjust for weather
        if weather == Weather.RAINY:
            walking_speed_kmh *= 0.8  # Slower in rain
        elif weather == Weather.SNOWY:
            walking_speed_kmh *= 0.6  # Much slower in snow

        duration_minutes = (distance_km / walking_speed_kmh) * 60

        # Generate walking directions
        segments = [
            RouteSegment("Head north on Pedestrian Mall", distance_km * 0.3, duration_minutes * 0.3),
            RouteSegment("Turn right at Park Avenue", distance_km * 0.2, duration_minutes * 0.2),
            RouteSegment("Continue through Central Park", distance_km * 0.3, duration_minutes * 0.3),
            RouteSegment(f"Arrive at {destination.name}", distance_km * 0.2, duration_minutes * 0.2),
        ]

        return Route(
            segments=segments,
            total_distance_km=distance_km,
            total_duration_minutes=duration_minutes,
            transportation_mode=self.get_mode_name(),
            estimated_cost=0.0  # Walking is free!
        )

    def get_mode_name(self) -> str:
        return "Walking"

    def is_available(self, weather: Weather) -> bool:
        # Walking not recommended in snow
        return weather != Weather.SNOWY

    def _calculate_distance(self, start: Location, dest: Location) -> float:
        """Calculate shortest walking distance."""
        lat_diff = abs(start.latitude - dest.latitude)
        lon_diff = abs(start.longitude - dest.longitude)
        # Walking can take more direct routes
        return ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111 * 0.95


class BicycleRouteStrategy(RouteStrategy):
    """Strategy for bicycle navigation - bike lanes, moderate distance."""

    def __init__(self, use_bike_lanes_only: bool = False):
        self.use_bike_lanes_only = use_bike_lanes_only

    def calculate_route(
        self,
        start: Location,
        destination: Location,
        time_of_day: TimeOfDay,
        weather: Weather
    ) -> Route:
        """Calculate bicycle route preferring bike lanes."""

        distance_km = self._calculate_distance(start, destination)

        # Bike lanes might add some distance
        if self.use_bike_lanes_only:
            distance_km *= 1.1

        # Average cycling speed
        cycling_speed_kmh = 20.0

        # Adjust for weather
        if weather == Weather.RAINY:
            cycling_speed_kmh *= 0.7
        elif weather == Weather.SNOWY:
            cycling_speed_kmh *= 0.4

        duration_minutes = (distance_km / cycling_speed_kmh) * 60

        # Generate cycling directions
        segments = [
            RouteSegment("Take bike lane on River Road", distance_km * 0.4, duration_minutes * 0.4),
            RouteSegment("Continue on Greenway Trail", distance_km * 0.3, duration_minutes * 0.3),
            RouteSegment("Turn left onto Protected Bike Lane", distance_km * 0.2, duration_minutes * 0.2),
            RouteSegment(f"Arrive at {destination.name}", distance_km * 0.1, duration_minutes * 0.1),
        ]

        # Small cost for bike maintenance
        cost = distance_km * 0.02

        return Route(
            segments=segments,
            total_distance_km=distance_km,
            total_duration_minutes=duration_minutes,
            transportation_mode=self.get_mode_name(),
            estimated_cost=cost
        )

    def get_mode_name(self) -> str:
        return "Bicycle"

    def is_available(self, weather: Weather) -> bool:
        # Biking not safe in snow
        return weather != Weather.SNOWY

    def _calculate_distance(self, start: Location, dest: Location) -> float:
        """Calculate bicycle distance."""
        lat_diff = abs(start.latitude - dest.latitude)
        lon_diff = abs(start.longitude - dest.longitude)
        return ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111


class PublicTransitRouteStrategy(RouteStrategy):
    """Strategy for public transit - buses and trains."""

    def calculate_route(
        self,
        start: Location,
        destination: Location,
        time_of_day: TimeOfDay,
        weather: Weather
    ) -> Route:
        """Calculate public transit route with transfers."""

        # Transit routes are often longer due to fixed paths
        distance_km = self._calculate_distance(start, destination) * 1.3

        # Average transit speed including stops
        transit_speed_kmh = 30.0

        # Add waiting time based on time of day
        wait_time_minutes = 10
        if time_of_day == TimeOfDay.MORNING_RUSH or time_of_day == TimeOfDay.EVENING_RUSH:
            wait_time_minutes = 5  # More frequent service
            transit_speed_kmh *= 0.8  # Slower due to crowding
        elif time_of_day == TimeOfDay.NIGHT:
            wait_time_minutes = 20  # Less frequent
            transit_speed_kmh *= 1.1  # Faster, less stops

        travel_time = (distance_km / transit_speed_kmh) * 60
        duration_minutes = travel_time + wait_time_minutes

        # Generate transit directions
        segments = [
            RouteSegment(f"Walk to {start.name} Bus Stop", 0.3, 5),
            RouteSegment("Take Bus 42 toward Downtown (15 stops)", distance_km * 0.5, duration_minutes * 0.4),
            RouteSegment("Transfer to Metro Line A", 0.2, 3),
            RouteSegment("Take Metro to Central Station (8 stops)", distance_km * 0.4, duration_minutes * 0.3),
            RouteSegment(f"Walk to {destination.name}", 0.4, 7),
        ]

        # Calculate fare
        base_fare = 2.50
        transfer_fee = 0.50
        total_cost = base_fare + transfer_fee

        return Route(
            segments=segments,
            total_distance_km=distance_km,
            total_duration_minutes=duration_minutes,
            transportation_mode=self.get_mode_name(),
            estimated_cost=total_cost
        )

    def get_mode_name(self) -> str:
        return "Public Transit"

    def is_available(self, weather: Weather) -> bool:
        # Public transit works in all weather
        return True

    def _calculate_distance(self, start: Location, dest: Location) -> float:
        """Calculate transit distance."""
        lat_diff = abs(start.latitude - dest.latitude)
        lon_diff = abs(start.longitude - dest.longitude)
        return ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111


# ============================================================================
# Context Class
# ============================================================================

class Navigator:
    """
    Context class for navigation system.
    Uses RouteStrategy to calculate routes.
    """

    def __init__(self, strategy: RouteStrategy = None):
        self._strategy = strategy or CarRouteStrategy()
        self._current_weather = Weather.SUNNY
        self._current_time = TimeOfDay.MIDDAY

    def set_strategy(self, strategy: RouteStrategy) -> None:
        """Change navigation strategy at runtime."""
        self._strategy = strategy
        print(f"\nNavigation mode set to: {strategy.get_mode_name()}")

    def set_conditions(self, weather: Weather, time_of_day: TimeOfDay) -> None:
        """Set current weather and time conditions."""
        self._current_weather = weather
        self._current_time = time_of_day

    def navigate(self, start: Location, destination: Location) -> Route:
        """Calculate route using current strategy."""

        if not self._strategy.is_available(self._current_weather):
            print(f"\nWARNING: {self._strategy.get_mode_name()} not recommended in {self._current_weather.value} weather!")
            print("Consider choosing a different transportation mode.\n")

        print(f"\nCalculating route from {start.name} to {destination.name}")
        print(f"Conditions: {self._current_weather.value}, {self._current_time.value}")

        route = self._strategy.calculate_route(
            start, destination, self._current_time, self._current_weather
        )

        return route

    def compare_routes(self, start: Location, destination: Location) -> None:
        """Compare routes across all available transportation modes."""

        print("\n" + "=" * 70)
        print("COMPARING ALL TRANSPORTATION MODES")
        print("=" * 70)

        strategies = [
            CarRouteStrategy(),
            WalkRouteStrategy(),
            BicycleRouteStrategy(),
            PublicTransitRouteStrategy(),
        ]

        routes = []

        for strategy in strategies:
            if strategy.is_available(self._current_weather):
                self._strategy = strategy
                route = self._strategy.calculate_route(
                    start, destination, self._current_time, self._current_weather
                )
                routes.append(route)
            else:
                print(f"\n{strategy.get_mode_name()}: Not available in current weather")

        # Display comparison table
        print("\n" + "=" * 70)
        print("ROUTE COMPARISON SUMMARY")
        print("=" * 70)

        print(f"\n{'Mode':<20} {'Distance':<12} {'Duration':<15} {'Cost':<10}")
        print("-" * 70)

        for route in routes:
            hours = int(route.total_duration_minutes // 60)
            minutes = int(route.total_duration_minutes % 60)
            duration_str = f"{hours}h {minutes}m"

            print(f"{route.transportation_mode:<20} "
                  f"{route.total_distance_km:>6.2f} km    "
                  f"{duration_str:<15} "
                  f"${route.estimated_cost:>6.2f}")

        # Find best options
        fastest = min(routes, key=lambda r: r.total_duration_minutes)
        cheapest = min(routes, key=lambda r: r.estimated_cost)
        shortest = min(routes, key=lambda r: r.total_distance_km)

        print(f"\nRecommendations:")
        print(f"  Fastest: {fastest.transportation_mode} ({fastest.total_duration_minutes:.0f} minutes)")
        print(f"  Cheapest: {cheapest.transportation_mode} (${cheapest.estimated_cost:.2f})")
        print(f"  Shortest: {shortest.transportation_mode} ({shortest.total_distance_km:.2f} km)")


# ============================================================================
# Demonstration
# ============================================================================

def demonstrate_navigation_system():
    """Demonstrate the navigation system with different strategies."""

    print("=" * 70)
    print("NAVIGATION SYSTEM - STRATEGY PATTERN EXERCISE")
    print("=" * 70)

    # Define locations
    home = Location("Home", 37.7749, -122.4194)
    work = Location("Work", 37.7849, -122.4094)

    # Create navigator
    navigator = Navigator()

    # Set conditions
    navigator.set_conditions(Weather.SUNNY, TimeOfDay.MORNING_RUSH)

    # Test each transportation mode
    print("\n[TEST 1: Different Transportation Modes in Morning Rush]")
    print("=" * 70)

    modes = [
        CarRouteStrategy(),
        WalkRouteStrategy(),
        BicycleRouteStrategy(),
        PublicTransitRouteStrategy(),
    ]

    for mode in modes:
        navigator.set_strategy(mode)
        route = navigator.navigate(home, work)
        print(route)

    # Test weather impact
    print("\n[TEST 2: Impact of Weather on Different Modes]")
    print("=" * 70)

    for weather in [Weather.SUNNY, Weather.RAINY, Weather.SNOWY]:
        print(f"\n{'*' * 70}")
        print(f"Weather: {weather.value.upper()}")
        print('*' * 70)

        navigator.set_conditions(weather, TimeOfDay.MIDDAY)
        navigator.set_strategy(BicycleRouteStrategy())
        route = navigator.navigate(home, work)
        print(f"\nBicycle route - Duration: {route.total_duration_minutes:.0f} minutes")

    # Compare all routes
    print("\n[TEST 3: Route Comparison]")
    navigator.set_conditions(Weather.SUNNY, TimeOfDay.MIDDAY)
    navigator.compare_routes(home, work)


if __name__ == "__main__":
    demonstrate_navigation_system()

    print("\n" + "=" * 70)
    print("EXERCISE COMPLETE - KEY LEARNINGS")
    print("=" * 70)
    print("""
This exercise demonstrated:

1. Strategy Pattern Fundamentals:
   - Multiple algorithms (routing strategies) with same interface
   - Runtime strategy selection based on user choice
   - Each strategy encapsulates complex routing logic

2. Avoiding Conditionals:
   - No if/else chains for different transportation modes
   - Each mode is a separate class with its own logic
   - Easy to add new modes without modifying existing code

3. Context-Aware Strategies:
   - Strategies adapt to external conditions (weather, time)
   - Each strategy implements mode-specific behavior
   - Centralized route comparison logic

4. Real-World Application:
   - Similar to Google Maps, Apple Maps, Waze
   - Clean separation of concerns
   - Extensible design (easy to add: Scooter, Taxi, Carpool, etc.)

5. Benefits Over If/Else Approach:
   - Each transportation mode is independently testable
   - Adding new modes doesn't require modifying Navigator class
   - Mode-specific logic is encapsulated and maintainable
   - Follows Open/Closed Principle

Try extending this:
- Add RideShareStrategy (Uber/Lyft)
- Add ScooterStrategy (electric scooters)
- Add accessibility options
- Add real-time traffic API integration
- Add route preferences (scenic, safest, greenest)
    """)
