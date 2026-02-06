"""
FACADE PATTERN - Home Theater System

This is the classic Facade example: a home theater with multiple
subsystems (projector, sound, media player, lights, screen) that
need to be coordinated for different scenarios like watching a movie.

The HomeTheaterFacade provides simple methods like watch_movie()
that orchestrate all the complex subsystem interactions.
"""


# ============================================================
# SUBSYSTEMS
# ============================================================

class Projector:
    def __init__(self):
        self.is_on = False
        self.input_source = None
        self.resolution = "1080p"

    def on(self):
        self.is_on = True
        print("[Projector] Warming up...")

    def off(self):
        self.is_on = False
        print("[Projector] Cooling down and shutting off")

    def set_input(self, source: str):
        self.input_source = source
        print(f"[Projector] Input set to: {source}")

    def wide_screen_mode(self):
        self.resolution = "4K Widescreen"
        print(f"[Projector] Widescreen mode ({self.resolution})")

    def standard_mode(self):
        self.resolution = "1080p"
        print(f"[Projector] Standard mode ({self.resolution})")


class SoundSystem:
    def __init__(self):
        self.is_on = False
        self.volume = 0
        self.mode = "stereo"

    def on(self):
        self.is_on = True
        print("[Sound] Powering on amplifier")

    def off(self):
        self.is_on = False
        print("[Sound] Shutting down amplifier")

    def set_volume(self, level: int):
        self.volume = max(0, min(100, level))
        print(f"[Sound] Volume set to {self.volume}")

    def surround_mode(self):
        self.mode = "surround 7.1"
        print(f"[Sound] Surround sound mode activated")

    def stereo_mode(self):
        self.mode = "stereo"
        print("[Sound] Stereo mode activated")

    def mute(self):
        print("[Sound] Muted")
        self.volume = 0


class MediaPlayer:
    def __init__(self):
        self.is_on = False
        self.current_media = None
        self.is_playing = False

    def on(self):
        self.is_on = True
        print("[Player] Starting up")

    def off(self):
        self.is_on = False
        self.is_playing = False
        print("[Player] Shutting down")

    def play(self, media: str):
        self.current_media = media
        self.is_playing = True
        print(f"[Player] Playing: {media}")

    def pause(self):
        self.is_playing = False
        print(f"[Player] Paused: {self.current_media}")

    def resume(self):
        self.is_playing = True
        print(f"[Player] Resumed: {self.current_media}")

    def stop(self):
        self.is_playing = False
        self.current_media = None
        print("[Player] Stopped")


class TheaterLights:
    def __init__(self):
        self.brightness = 100

    def on(self):
        self.brightness = 100
        print(f"[Lights] On at {self.brightness}%")

    def off(self):
        self.brightness = 0
        print("[Lights] Off")

    def dim(self, level: int):
        self.brightness = max(0, min(100, level))
        print(f"[Lights] Dimmed to {self.brightness}%")


class Screen:
    def __init__(self):
        self.is_down = False

    def down(self):
        self.is_down = True
        print("[Screen] Lowering motorized screen")

    def up(self):
        self.is_down = False
        print("[Screen] Raising motorized screen")


class StreamingService:
    def __init__(self):
        self.logged_in = False
        self.service = None

    def connect(self, service: str):
        self.service = service
        self.logged_in = True
        print(f"[Streaming] Connected to {service}")

    def disconnect(self):
        print(f"[Streaming] Disconnected from {self.service}")
        self.logged_in = False
        self.service = None

    def search(self, title: str) -> str:
        print(f"[Streaming] Searching for: {title}")
        return f"{title} (HD)"


# ============================================================
# FACADE
# ============================================================

