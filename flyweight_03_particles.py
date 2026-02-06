"""
Flyweight Pattern - Particle System

Demonstrates the Flyweight pattern in a game particle system where thousands
of particles (explosions, smoke, fire, etc.) need to be rendered efficiently.

This example shows:
- Managing thousands of short-lived objects efficiently
- Sharing particle properties (sprite, color, physics properties)
- Real-time performance optimization
- Dynamic object creation and destruction
"""

import sys
import random
import time
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class Vector2D:
    """Simple 2D vector for position and velocity."""
    x: float
    y: float

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        return Vector2D(self.x * scalar, self.y * scalar)


class ParticleProperties:
    """
    Flyweight: Stores intrinsic state (shared properties) for particles.

    Intrinsic state (shared):
    - sprite: Visual representation data
    - color: Particle color
    - mass: Particle mass (affects physics)
    - friction: Air resistance
    - lifespan: How long particles live (seconds)
    """

    def __init__(self, name: str, color: str, mass: float,
                 friction: float, lifespan: float):
        self.name = name
        self.color = color
        self.mass = mass
        self.friction = friction
        self.lifespan = lifespan

        # Simulate sprite/texture data (heavy resource)
        self.sprite_data = f"[Sprite data for {name} particle]" * 300
        self.shader_data = f"[Shader data for {name} rendering]" * 200

        print(f"  + Creating ParticleProperties: {name}")

    def render(self, position: Vector2D, velocity: Vector2D, age: float) -> str:
        """
        Render a particle with these properties.

        Args:
            position: Current position (extrinsic)
            velocity: Current velocity (extrinsic)
            age: Time since creation (extrinsic)
        """
        opacity = max(0.0, 1.0 - (age / self.lifespan))
        return (f"{self.name} particle ({self.color}) at "
                f"({position.x:.1f}, {position.y:.1f}), "
                f"velocity=({velocity.x:.1f}, {velocity.y:.1f}), "
                f"opacity={opacity:.2f}")

    def __sizeof__(self):
        """Calculate approximate memory size."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.name)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.mass)
        size += sys.getsizeof(self.friction)
        size += sys.getsizeof(self.lifespan)
        size += sys.getsizeof(self.sprite_data)
        size += sys.getsizeof(self.shader_data)
        return size


class ParticlePropertiesFactory:
    """
    Flyweight Factory: Manages and reuses ParticleProperties instances.
    """

    def __init__(self):
        self._properties: Dict[str, ParticleProperties] = {}

    def get_properties(self, name: str, color: str, mass: float,
                      friction: float, lifespan: float) -> ParticleProperties:
        """
        Get or create particle properties.

        In practice, you might use just 'name' as the key and look up
        the other properties from a config file.
        """
        key = name

        if key not in self._properties:
            self._properties[key] = ParticleProperties(
                name, color, mass, friction, lifespan
            )
        else:
            print(f"  ~ Reusing ParticleProperties: {name}")

        return self._properties[key]

    def get_properties_count(self) -> int:
        """Return the number of unique property sets."""
        return len(self._properties)

    def get_total_memory(self) -> int:
        """Calculate total memory used by all property objects."""
        return sum(prop.__sizeof__() for prop in self._properties.values())


class Particle:
    """
    Context: Represents a single particle instance.

    Extrinsic state (unique to each particle):
    - position: Current position
    - velocity: Current velocity
    - birth_time: When particle was created
    """

    def __init__(self, position: Vector2D, velocity: Vector2D,
                 properties: ParticleProperties, birth_time: float):
        self.position = position
        self.velocity = velocity
        self.properties = properties  # Reference to shared Flyweight
        self.birth_time = birth_time

    def update(self, current_time: float, delta_time: float):
        """Update particle physics."""
        # Apply friction
        friction_factor = 1.0 - (self.properties.friction * delta_time)
        self.velocity = self.velocity * friction_factor

        # Update position
        self.position = self.position + (self.velocity * delta_time)

    def is_alive(self, current_time: float) -> bool:
        """Check if particle should still exist."""
        age = current_time - self.birth_time
        return age < self.properties.lifespan

    def get_age(self, current_time: float) -> float:
        """Get particle age in seconds."""
        return current_time - self.birth_time

    def render(self, current_time: float) -> str:
        """Render this particle."""
        age = self.get_age(current_time)
        return self.properties.render(self.position, self.velocity, age)

    def __sizeof__(self):
        """Calculate approximate memory size."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.position)
        size += sys.getsizeof(self.velocity)
        size += sys.getsizeof(self.properties)  # Just the reference
        size += sys.getsizeof(self.birth_time)
        return size


