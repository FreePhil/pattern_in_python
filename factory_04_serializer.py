"""
FACTORY METHOD PATTERN - Data Serializer Factory

This example demonstrates the Factory Method pattern for creating
data serializers. Given a format (JSON, XML, CSV, YAML), the factory
produces the appropriate serializer - all sharing a common interface.

This is a practical, everyday use case for the Factory Method pattern.
"""


# ============================================================
# PRODUCT INTERFACE
# ============================================================

class Serializer:
    """Abstract serializer interface"""

    def serialize(self, data: dict) -> str:
        raise NotImplementedError()

    def deserialize(self, text: str) -> dict:
        raise NotImplementedError()

    def get_format_name(self) -> str:
        raise NotImplementedError()

    def get_file_extension(self) -> str:
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS
# ============================================================

class JSONSerializer(Serializer):
    """Serializer for JSON format"""

    def __init__(self, indent: int = 2):
        self.indent = indent

    def serialize(self, data: dict) -> str:
        import json
        return json.dumps(data, indent=self.indent)

    def deserialize(self, text: str) -> dict:
        import json
        return json.loads(text)

    def get_format_name(self):
        return "JSON"

    def get_file_extension(self):
        return ".json"


class XMLSerializer(Serializer):
    """Serializer for XML format (simplified)"""

    def serialize(self, data: dict) -> str:
        lines = ['<?xml version="1.0" encoding="UTF-8"?>', "<root>"]
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"  <{key}>")
                for k, v in value.items():
                    lines.append(f"    <{k}>{v}</{k}>")
                lines.append(f"  </{key}>")
            elif isinstance(value, list):
                lines.append(f"  <{key}>")
                for item in value:
                    lines.append(f"    <item>{item}</item>")
                lines.append(f"  </{key}>")
            else:
                lines.append(f"  <{key}>{value}</{key}>")
        lines.append("</root>")
        return "\n".join(lines)

    def deserialize(self, text: str) -> dict:
        # Simplified XML parsing for demonstration
        result = {}
        import re
        for match in re.finditer(r"<(\w+)>([^<]+)</\1>", text):
            key, value = match.group(1), match.group(2)
            if key not in ("root", "item"):
                result[key] = value
        return result

    def get_format_name(self):
        return "XML"

    def get_file_extension(self):
        return ".xml"


class CSVSerializer(Serializer):
    """Serializer for CSV format (flat key-value)"""

    def serialize(self, data: dict) -> str:
        lines = ["key,value"]
        for key, value in data.items():
            # Flatten nested structures
            if isinstance(value, (dict, list)):
                value = str(value)
            # Escape commas in values
            value_str = str(value)
            if "," in value_str:
                value_str = f'"{value_str}"'
            lines.append(f"{key},{value_str}")
        return "\n".join(lines)

    def deserialize(self, text: str) -> dict:
        result = {}
        lines = text.strip().split("\n")
        for line in lines[1:]:  # Skip header
            if "," in line:
                key, value = line.split(",", 1)
                result[key.strip()] = value.strip().strip('"')
        return result

    def get_format_name(self):
        return "CSV"

    def get_file_extension(self):
        return ".csv"


class YAMLSerializer(Serializer):
    """Serializer for YAML format (simplified)"""

    def serialize(self, data: dict, indent: int = 0) -> str:
        lines = []
        prefix = "  " * indent
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{prefix}{key}:")
                lines.append(self.serialize(value, indent + 1))
            elif isinstance(value, list):
                lines.append(f"{prefix}{key}:")
                for item in value:
                    lines.append(f"{prefix}  - {item}")
            elif isinstance(value, bool):
                lines.append(f"{prefix}{key}: {'true' if value else 'false'}")
            elif isinstance(value, str):
                lines.append(f'{prefix}{key}: "{value}"')
            else:
                lines.append(f"{prefix}{key}: {value}")
        return "\n".join(lines)

    def deserialize(self, text: str) -> dict:
        result = {}
        for line in text.strip().split("\n"):
            line = line.strip()
            if ":" in line and not line.startswith("-"):
                key, value = line.split(":", 1)
                value = value.strip().strip('"')
                if value:
                    result[key.strip()] = value
        return result

    def get_format_name(self):
        return "YAML"

    def get_file_extension(self):
        return ".yaml"


# ============================================================
# FACTORY
# ============================================================