class HomeTheaterFacade:
    """
    Facade that provides simple methods for complex home theater operations.
    Instead of managing 6+ subsystems manually, clients call one method.
    """

    def __init__(self):
        self.projector = Projector()
        self.sound = SoundSystem()
        self.player = MediaPlayer()
        self.lights = TheaterLights()
        self.screen = Screen()
        self.streaming = StreamingService()

    def watch_movie(self, movie: str):
        """One method to set up everything for movie watching"""
        print("\n" + "=" * 60)
        print(f"  MOVIE MODE: {movie}")
        print("=" * 60)

        print("\nSetting up theater...")
        self.lights.dim(10)
        self.screen.down()
        self.projector.on()
        self.projector.wide_screen_mode()
        self.projector.set_input("HDMI 1")
        self.sound.on()
        self.sound.surround_mode()
        self.sound.set_volume(50)
        self.player.on()
        self.player.play(movie)

        print(f"\nEnjoy the movie!")

    def watch_streaming(self, service: str, title: str):
        """Set up for streaming content"""
        print("\n" + "=" * 60)
        print(f"  STREAMING MODE: {title} on {service}")
        print("=" * 60)

        print("\nSetting up streaming...")
        self.lights.dim(15)
        self.screen.down()
        self.projector.on()
        self.projector.wide_screen_mode()
        self.projector.set_input("Streaming")
        self.sound.on()
        self.sound.surround_mode()
        self.sound.set_volume(45)
        self.streaming.connect(service)
        found = self.streaming.search(title)
        self.player.on()
        self.player.play(found)

        print(f"\nEnjoy the show!")

    def listen_to_music(self, playlist: str):
        """Set up for music listening (no video)"""
        print("\n" + "=" * 60)
        print(f"  MUSIC MODE: {playlist}")
        print("=" * 60)

        print("\nSetting up for music...")
        self.lights.dim(40)
        self.sound.on()
        self.sound.stereo_mode()
        self.sound.set_volume(35)
        self.player.on()
        self.player.play(playlist)

        print(f"\nEnjoy the music!")

    def game_mode(self):
        """Set up for gaming"""
        print("\n" + "=" * 60)
        print("  GAME MODE")
        print("=" * 60)

        print("\nSetting up for gaming...")
        self.lights.dim(30)
        self.screen.down()
        self.projector.on()
        self.projector.standard_mode()
        self.projector.set_input("HDMI 2")
        self.sound.on()
        self.sound.surround_mode()
        self.sound.set_volume(40)

        print(f"\nReady to game!")

    def end_session(self):
        """Shut everything down in proper order"""
        print("\n" + "=" * 60)
        print("  SHUTTING DOWN")
        print("=" * 60)

        print("\nShutting down theater...")
        self.player.stop()
        self.player.off()
        if self.streaming.logged_in:
            self.streaming.disconnect()
        self.sound.off()
        self.projector.off()
        self.screen.up()
        self.lights.on()

        print("\nGoodnight!")


# ============================================================
# CLIENT CODE - Comparison
# ============================================================

def without_facade():
    """Show what clients must do WITHOUT the facade"""
    print("\n" + "=" * 60)
    print("WITHOUT FACADE - Manual setup to watch a movie:")
    print("=" * 60)
    print("""
    lights = TheaterLights()
    screen = Screen()
    projector = Projector()
    sound = SoundSystem()
    player = MediaPlayer()

    lights.dim(10)             # Step 1
    screen.down()              # Step 2
    projector.on()             # Step 3
    projector.wide_screen_mode()  # Step 4
    projector.set_input("HDMI 1") # Step 5
    sound.on()                 # Step 6
    sound.surround_mode()      # Step 7
    sound.set_volume(50)       # Step 8
    player.on()                # Step 9
    player.play("The Matrix")  # Step 10

    # 10 steps! And don't forget the order matters!
    # And shutting down is another 8+ steps...
    """)


def with_facade():
    """Show how simple it is WITH the facade"""
    print("=" * 60)
    print("WITH FACADE - Same result, one method call:")
    print("=" * 60)
    print("""
    theater = HomeTheaterFacade()
    theater.watch_movie("The Matrix")  # That's it!
    theater.end_session()              # Clean shutdown
    """)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Facade Pattern - Home Theater System")
    print("=" * 70)

    # Show the problem and solution
    without_facade()
    with_facade()

    # Live demonstration
    theater = HomeTheaterFacade()

    # Watch a movie
    theater.watch_movie("The Matrix")
    theater.end_session()

    # Stream a show
    theater.watch_streaming("Netflix", "Stranger Things")
    theater.end_session()

    # Listen to music
    theater.listen_to_music("Chill Vibes Playlist")
    theater.end_session()

    # Game mode
    theater.game_mode()
    theater.end_session()

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. SIMPLIFIED INTERFACE:
   - watch_movie() replaces 10+ manual steps
   - end_session() handles proper shutdown order
   - Client doesn't need to know subsystem details

2. SUBSYSTEM COORDINATION:
   - Facade knows the correct order of operations
   - Handles dependencies between subsystems
   - Centralizes error-prone setup logic

3. MULTIPLE SCENARIOS:
   - watch_movie() - full cinema experience
   - listen_to_music() - audio only, no projector
   - game_mode() - low latency settings
   - Each scenario configures subsystems differently

4. SUBSYSTEMS STILL ACCESSIBLE:
   - Facade doesn't hide subsystems
   - Power users can still access them directly
   - theater.sound.set_volume(70) still works

5. REAL-WORLD EXAMPLES:
   - Smart home systems (Alexa, Google Home scenes)
   - Car ignition (one key, many subsystems)
   - Computer startup (power button = facade)
   - Django's ORM (simple API over complex SQL)
""")
