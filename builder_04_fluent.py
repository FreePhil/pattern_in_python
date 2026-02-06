"""
BUILDER PATTERN - Fluent Interface Examples

This file demonstrates different fluent builder patterns for various use cases:
- HTTP Request Builder
- Email Builder
- Configuration Builder
- Report Builder
"""

# ============================================================
# EXAMPLE 1: HTTP REQUEST BUILDER
# ============================================================

class HTTPRequest:
    """HTTP Request object"""
    def __init__(self):
        self.method = "GET"
        self.url = None
        self.headers = {}
        self.params = {}
        self.body = None
        self.timeout = 30

    def __str__(self):
        lines = [
            f"{self.method} {self.url}",
            "Headers:"
        ]
        for key, value in self.headers.items():
            lines.append(f"  {key}: {value}")

        if self.params:
            lines.append("Query Parameters:")
            for key, value in self.params.items():
                lines.append(f"  {key}={value}")

        if self.body:
            lines.append(f"Body: {self.body}")

        lines.append(f"Timeout: {self.timeout}s")

        return "\n".join(lines)


class RequestBuilder:
    """Fluent builder for HTTP requests"""
    def __init__(self):
        self.request = HTTPRequest()

    def get(self, url):
        self.request.method = "GET"
        self.request.url = url
        return self

    def post(self, url):
        self.request.method = "POST"
        self.request.url = url
        return self

    def put(self, url):
        self.request.method = "PUT"
        self.request.url = url
        return self

    def delete(self, url):
        self.request.method = "DELETE"
        self.request.url = url
        return self

    def header(self, key, value):
        """Add a header"""
        self.request.headers[key] = value
        return self

    def headers(self, headers_dict):
        """Add multiple headers"""
        self.request.headers.update(headers_dict)
        return self

    def param(self, key, value):
        """Add query parameter"""
        self.request.params[key] = value
        return self

    def params(self, params_dict):
        """Add multiple query parameters"""
        self.request.params.update(params_dict)
        return self

    def json(self, data):
        """Set JSON body"""
        self.request.body = f"JSON: {data}"
        self.request.headers["Content-Type"] = "application/json"
        return self

    def timeout(self, seconds):
        """Set timeout"""
        self.request.timeout = seconds
        return self

    def auth(self, token):
        """Add authorization header"""
        self.request.headers["Authorization"] = f"Bearer {token}"
        return self

    def build(self):
        """Build the request"""
        return self.request


# ============================================================
# EXAMPLE 2: EMAIL BUILDER
# ============================================================

class Email:
    """Email object"""
    def __init__(self):
        self.to = []
        self.cc = []
        self.bcc = []
        self.subject = None
        self.body = None
        self.attachments = []
        self.priority = "normal"

    def __str__(self):
        lines = [
            f"To: {', '.join(self.to)}",
        ]

        if self.cc:
            lines.append(f"CC: {', '.join(self.cc)}")
        if self.bcc:
            lines.append(f"BCC: {', '.join(self.bcc)}")

        lines.append(f"Subject: {self.subject}")
        lines.append(f"Priority: {self.priority}")

        if self.attachments:
            lines.append(f"Attachments: {', '.join(self.attachments)}")

        lines.append(f"\n{self.body}")

        return "\n".join(lines)


class EmailBuilder:
    """Fluent builder for emails"""
    def __init__(self):
        self.email = Email()

    def to(self, *addresses):
        """Add recipients"""
        self.email.to.extend(addresses)
        return self

    def cc(self, *addresses):
        """Add CC recipients"""
        self.email.cc.extend(addresses)
        return self

    def bcc(self, *addresses):
        """Add BCC recipients"""
        self.email.bcc.extend(addresses)
        return self

    def subject(self, subject):
        """Set subject"""
        self.email.subject = subject
        return self

    def body(self, body):
        """Set body"""
        self.email.body = body
        return self

    def attach(self, *files):
        """Add attachments"""
        self.email.attachments.extend(files)
        return self

    def priority(self, level):
        """Set priority (low, normal, high)"""
        self.email.priority = level
        return self

    def high_priority(self):
        """Set high priority"""
        return self.priority("high")

    def low_priority(self):
        """Set low priority"""
        return self.priority("low")

    def build(self):
        """Build the email"""
        return self.email


