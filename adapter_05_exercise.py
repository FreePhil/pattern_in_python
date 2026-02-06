"""
ADAPTER PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a weather application that displays temperature data.
You have multiple temperature sensors from different manufacturers,
each with their own API. You need to make them all work with your app.

REQUIREMENTS:
1. Create adapters for each sensor type
2. Make all sensors work with the WeatherApp class
3. The WeatherApp should display temperature in Celsius

Run this file to see the expected output!
"""

# ============================================================
# EXISTING CODE (Don't modify these classes)
# ============================================================

# Adaptee 1 - American sensor returns Fahrenheit
class AmericanTemperatureSensor:
    """US sensor - returns temperature in Fahrenheit"""
    def __init__(self, location):
        self.location = location

    def get_temp_fahrenheit(self):
        return 72.5  # Simulated temperature


# Adaptee 2 - European sensor returns Celsius (compatible!)
class EuropeanTemperatureSensor:
    """European sensor - already returns Celsius"""
    def __init__(self, location):
        self.location = location

    def get_temp_celsius(self):
        return 22.5  # Simulated temperature


# Adaptee 3 - Scientific sensor returns Kelvin
class ScientificTemperatureSensor:
    """Scientific sensor - returns temperature in Kelvin"""
    def __init__(self, location):
        self.location = location

    def read_kelvin(self):
        return 295.65  # Simulated temperature


# ============================================================
# TARGET INTERFACE (What our app expects)
# ============================================================

class TemperatureSensor:
    """Standard interface our weather app expects"""
    def get_temperature(self):
        """Should return temperature in Celsius"""
        raise NotImplementedError()

    def get_location(self):
        raise NotImplementedError()


# ============================================================
# YOUR TASK: Create adapters below!
# ============================================================

class AmericanSensorAdapter(TemperatureSensor):
    """
    TODO: Adapt AmericanTemperatureSensor to work with our app

    Hints:
    - Convert Fahrenheit to Celsius: (F - 32) * 5/9
    - Use composition (create instance of AmericanTemperatureSensor)
    """
    def __init__(self, location):
        self.sensor = AmericanTemperatureSensor(location)

    def get_temperature(self):
        fahrenheit = self.sensor.get_temp_fahrenheit()
        celsius = (fahrenheit - 32) * 5 / 9
        return round(celsius, 2)

    def get_location(self):
        return self.sensor.location


class EuropeanSensorAdapter(TemperatureSensor):
    """
    TODO: Adapt EuropeanTemperatureSensor to work with our app

    Hint: This one is easy - it's already in Celsius!
    """
    def __init__(self, location):
        self.sensor = EuropeanTemperatureSensor(location)

    def get_temperature(self):
        return self.sensor.get_temp_celsius()

    def get_location(self):
        return self.sensor.location


class ScientificSensorAdapter(TemperatureSensor):
    """
    TODO: Adapt ScientificTemperatureSensor to work with our app

    Hints:
    - Convert Kelvin to Celsius: K - 273.15
    - Use composition
    """
    def __init__(self, location):
        self.sensor = ScientificTemperatureSensor(location)

    def get_temperature(self):
        kelvin = self.sensor.read_kelvin()
        celsius = kelvin - 273.15
        return round(celsius, 2)

    def get_location(self):
        return self.sensor.location


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class WeatherApp:
    """Our weather application - works with TemperatureSensor interface"""
    def __init__(self):
        self.sensors = []

    def add_sensor(self, sensor):
        self.sensors.append(sensor)

    def display_temperatures(self):
        print("\n" + "="*60)
        print("           WEATHER REPORT")
        print("="*60 + "\n")

        if not self.sensors:
            print("No sensors connected!")
            return

        for i, sensor in enumerate(self.sensors, 1):
            temp = sensor.get_temperature()
            location = sensor.get_location()
            print(f"{i}. {location:20s} : {temp:6.2f}°C ({self._to_fahrenheit(temp):6.2f}°F)")

        avg_temp = sum(s.get_temperature() for s in self.sensors) / len(self.sensors)
        print("\n" + "-"*60)
        print(f"Average Temperature: {avg_temp:.2f}°C ({self._to_fahrenheit(avg_temp):.2f}°F)")
        print("="*60)

    def _to_fahrenheit(self, celsius):
        """Helper to display Fahrenheit too"""
        return celsius * 9/5 + 32


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("=== Adapter Pattern - Temperature Sensor Exercise ===\n")

    # Create weather app
    app = WeatherApp()

    # Add sensors using adapters
    app.add_sensor(AmericanSensorAdapter("New York, USA"))
    app.add_sensor(EuropeanSensorAdapter("Paris, France"))
    app.add_sensor(ScientificSensorAdapter("Research Lab, Antarctica"))
    app.add_sensor(AmericanSensorAdapter("Miami, USA"))
    app.add_sensor(EuropeanSensorAdapter("Berlin, Germany"))

    # Display results
    app.display_temperatures()

    print("\n✅ If you see temperatures above, your adapters work correctly!")
    print("\n" + "="*60)
    print("KEY LEARNING POINTS:")
    print("="*60)
    print("\n1. All three sensor types have DIFFERENT interfaces:")
    print("   - American: get_temp_fahrenheit()")
    print("   - European: get_temp_celsius()")
    print("   - Scientific: read_kelvin()")

    print("\n2. Our WeatherApp works with ONE standard interface:")
    print("   - get_temperature() → returns Celsius")
    print("   - get_location() → returns location")

    print("\n3. Adapters bridge the gap:")
    print("   - Convert temperature units")
    print("   - Standardize method names")
    print("   - Hide implementation details")

    print("\n4. Benefits:")
    print("   ✓ WeatherApp doesn't need to know about each sensor type")
    print("   ✓ Easy to add new sensor types (just create new adapter)")
    print("   ✓ Sensors remain unchanged (no modification needed)")
    print("   ✓ Clean separation of concerns")

    print("\n" + "="*60)
    print("\n🎯 Challenge: Try adding a new sensor type that returns")
    print("   temperature in Rankine (°R = °F + 459.67)")
    print("   Celsius = (Rankine - 491.67) × 5/9")
