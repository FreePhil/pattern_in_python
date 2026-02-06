"""
Facade Pattern - Basic Example: Home Theater System

The Facade pattern provides a simplified interface to a complex subsystem.
It wraps multiple complex subsystems and provides a unified, easy-to-use interface.

Key Benefits:
- Simplifies complex subsystems
- Reduces dependencies between clients and subsystems
- Promotes loose coupling
- Makes subsystems easier to use and understand

Real-world analogy: A universal remote control that orchestrates multiple
devices (TV, sound system, lights, etc.) with single buttons.
"""


# Complex Subsystems
class Amplifier:
    """Audio amplifier subsystem"""

    def __init__(self):
        self.volume = 5
        self.is_on = False

    def on(self):
        self.is_on = True
        print("Amplifier: Powering on")

    def off(self):
        self.is_on = False
        print("Amplifier: Powering off")

    def set_volume(self, level):
        self.volume = level
        print(f"Amplifier: Setting volume to {level}")

    def set_surround_sound(self):
        print("Amplifier: Setting surround sound mode (5.1)")


class DVDPlayer:
    """DVD player subsystem"""

    def __init__(self):
        self.current_movie = None
        self.is_on = False

    def on(self):
        self.is_on = True
        print("DVD Player: Powering on")

    def off(self):
        self.is_on = False
        print("DVD Player: Powering off")

    def play(self, movie):
        self.current_movie = movie
        print(f"DVD Player: Playing '{movie}'")

    def stop(self):
        print(f"DVD Player: Stopping '{self.current_movie}'")
        self.current_movie = None

    def eject(self):
        print("DVD Player: Ejecting disc")


class Projector:
    """Projector subsystem"""

    def __init__(self):
        self.is_on = False
        self.input_source = None

    def on(self):
        self.is_on = True
        print("Projector: Powering on")

    def off(self):
        self.is_on = False
        print("Projector: Powering off")

    def set_input(self, source):
        self.input_source = source
        print(f"Projector: Setting input to {source}")

    def wide_screen_mode(self):
        print("Projector: Setting wide screen mode (16:9)")


class TheaterLights:
    """Theater lighting subsystem"""

    def __init__(self):
        self.brightness = 100

    def dim(self, level):
        self.brightness = level
        print(f"Theater Lights: Dimming to {level}%")

    def on(self):
        self.brightness = 100
        print("Theater Lights: Turning on (100%)")


class Screen:
    """Projection screen subsystem"""

    def __init__(self):
        self.is_down = False

    def down(self):
        self.is_down = True
        print("Screen: Lowering screen")

    def up(self):
        self.is_down = False
        print("Screen: Raising screen")


class PopcornPopper:
    """Popcorn maker subsystem"""

    def __init__(self):
        self.is_on = False

    def on(self):
        self.is_on = True
        print("Popcorn Popper: Starting")

    def off(self):
        self.is_on = False
        print("Popcorn Popper: Shutting down")

    def pop(self):
        print("Popcorn Popper: Popping popcorn!")


# FACADE - Simplified Interface
class HomeTheaterFacade:
    """
    Facade that provides simple methods to control the entire home theater system.
    Hides the complexity of managing multiple subsystems.
    """

    def __init__(self, amplifier, dvd_player, projector, lights, screen, popper):
        self.amp = amplifier
        self.dvd = dvd_player
        self.projector = projector
        self.lights = lights
        self.screen = screen
        self.popper = popper

    def watch_movie(self, movie):
        """
        Single method to set up everything needed to watch a movie.
        Without facade, client would need to call 10+ methods!
        """
        print("\n=== Get ready to watch a movie... ===\n")

        self.popper.on()
        self.popper.pop()
        self.lights.dim(10)
        self.screen.down()
        self.projector.on()
        self.projector.wide_screen_mode()
        self.projector.set_input("DVD")
        self.amp.on()
        self.amp.set_volume(5)
        self.amp.set_surround_sound()
        self.dvd.on()
        self.dvd.play(movie)

        print("\n=== Enjoy your movie! ===\n")

    def end_movie(self):
        """Single method to shut down everything after the movie."""
        print("\n=== Shutting down movie theater... ===\n")

        self.popper.off()
        self.lights.on()
        self.screen.up()
        self.projector.off()
        self.amp.off()
        self.dvd.stop()
        self.dvd.eject()
        self.dvd.off()

        print("\n=== Movie theater shut down complete ===\n")

    def listen_to_music(self, source):
        """Another convenient high-level operation."""
        print("\n=== Setting up music system... ===\n")

        self.lights.on()
        self.amp.on()
        self.amp.set_volume(3)
        self.projector.off()
        print(f"Music System: Playing from {source}")

        print("\n=== Enjoy your music! ===\n")


def demonstrate_without_facade():
    """Show the complexity without using the facade."""
    print("\n" + "=" * 70)
    print("WITHOUT FACADE - Client must manage all subsystems directly")
    print("=" * 70)

    # Client needs to know about all subsystems
    amp = Amplifier()
    dvd = DVDPlayer()
    projector = Projector()
    lights = TheaterLights()
    screen = Screen()
    popper = PopcornPopper()

    print("\nClient: I want to watch a movie (must call 11 methods!)...")

    # Client must call many methods in correct order
    popper.on()
    popper.pop()
    lights.dim(10)
    screen.down()
    projector.on()
    projector.wide_screen_mode()
    projector.set_input("DVD")
    amp.on()
    amp.set_volume(5)
    amp.set_surround_sound()
    dvd.on()
    dvd.play("The Matrix")

    print("\n...Done! (That was tedious)")


def demonstrate_with_facade():
    """Show the simplicity when using the facade."""
    print("\n" + "=" * 70)
    print("WITH FACADE - Client uses simple interface")
    print("=" * 70)

    # Create subsystems
    amp = Amplifier()
    dvd = DVDPlayer()
    projector = Projector()
    lights = TheaterLights()
    screen = Screen()
    popper = PopcornPopper()

    # Create facade
    home_theater = HomeTheaterFacade(amp, dvd, projector, lights, screen, popper)

    # Client just calls one simple method!
    print("\nClient: I want to watch a movie (call ONE method!)...")
    home_theater.watch_movie("The Matrix")

    # Similarly simple to end the movie
    print("\nClient: Movie's over (call ONE method!)...")
    home_theater.end_movie()

    # Another high-level operation
    print("\nClient: Now let's listen to music (call ONE method!)...")
    home_theater.listen_to_music("Spotify")


def main():
    """Compare using complex subsystems with and without facade."""

    print("\n" + "=" * 70)
    print("FACADE PATTERN - HOME THEATER SYSTEM EXAMPLE")
    print("=" * 70)

    # Show the problem: complex subsystem interaction
    demonstrate_without_facade()

    # Show the solution: facade simplifies everything
    demonstrate_with_facade()

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("""
Without Facade:
- Client must know about 6 different subsystems
- Client must call 11+ methods in correct order
- Client is tightly coupled to all subsystems
- Easy to make mistakes in the sequence
- Difficult to maintain and modify

With Facade:
- Client only knows about the facade
- Client calls ONE simple method
- Client is decoupled from subsystems
- Correct sequence guaranteed by facade
- Easy to add new high-level operations
- Subsystems can change without affecting client

The facade doesn't eliminate complexity - it just moves it to a single
place where it can be managed properly.
    """)


if __name__ == "__main__":
    main()
