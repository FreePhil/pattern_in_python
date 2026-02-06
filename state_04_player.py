"""
STATE PATTERN - Media Player Example

Scenario: A media player that can play, pause, and stop.
The same button press behaves differently depending on the state.

States:
- Stopped: Play starts playback
- Playing: Pause pauses, Stop stops
- Paused: Play resumes, Stop stops
"""

import time


# ============================================================
# STATE INTERFACE
# ============================================================

class PlayerState:
    """Base state for media player"""
    def play(self, player):
        raise NotImplementedError()

    def pause(self, player):
        raise NotImplementedError()

    def stop(self, player):
        raise NotImplementedError()

    def next_track(self, player):
        raise NotImplementedError()

    def previous_track(self, player):
        raise NotImplementedError()

    def get_status(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE STATES
# ============================================================

class StoppedState(PlayerState):
    """Player is stopped"""
    def play(self, player):
        if not player.playlist:
            print("❌ No tracks in playlist!")
            return

        print(f"▶️  Playing: {player.get_current_track()}")
        player.set_state(PlayingState())

    def pause(self, player):
        print("⏸️  Already stopped (same as paused).")

    def stop(self, player):
        print("⏹️  Already stopped!")

    def next_track(self, player):
        if not player.playlist:
            print("❌ No tracks in playlist!")
            return

        player.next_track_index()
        print(f"⏭️  Skipped to: {player.get_current_track()}")

    def previous_track(self, player):
        if not player.playlist:
            print("❌ No tracks in playlist!")
            return

        player.previous_track_index()
        print(f"⏮️  Back to: {player.get_current_track()}")

    def get_status(self):
        return "⏹️  STOPPED"


class PlayingState(PlayerState):
    """Player is playing"""
    def play(self, player):
        print("▶️  Already playing!")

    def pause(self, player):
        print(f"⏸️  Paused: {player.get_current_track()}")
        player.set_state(PausedState())

    def stop(self, player):
        print(f"⏹️  Stopped: {player.get_current_track()}")
        player.set_state(StoppedState())

    def next_track(self, player):
        player.next_track_index()
        print(f"⏭️  Now playing: {player.get_current_track()}")

    def previous_track(self, player):
        player.previous_track_index()
        print(f"⏮️  Now playing: {player.get_current_track()}")

    def get_status(self):
        return "▶️  PLAYING"


class PausedState(PlayerState):
    """Player is paused"""
    def play(self, player):
        print(f"▶️  Resuming: {player.get_current_track()}")
        player.set_state(PlayingState())

    def pause(self, player):
        print("⏸️  Already paused!")

    def stop(self, player):
        print(f"⏹️  Stopped: {player.get_current_track()}")
        player.set_state(StoppedState())

    def next_track(self, player):
        player.next_track_index()
        print(f"⏭️  Paused at: {player.get_current_track()}")

    def previous_track(self, player):
        player.previous_track_index()
        print(f"⏮️  Paused at: {player.get_current_track()}")

    def get_status(self):
        return "⏸️  PAUSED"


# ============================================================
# CONTEXT
# ============================================================

class MediaPlayer:
    """Media player (Context)"""
    def __init__(self):
        self._state = StoppedState()
        self.playlist = []
        self.current_index = 0

    def set_state(self, state):
        """Change state"""
        self._state = state

    def add_track(self, track):
        """Add track to playlist"""
        self.playlist.append(track)

    def get_current_track(self):
        """Get current track"""
        if not self.playlist:
            return "No track"
        return self.playlist[self.current_index]

    def next_track_index(self):
        """Move to next track"""
        if self.playlist:
            self.current_index = (self.current_index + 1) % len(self.playlist)

    def previous_track_index(self):
        """Move to previous track"""
        if self.playlist:
            self.current_index = (self.current_index - 1) % len(self.playlist)

    # Delegate to state
    def play(self):
        self._state.play(self)

    def pause(self):
        self._state.pause(self)

    def stop(self):
        self._state.stop(self)

    def next_track(self):
        self._state.next_track(self)

    def previous_track(self):
        self._state.previous_track(self)

    def get_status(self):
        return self._state.get_status()

    def show_info(self):
        """Display player info"""
        print(f"\n{'='*50}")
        print(f"Status: {self.get_status()}")
        print(f"Track: {self.get_current_track()}")
        print(f"Playlist: {len(self.playlist)} tracks")
        print(f"{'='*50}")


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("       State Pattern - Media Player Example")
    print("="*60)

    # Create player and add tracks
    player = MediaPlayer()
    tracks = [
        "Song 1 - Artist A",
        "Song 2 - Artist B",
        "Song 3 - Artist C",
        "Song 4 - Artist D",
    ]

    for track in tracks:
        player.add_track(track)

    player.show_info()

    # Scenario 1: Play from stopped
    print("\n" + "="*60)
    print("SCENARIO 1: Play from Stopped")
    print("="*60)
    player.play()
    player.show_info()

    # Scenario 2: Pause while playing
    print("\n" + "="*60)
    print("SCENARIO 2: Pause while Playing")
    print("="*60)
    player.pause()
    player.show_info()

    # Scenario 3: Resume from pause
    print("\n" + "="*60)
    print("SCENARIO 3: Resume from Pause")
    print("="*60)
    player.play()
    player.show_info()

    # Scenario 4: Next track while playing
    print("\n" + "="*60)
    print("SCENARIO 4: Next Track while Playing")
    print("="*60)
    player.next_track()
    player.show_info()

    # Scenario 5: Pause and skip
    print("\n" + "="*60)
    print("SCENARIO 5: Pause and Skip Tracks")
    print("="*60)
    player.pause()
    player.next_track()
    player.next_track()
    player.show_info()

    # Scenario 6: Stop
    print("\n" + "="*60)
    print("SCENARIO 6: Stop Player")
    print("="*60)
    player.stop()
    player.show_info()

    # Scenario 7: Try various operations when stopped
    print("\n" + "="*60)
    print("SCENARIO 7: Operations when Stopped")
    print("="*60)
    player.pause()  # Already stopped
    player.stop()   # Already stopped
    player.next_track()  # Can skip when stopped
    player.play()   # Start playing again

    # Scenario 8: Rapid state changes
    print("\n\n" + "="*60)
    print("SCENARIO 8: Rapid State Changes")
    print("="*60)
    print("\nSimulating button presses:")
    actions = [
        ("Play", lambda: player.play()),
        ("Pause", lambda: player.pause()),
        ("Play", lambda: player.play()),
        ("Next", lambda: player.next_track()),
        ("Pause", lambda: player.pause()),
        ("Previous", lambda: player.previous_track()),
        ("Play", lambda: player.play()),
        ("Stop", lambda: player.stop()),
    ]

    for i, (action, func) in enumerate(actions, 1):
        print(f"\n{i}. Pressing {action} button:")
        func()
        time.sleep(0.3)  # Small delay for readability

    player.show_info()

    print("\n\n" + "="*60)
    print("🔑 STATE TRANSITION DIAGRAM:")
    print("="*60)
    print("""
         ┌──────────┐
         │ Stopped  │
         └─────┬────┘
               │ play()
               ▼
         ┌──────────┐
    ┌───│ Playing  │◄──┐
    │   └─────┬────┘   │
    │         │ pause()│ play()
    │         ▼        │
    │   ┌──────────┐   │
    └──▶│  Paused  │───┘
        └─────┬────┘
              │ stop()
              ▼
        ┌──────────┐
        │ Stopped  │
        └──────────┘
    """)

    print("\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. STATE-DEPENDENT BEHAVIOR:
   - Play button: Starts/Resumes depending on state
   - Pause button: Pauses only when playing
   - Stop button: Always goes to stopped state

2. ENCAPSULATION:
   ✓ Each state knows what to do
   ✓ Player doesn't need if/else for state checking
   ✓ Easy to add new states (e.g., Buffering, Error)

3. BENEFITS:
   ✓ Clean separation of state logic
   ✓ Easy to understand state transitions
   ✓ Easy to test each state independently
   ✓ Follows Single Responsibility Principle

4. REAL-WORLD APPLICATIONS:
   - Music players (Spotify, iTunes)
   - Video players (YouTube, Netflix)
   - Audio recorders
   - Game character states (idle, walking, jumping, attacking)

5. WITHOUT STATE PATTERN:
   def play(self):
       if self.state == "stopped":
           # start playing
       elif self.state == "playing":
           # already playing
       elif self.state == "paused":
           # resume playing
   # Repeated in every method! 😵
""")