class ParticleSystem:
    """
    Client: Manages a collection of particles using the Flyweight pattern.
    """

    def __init__(self):
        self.particles: List[Particle] = []
        self.properties_factory = ParticlePropertiesFactory()
        self.current_time = 0.0
        self.total_particles_created = 0

    def emit_particle(self, particle_type: str, position: Vector2D,
                     velocity: Vector2D, **properties_kwargs):
        """Emit a new particle."""
        props = self.properties_factory.get_properties(particle_type, **properties_kwargs)
        particle = Particle(position, velocity, props, self.current_time)
        self.particles.append(particle)
        self.total_particles_created += 1

    def emit_explosion(self, position: Vector2D, num_particles: int = 50):
        """Create an explosion effect with multiple particles."""
        for _ in range(num_particles):
            angle = random.uniform(0, 6.28)  # 0 to 2π
            speed = random.uniform(50, 200)
            velocity = Vector2D(
                speed * random.uniform(-1, 1),
                speed * random.uniform(-1, 1)
            )

            particle_types = [
                ("fire", "orange", 0.5, 0.8, 1.0),
                ("spark", "yellow", 0.3, 0.95, 0.5),
                ("smoke", "gray", 0.2, 0.6, 2.0),
            ]

            ptype, color, mass, friction, lifespan = random.choice(particle_types)
            self.emit_particle(
                ptype, position, velocity,
                color=color, mass=mass, friction=friction, lifespan=lifespan
            )

    def emit_smoke(self, position: Vector2D, num_particles: int = 30):
        """Create a smoke effect."""
        for _ in range(num_particles):
            velocity = Vector2D(
                random.uniform(-20, 20),
                random.uniform(-50, -10)  # Rise upward
            )
            self.emit_particle(
                "smoke", position, velocity,
                color="gray", mass=0.1, friction=0.5, lifespan=3.0
            )

    def update(self, delta_time: float):
        """Update all particles and remove dead ones."""
        self.current_time += delta_time

        # Update living particles
        for particle in self.particles:
            particle.update(self.current_time, delta_time)

        # Remove dead particles
        self.particles = [p for p in self.particles if p.is_alive(self.current_time)]

    def render(self, max_display: int = 5):
        """Render particles (show sample)."""
        print(f"\n=== Rendering Particles ({len(self.particles)} active) ===")
        for particle in self.particles[:max_display]:
            print(f"  {particle.render(self.current_time)}")
        if len(self.particles) > max_display:
            print(f"  ... and {len(self.particles) - max_display} more particles")

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        particle_memory = sum(p.__sizeof__() for p in self.particles)
        properties_memory = self.properties_factory.get_total_memory()
        total_memory = particle_memory + properties_memory

        print(f"\n=== Memory Statistics (WITH Flyweight) ===")
        print(f"Active particles: {len(self.particles)}")
        print(f"Total particles created: {self.total_particles_created}")
        print(f"Unique property types: {self.properties_factory.get_properties_count()}")
        print(f"Particle objects memory: {particle_memory:,} bytes ({particle_memory / 1024:.2f} KB)")
        print(f"Properties objects memory: {properties_memory:,} bytes ({properties_memory / 1024:.2f} KB)")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        if len(self.particles) > 0:
            print(f"Average memory per particle: {total_memory / len(self.particles):.2f} bytes")

        return total_memory


