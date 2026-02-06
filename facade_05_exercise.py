"""
Facade Pattern - Exercise: Smart Home System

OBJECTIVE:
Create a SmartHomeFacade that simplifies controlling multiple smart home
subsystems including lighting, climate control, security, and entertainment.

REQUIREMENTS:
1. Implement subsystems for:
   - Smart Lighting (multiple rooms, brightness, color)
   - Climate Control (thermostat, HVAC, fans)
   - Security System (locks, cameras, alarm, sensors)
   - Entertainment System (TV, speakers, streaming)

2. Create a SmartHomeFacade with methods:
   - leave_home(): Secure house and optimize energy
   - arrive_home(): Welcome routine with lights, climate, etc.
   - movie_mode(): Optimize environment for watching movies
   - sleep_mode(): Night time routine
   - party_mode(): Entertainment and lighting for guests
   - get_status(): Return system-wide status

3. Each mode should coordinate multiple subsystems intelligently

HINTS:
- Think about what each mode should do (e.g., leave_home should lock doors,
  turn off lights, adjust thermostat, arm security)
- Consider the proper sequence of operations
- Add error handling for failed operations
- Include rollback capability if something goes wrong

BONUS CHALLENGES:
1. Add a "vacation_mode" that simulates presence
2. Implement energy-saving optimizations
3. Add voice command support
4. Create custom scenes that users can define
5. Add scheduling/automation capabilities
"""


# ============================================================================
# SUBSYSTEM 1: Smart Lighting
# ============================================================================
class SmartLighting:
    """Smart lighting system with color and brightness control"""

    def __init__(self):
        self.rooms = {
            "living_room": {"on": False, "brightness": 0, "color": "white"},
            "bedroom": {"on": False, "brightness": 0, "color": "white"},
            "kitchen": {"on": False, "brightness": 0, "color": "white"},
            "bathroom": {"on": False, "brightness": 0, "color": "white"},
            "hallway": {"on": False, "brightness": 0, "color": "white"},
        }

    # TODO: Implement these methods
    def turn_on(self, room: str, brightness: int = 100, color: str = "white"):
        """Turn on lights in a room"""
        pass

    def turn_off(self, room: str):
        """Turn off lights in a room"""
        pass

    def turn_off_all(self):
        """Turn off all lights"""
        pass

    def dim(self, room: str, brightness: int):
        """Dim lights to specific brightness"""
        pass

    def set_color(self, room: str, color: str):
        """Set light color"""
        pass


# ============================================================================
# SUBSYSTEM 2: Climate Control
# ============================================================================
class ClimateControl:
    """HVAC and climate management system"""

    def __init__(self):
        self.current_temp = 72
        self.target_temp = 72
        self.mode = "off"  # off, heat, cool, auto
        self.fan_speed = "medium"
        self.is_running = False

    # TODO: Implement these methods
    def set_temperature(self, temp: int):
        """Set target temperature"""
        pass

    def set_mode(self, mode: str):
        """Set HVAC mode (heat, cool, auto, off)"""
        pass

    def set_fan_speed(self, speed: str):
        """Set fan speed (low, medium, high, auto)"""
        pass

    def turn_on(self):
        """Turn on climate control"""
        pass

    def turn_off(self):
        """Turn off climate control"""
        pass

    def get_current_temperature(self) -> int:
        """Get current temperature"""
        pass