class SerializerFactory:
    """Factory that creates appropriate serializers based on format"""

    _serializers = {
        "json": JSONSerializer,
        "xml": XMLSerializer,
        "csv": CSVSerializer,
        "yaml": YAMLSerializer,
    }

    @classmethod
    def create(cls, format: str, **kwargs) -> Serializer:
        """
        Create a serializer for the given format.

        Args:
            format: One of 'json', 'xml', 'csv', 'yaml'
            **kwargs: Additional arguments for the serializer
        """
        format_lower = format.lower()
        if format_lower not in cls._serializers:
            available = ", ".join(cls._serializers.keys())
            raise ValueError(f"Unknown format '{format}'. Available: {available}")
        return cls._serializers[format_lower](**kwargs)

    @classmethod
    def create_from_extension(cls, filename: str) -> Serializer:
        """Auto-detect serializer from file extension"""
        ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
        extension_map = {
            "json": "json",
            "xml": "xml",
            "csv": "csv",
            "yaml": "yaml",
            "yml": "yaml",
        }
        if ext not in extension_map:
            raise ValueError(f"Cannot determine format from extension '.{ext}'")
        return cls.create(extension_map[ext])

    @classmethod
    def register(cls, format_name: str, serializer_class):
        """Register a custom serializer"""
        cls._serializers[format_name.lower()] = serializer_class

    @classmethod
    def list_formats(cls):
        return list(cls._serializers.keys())


# ============================================================
# CLIENT CODE
# ============================================================

def export_data(data: dict, format: str) -> str:
    """Client function that works with any format via factory"""
    serializer = SerializerFactory.create(format)
    output = serializer.serialize(data)
    ext = serializer.get_file_extension()
    print(f"\nExported as {serializer.get_format_name()} (file{ext}):")
    print(output)
    return output


if __name__ == "__main__":
    print("=" * 70)
    print("   Factory Method Pattern - Data Serializer Factory")
    print("=" * 70)

    # Sample data
    data = {
        "name": "Alice Johnson",
        "age": 30,
        "email": "alice@example.com",
        "active": True,
        "scores": [95, 87, 92],
        "address": {
            "city": "New York",
            "country": "USA"
        }
    }

    # Example 1: Serialize to all formats
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Same Data, Different Formats")
    print("=" * 70)

    for fmt in SerializerFactory.list_formats():
        serializer = SerializerFactory.create(fmt)
        print(f"\n--- {serializer.get_format_name()} ---")
        print(serializer.serialize(data))

    # Example 2: Round-trip (serialize + deserialize)
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Round-Trip (Serialize -> Deserialize)")
    print("=" * 70)

    simple_data = {"name": "Bob", "age": "25", "city": "London"}

    for fmt in ["json", "csv", "yaml"]:
        serializer = SerializerFactory.create(fmt)
        serialized = serializer.serialize(simple_data)
        deserialized = serializer.deserialize(serialized)
        print(f"\n{serializer.get_format_name()}:")
        print(f"  Original:     {simple_data}")
        print(f"  Serialized:   {serialized[:60]}...")
        print(f"  Deserialized: {deserialized}")

    # Example 3: Auto-detect from filename
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Auto-Detect Format from Filename")
    print("=" * 70)

    filenames = ["config.json", "data.xml", "report.csv", "settings.yaml"]
    for filename in filenames:
        serializer = SerializerFactory.create_from_extension(filename)
        print(f"\n  {filename} -> {serializer.get_format_name()} serializer")

    # Example 4: Factory method with kwargs
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Factory with Configuration")
    print("=" * 70)

    compact_json = SerializerFactory.create("json", indent=0)
    pretty_json = SerializerFactory.create("json", indent=4)

    print("\nCompact JSON:")
    print(compact_json.serialize({"name": "Alice", "age": 30}))

    print("\nPretty JSON:")
    print(pretty_json.serialize({"name": "Alice", "age": 30}))

    # Example 5: Client code using factory
    print("\n\n" + "=" * 70)
    print("EXAMPLE 5: Export Function (Client Code)")
    print("=" * 70)

    user_choice = "yaml"
    export_data({"app": "MyApp", "version": "2.0", "debug": False}, user_choice)

    print("\n\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. FACTORY METHOD:
   - SerializerFactory.create("json") returns JSONSerializer
   - Client code doesn't know which concrete class is used
   - New formats added without changing client code

2. AUTO-DETECTION:
   - create_from_extension() picks format from filename
   - Client just passes a filename, factory does the rest

3. OPEN/CLOSED PRINCIPLE:
   - Register new formats: SerializerFactory.register("toml", TOMLSerializer)
   - No modification to existing factory or serializers needed

4. COMMON INTERFACE:
   - All serializers share serialize() and deserialize()
   - Client code works with any format identically
   - Easy to swap formats (config-driven)

5. REAL-WORLD EXAMPLES:
   - Django REST Framework serializers
   - Python's json, csv, xml modules
   - Data export features in applications
   - API response format negotiation (Accept header)
""")