# ============================================================================
# WITHOUT FLYWEIGHT (For Comparison)
# ============================================================================

class ParticleWithoutFlyweight:
    """Particle that stores all properties (no sharing)."""

    def __init__(self, position: Vector2D, velocity: Vector2D, birth_time: float,
                 name: str, color: str, mass: float, friction: float, lifespan: float):
        self.position = position
        self.velocity = velocity
        self.birth_time = birth_time
        self.name = name
        self.color = color
        self.mass = mass
        self.friction = friction
        self.lifespan = lifespan

        # Each particle stores its own sprite and shader data (wasteful!)
        self.sprite_data = f"[Sprite data for {name} particle]" * 300
        self.shader_data = f"[Shader data for {name} rendering]" * 200

    def update(self, current_time: float, delta_time: float):
        friction_factor = 1.0 - (self.friction * delta_time)
        self.velocity = self.velocity * friction_factor
        self.position = self.position + (self.velocity * delta_time)

    def is_alive(self, current_time: float) -> bool:
        age = current_time - self.birth_time
        return age < self.lifespan

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.position)
        size += sys.getsizeof(self.velocity)
        size += sys.getsizeof(self.birth_time)
        size += sys.getsizeof(self.name)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.mass)
        size += sys.getsizeof(self.friction)
        size += sys.getsizeof(self.lifespan)
        size += sys.getsizeof(self.sprite_data)
        size += sys.getsizeof(self.shader_data)
        return size