# ============================================================================
# SUBSYSTEM 3: Security System
# ============================================================================
class SecuritySystem:
    """Home security with locks, cameras, and alarm"""

    def __init__(self):
        self.locks = {
            "front_door": False,
            "back_door": False,
            "garage": False
        }
        self.cameras = {
            "front_porch": {"recording": False, "motion_detection": False},
            "backyard": {"recording": False, "motion_detection": False},
            "garage": {"recording": False, "motion_detection": False}
        }
        self.alarm_armed = False
        self.alarm_triggered = False
        self.motion_sensors_active = False

    # TODO: Implement these methods
    def lock_door(self, door: str):
        """Lock a door"""
        pass

    def unlock_door(self, door: str):
        """Unlock a door"""
        pass

    def lock_all_doors(self):
        """Lock all doors"""
        pass

    def arm_alarm(self, mode: str = "away"):
        """Arm security alarm (home, away, night)"""
        pass

    def disarm_alarm(self):
        """Disarm security alarm"""
        pass

    def start_recording(self, camera: str = None):
        """Start camera recording"""
        pass

    def stop_recording(self, camera: str = None):
        """Stop camera recording"""
        pass

    def enable_motion_detection(self):
        """Enable motion detection on cameras"""
        pass

    def disable_motion_detection(self):
        """Disable motion detection"""
        pass


# ============================================================================
# SUBSYSTEM 4: Entertainment System
# ============================================================================
class EntertainmentSystem:
    """TV, audio, and streaming system"""

    def __init__(self):
        self.tv_on = False
        self.tv_input = "HDMI1"
        self.volume = 30
        self.speakers_on = False
        self.streaming_service = None

    # TODO: Implement these methods
    def turn_on_tv(self):
        """Turn on TV"""
        pass

    def turn_off_tv(self):
        """Turn off TV"""
        pass

    def set_tv_input(self, input_source: str):
        """Set TV input (HDMI1, HDMI2, etc.)"""
        pass

    def turn_on_speakers(self):
        """Turn on speaker system"""
        pass

    def turn_off_speakers(self):
        """Turn off speaker system"""
        pass

    def set_volume(self, level: int):
        """Set volume (0-100)"""
        pass

    def launch_streaming(self, service: str):
        """Launch streaming service (Netflix, Spotify, etc.)"""
        pass


# ============================================================================
# FACADE: Smart Home Control
# ============================================================================
class SmartHomeFacade:
    """
    TODO: Implement this facade to provide simple control over all smart
    home subsystems.

    This facade should orchestrate complex multi-system operations through
    simple method calls.
    """

    def __init__(self):
        # TODO: Initialize all subsystems
        pass

    def leave_home(self):
        """
        TODO: Implement leave home routine
        - Turn off all lights
        - Adjust thermostat to energy-saving mode
        - Lock all doors
        - Arm security alarm
        - Turn on motion detection
        - Turn off entertainment systems
        """
        pass

    def arrive_home(self):
        """
        TODO: Implement arrive home routine
        - Unlock front door
        - Turn on entry lights
        - Disarm security alarm
        - Adjust climate to comfortable temperature
        - Turn on ambient lighting
        """
        pass

    def movie_mode(self):
        """
        TODO: Implement movie watching mode
        - Dim living room lights (20% brightness)
        - Close blinds (if you add that subsystem)
        - Turn on TV and speakers
        - Set volume to optimal level
        - Set comfortable temperature
        - Lock doors for privacy
        """
        pass

    def sleep_mode(self):
        """
        TODO: Implement bedtime routine
        - Turn off most lights (except night lights)
        - Lock all doors
        - Arm alarm in night mode
        - Lower thermostat
        - Turn off entertainment
        - Turn on bedroom white noise (if applicable)
        """
        pass

    def party_mode(self):
        """
        TODO: Implement party mode
        - Turn on colorful lighting in living areas
        - Set upbeat lighting
        - Turn on entertainment system
        - Increase volume
        - Unlock front door (or specific doors)
        - Adjust climate for more people
        """
        pass

    def get_status(self) -> dict:
        """
        TODO: Return comprehensive system status
        Should include status from all subsystems
        """
        pass