# ============================================================
# EXAMPLE 3: CONFIGURATION BUILDER
# ============================================================

class AppConfig:
    """Application configuration"""
    def __init__(self):
        self.app_name = "MyApp"
        self.version = "1.0.0"
        self.debug = False
        self.database = {}
        self.cache = {}
        self.logging = {}
        self.features = {}

    def __str__(self):
        lines = [
            f"{'='*50}",
            f"Application: {self.app_name} v{self.version}",
            f"{'='*50}",
            f"Debug Mode: {self.debug}",
        ]

        if self.database:
            lines.append("\nDatabase:")
            for key, value in self.database.items():
                lines.append(f"  {key}: {value}")

        if self.cache:
            lines.append("\nCache:")
            for key, value in self.cache.items():
                lines.append(f"  {key}: {value}")

        if self.logging:
            lines.append("\nLogging:")
            for key, value in self.logging.items():
                lines.append(f"  {key}: {value}")

        if self.features:
            lines.append("\nFeatures:")
            for key, value in self.features.items():
                status = "✓ Enabled" if value else "✗ Disabled"
                lines.append(f"  {key}: {status}")

        lines.append(f"{'='*50}")
        return "\n".join(lines)


class ConfigBuilder:
    """Fluent builder for app configuration"""
    def __init__(self):
        self.config = AppConfig()

    def app_name(self, name):
        self.config.app_name = name
        return self

    def version(self, version):
        self.config.version = version
        return self

    def debug(self, enabled=True):
        self.config.debug = enabled
        return self

    def database(self, host, port, name, user):
        """Configure database"""
        self.config.database = {
            "host": host,
            "port": port,
            "name": name,
            "user": user
        }
        return self

    def cache(self, provider, ttl=3600):
        """Configure cache"""
        self.config.cache = {
            "provider": provider,
            "ttl": ttl
        }
        return self

    def logging(self, level, file=None):
        """Configure logging"""
        self.config.logging = {
            "level": level,
            "file": file or "app.log"
        }
        return self

    def enable_feature(self, feature):
        """Enable a feature"""
        self.config.features[feature] = True
        return self

    def disable_feature(self, feature):
        """Disable a feature"""
        self.config.features[feature] = False
        return self

    def build(self):
        """Build the configuration"""
        return self.config


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("     Builder Pattern - Fluent Interface Examples")
    print("="*70)

    # Example 1: HTTP Request Builder
    print("\n1. HTTP REQUEST BUILDER")
    print("="*70)

    print("\nGET Request with auth:")
    print("-" * 70)
    request = (RequestBuilder()
               .get("https://api.example.com/users")
               .auth("abc123token")
               .param("page", 1)
               .param("limit", 10)
               .timeout(60)
               .build())
    print(request)

    print("\n\nPOST Request with JSON:")
    print("-" * 70)
    request = (RequestBuilder()
               .post("https://api.example.com/users")
               .header("Content-Type", "application/json")
               .header("X-API-Key", "secret-key")
               .json({"name": "John Doe", "email": "john@example.com"})
               .build())
    print(request)

    # Example 2: Email Builder
    print("\n\n2. EMAIL BUILDER")
    print("="*70)

    print("\nSimple email:")
    print("-" * 70)
    email = (EmailBuilder()
             .to("recipient@example.com")
             .subject("Meeting Tomorrow")
             .body("Hi,\n\nLet's meet tomorrow at 10 AM.\n\nBest regards")
             .build())
    print(email)

    print("\n\nComplex email with attachments:")
    print("-" * 70)
    email = (EmailBuilder()
             .to("team@example.com", "manager@example.com")
             .cc("boss@example.com")
             .bcc("hr@example.com")
             .subject("Q4 Report")
             .body("Please find attached the Q4 financial report.")
             .attach("report.pdf", "charts.xlsx")
             .high_priority()
             .build())
    print(email)

    # Example 3: Configuration Builder
    print("\n\n3. CONFIGURATION BUILDER")
    print("="*70)

    print("\nDevelopment configuration:")
    print("-" * 70)
    dev_config = (ConfigBuilder()
                  .app_name("MyAwesomeApp")
                  .version("2.0.0")
                  .debug(True)
                  .database("localhost", 5432, "myapp_dev", "dev_user")
                  .cache("redis", ttl=300)
                  .logging("DEBUG", "dev.log")
                  .enable_feature("hot_reload")
                  .enable_feature("debug_toolbar")
                  .build())
    print(dev_config)

    print("\n\nProduction configuration:")
    print("-" * 70)
    prod_config = (ConfigBuilder()
                   .app_name("MyAwesomeApp")
                   .version("2.0.0")
                   .debug(False)
                   .database("prod-db.example.com", 5432, "myapp_prod", "prod_user")
                   .cache("memcached", ttl=3600)
                   .logging("ERROR", "/var/log/app.log")
                   .enable_feature("analytics")
                   .enable_feature("monitoring")
                   .disable_feature("debug_toolbar")
                   .build())
    print(prod_config)

    print("\n\n" + "="*70)
    print("🔑 FLUENT INTERFACE BENEFITS:")
    print("="*70)
    print("""
1. READABILITY:
   ✓ Reads like natural language
   ✓ Self-documenting code
   ✓ Easy to understand intent

2. DISCOVERABILITY:
   ✓ IDE autocomplete shows available methods
   ✓ Method chaining guides construction
   ✓ Clear API surface

3. FLEXIBILITY:
   ✓ Optional parameters are just optional method calls
   ✓ Can skip what you don't need
   ✓ Order often doesn't matter

4. IMMUTABILITY (if desired):
   ✓ Can create new builder for each method
   ✓ Makes builders thread-safe
   ✓ Enables sharing partial configurations

5. VALIDATION:
   ✓ Each method can validate its input
   ✓ build() can validate complete object
   ✓ Catch errors early

6. TESTABILITY:
   ✓ Easy to create test objects
   ✓ Can partially build for testing
   ✓ Clear test setup code
""")

    print("\n" + "="*70)
    print("💡 DESIGN TIPS:")
    print("="*70)
    print("""
1. RETURN SELF:
   def method(self, param):
       self.object.property = param
       return self  # Enable chaining

2. PROVIDE ALIASES:
   def json(self, data):
       return self.body(data, 'application/json')

3. CONVENIENCE METHODS:
   def high_priority(self):
       return self.priority('high')

4. VALIDATION IN BUILD:
   def build(self):
       if not self.object.required_field:
           raise ValueError("Missing required field!")
       return self.object

5. DEFAULT VALUES:
   def __init__(self):
       self.object = Object()
       self.object.defaults = "sensible"

6. METHOD OVERLOADING (via *args):
   def to(self, *addresses):
       self.email.to.extend(addresses)
       return self
""")

    print("\n" + "="*70)
    print("🌟 REAL-WORLD LIBRARIES USING FLUENT BUILDERS:")
    print("="*70)
    print("""
Python:
- requests-toolbelt (HTTP request builder)
- SQLAlchemy (query builder)
- Pydantic (data validation)

JavaScript:
- Axios (HTTP client)
- jQuery (DOM manipulation)
- Moment.js (date manipulation)

Java:
- StringBuilder
- Stream API
- JUnit (test assertions)

C#:
- LINQ
- Entity Framework
- Fluent Assertions
""")