class ParticleSystemWithoutFlyweight:
    """Particle system that doesn't use the Flyweight pattern."""

    def __init__(self):
        self.particles: List[ParticleWithoutFlyweight] = []
        self.current_time = 0.0

    def emit_particle(self, name: str, position: Vector2D, velocity: Vector2D,
                     color: str, mass: float, friction: float, lifespan: float):
        particle = ParticleWithoutFlyweight(
            position, velocity, self.current_time,
            name, color, mass, friction, lifespan
        )
        self.particles.append(particle)

    def emit_explosion(self, position: Vector2D, num_particles: int = 50):
        for _ in range(num_particles):
            velocity = Vector2D(
                random.uniform(-200, 200),
                random.uniform(-200, 200)
            )
            particle_types = [
                ("fire", "orange", 0.5, 0.8, 1.0),
                ("spark", "yellow", 0.3, 0.95, 0.5),
                ("smoke", "gray", 0.2, 0.6, 2.0),
            ]
            ptype, color, mass, friction, lifespan = random.choice(particle_types)
            self.emit_particle(ptype, position, velocity, color, mass, friction, lifespan)

    def update(self, delta_time: float):
        self.current_time += delta_time
        for particle in self.particles:
            particle.update(self.current_time, delta_time)
        self.particles = [p for p in self.particles if p.is_alive(self.current_time)]

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        total_memory = sum(p.__sizeof__() for p in self.particles)

        print(f"\n=== Memory Statistics (WITHOUT Flyweight) ===")
        print(f"Active particles: {len(self.particles)}")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        if len(self.particles) > 0:
            print(f"Average memory per particle: {total_memory / len(self.particles):.2f} bytes")

        return total_memory


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_particle_system():
    """Demonstrate the Flyweight pattern with particle system."""

    print("=" * 70)
    print("FLYWEIGHT PATTERN - PARTICLE SYSTEM")
    print("=" * 70)

    random.seed(42)  # For reproducible results

    # Create particle system WITH Flyweight pattern
    print("\n" + "=" * 70)
    print("PARTICLE SYSTEM WITH FLYWEIGHT PATTERN")
    print("=" * 70)

    ps = ParticleSystem()

    # Create multiple explosions
    print("\nCreating explosion effects...")
    ps.emit_explosion(Vector2D(100, 100), num_particles=200)
    ps.emit_explosion(Vector2D(300, 150), num_particles=200)
    ps.emit_explosion(Vector2D(500, 200), num_particles=200)

    # Create smoke effects
    print("\nCreating smoke effects...")
    ps.emit_smoke(Vector2D(200, 300), num_particles=150)
    ps.emit_smoke(Vector2D(400, 350), num_particles=150)

    print(f"\nTotal particles created: {ps.total_particles_created}")
    print(f"Active particles: {len(ps.particles)}")

    ps.render(max_display=3)
    memory_with = ps.get_memory_stats()

    # Simulate some updates
    print("\n" + "=" * 70)
    print("SIMULATING PARTICLE UPDATES")
    print("=" * 70)

    for i in range(3):
        ps.update(0.1)  # 0.1 second timestep
        print(f"\nAfter {(i+1) * 0.1:.1f} seconds: {len(ps.particles)} active particles")

    # Create particle system WITHOUT Flyweight pattern
    print("\n" + "=" * 70)
    print("PARTICLE SYSTEM WITHOUT FLYWEIGHT PATTERN (For Comparison)")
    print("=" * 70)

    random.seed(42)  # Same random sequence

    ps_no_flyweight = ParticleSystemWithoutFlyweight()

    # Create same effects
    ps_no_flyweight.emit_explosion(Vector2D(100, 100), num_particles=200)
    ps_no_flyweight.emit_explosion(Vector2D(300, 150), num_particles=200)
    ps_no_flyweight.emit_explosion(Vector2D(500, 200), num_particles=200)
    ps_no_flyweight.emit_smoke(Vector2D(200, 300), num_particles=150)
    ps_no_flyweight.emit_smoke(Vector2D(400, 350), num_particles=150)

    memory_without = ps_no_flyweight.get_memory_stats()

    # Calculate savings
    print("\n" + "=" * 70)
    print("MEMORY SAVINGS ANALYSIS")
    print("=" * 70)

    savings = memory_without - memory_with
    savings_percent = (savings / memory_without) * 100

    print(f"Memory with Flyweight: {memory_with:,} bytes ({memory_with / 1024:.2f} KB)")
    print(f"Memory without Flyweight: {memory_without:,} bytes ({memory_without / 1024:.2f} KB)")
    print(f"Memory saved: {savings:,} bytes ({savings / 1024:.2f} KB)")
    print(f"Percentage saved: {savings_percent:.1f}%")
    print(f"Space efficiency: {memory_without / memory_with:.2f}x more efficient")

    # Performance implications
    print("\n" + "=" * 70)
    print("PERFORMANCE IMPLICATIONS")
    print("=" * 70)

    particle_size_with = ps.particles[0].__sizeof__() if ps.particles else 0
    particle_size_without = ps_no_flyweight.particles[0].__sizeof__() if ps_no_flyweight.particles else 0

    print(f"Size per particle with Flyweight: {particle_size_with} bytes")
    print(f"Size per particle without Flyweight: {particle_size_without} bytes")
    print(f"\nWith 10,000 active particles:")
    print(f"  - WITH Flyweight: ~{particle_size_with * 10000 / 1024 / 1024:.2f} MB")
    print(f"  - WITHOUT Flyweight: ~{particle_size_without * 10000 / 1024 / 1024:.2f} MB")
    print(f"\nBenefits:")
    print(f"  - Reduced memory usage -> less garbage collection")
    print(f"  - Better cache locality -> faster access")
    print(f"  - Can support more simultaneous particles")
    print(f"  - Lower memory bandwidth requirements")

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("1. Particle properties (sprites, shaders) are shared among many particles")
    print("2. Only position, velocity, and timing are unique per particle")
    print(f"3. {ps.total_particles_created} particles share only {ps.properties_factory.get_properties_count()} property objects")
    print("4. Critical for real-time systems with thousands of objects")
    print("5. Memory savings enable more dramatic visual effects")
    print("6. Reduced memory allocation improves frame rates")


if __name__ == "__main__":
    demonstrate_particle_system()