# ============================================================================
# SOLUTION TEMPLATE
# ============================================================================
"""
SOLUTION GUIDELINES:

Your SmartHomeFacade implementation should:

1. Initialize all subsystems in __init__:
   self.lighting = SmartLighting()
   self.climate = ClimateControl()
   self.security = SecuritySystem()
   self.entertainment = EntertainmentSystem()

2. Each mode method should:
   - Print what it's doing
   - Call appropriate subsystem methods in correct order
   - Handle any errors gracefully
   - Provide user feedback

3. Example structure for leave_home():
   def leave_home(self):
       print("Activating leave home mode...")
       self.lighting.turn_off_all()
       self.climate.set_temperature(65)  # Energy saving
       self.security.lock_all_doors()
       self.security.arm_alarm("away")
       self.entertainment.turn_off_tv()
       print("House secured. Safe travels!")

4. Think about:
   - What order should operations happen?
   - What if a subsystem operation fails?
   - Should some operations be conditional?
   - How to provide feedback to the user?

5. Test your facade with:
   smart_home = SmartHomeFacade()
   smart_home.leave_home()
   smart_home.arrive_home()
   smart_home.movie_mode()
   status = smart_home.get_status()
"""


# ============================================================================
# TEST CODE
# ============================================================================
def test_smart_home_facade():
    """
    TODO: Write test code to demonstrate your SmartHomeFacade

    Test scenarios to include:
    1. Morning routine (arrive_home)
    2. Leaving for work (leave_home)
    3. Evening movie night (movie_mode)
    4. Bedtime (sleep_mode)
    5. Having friends over (party_mode)
    6. Check status between operations
    """
    pass


# ============================================================================
# EXPECTED OUTPUT EXAMPLE
# ============================================================================
"""
When complete, your output should look something like:

============================================================
SMART HOME FACADE - Daily Routine Simulation
============================================================

Morning - Arriving Home:
[SmartHome] Activating arrival mode...
[Security] Unlocking front door
[Security] Disarming alarm
[Lighting] Turning on hallway lights (100% brightness)
[Lighting] Turning on kitchen lights (100% brightness)
[Climate] Setting temperature to 72°F
[Climate] Mode: auto
[SmartHome] Welcome home!

Leaving for Work:
[SmartHome] Activating leave home mode...
[Lighting] Turning off all lights
[Climate] Setting to energy-saving mode (65°F)
[Security] Locking front door
[Security] Locking back door
[Security] Locking garage
[Security] Arming alarm in AWAY mode
[Security] Enabling motion detection on all cameras
[Entertainment] Turning off TV
[SmartHome] House secured. Safe travels!

Evening - Movie Time:
[SmartHome] Activating movie mode...
[Lighting] Dimming living room lights to 20%
[Lighting] Setting color to warm white
[Climate] Setting temperature to 70°F
[Entertainment] Turning on TV
[Entertainment] Setting input to HDMI1
[Entertainment] Turning on speakers
[Entertainment] Setting volume to 35
[Security] Locking all doors
[SmartHome] Enjoy your movie!

Bedtime:
[SmartHome] Activating sleep mode...
[Lighting] Turning off living room lights
[Lighting] Turning off kitchen lights
[Lighting] Dimming bedroom lights to 10%
[Security] Locking all doors
[Security] Arming alarm in NIGHT mode
[Climate] Setting temperature to 68°F (sleep mode)
[Entertainment] Turning off all entertainment
[SmartHome] Good night!

System Status:
{
  'lighting': {'lights_on': 1, 'total_brightness': 10},
  'climate': {'current_temp': 72, 'target_temp': 68, 'mode': 'auto'},
  'security': {'all_locked': True, 'alarm_armed': True, 'mode': 'night'},
  'entertainment': {'tv_on': False, 'speakers_on': False}
}
"""


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("FACADE PATTERN EXERCISE - SMART HOME SYSTEM")
    print("=" * 70)
    print(__doc__)

    print("\n" + "=" * 70)
    print("YOUR TASK")
    print("=" * 70)
    print("""
1. Implement all subsystem methods (SmartLighting, ClimateControl, etc.)
2. Implement the SmartHomeFacade class with all mode methods
3. Write test code to demonstrate the facade in action
4. Compare complexity with and without the facade

Follow the TODO comments throughout the code!

Good luck!
    """)

    # Uncomment when you're ready to test:
    # test_smart_home_facade()
