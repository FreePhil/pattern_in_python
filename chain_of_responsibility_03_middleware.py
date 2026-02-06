"""
CHAIN OF RESPONSIBILITY PATTERN - Web Middleware Example

This example shows how the Chain of Responsibility pattern is used
in web frameworks to process HTTP requests through middleware layers.

Each middleware can:
- Process the request and pass it along
- Reject the request (stop the chain)
- Modify the request before passing it along

This is how frameworks like Django, Flask, and Express.js work!
"""

from abc import ABC, abstractmethod
import time


# Request object
class HttpRequest:
    """Simplified HTTP request object"""
    def __init__(self, path, method="GET", headers=None, body=None, user=None):
        self.path = path
        self.method = method
        self.headers = headers or {}
        self.body = body
        self.user = user
        self.timestamp = time.time()


# Response object
class HttpResponse:
    """Simplified HTTP response object"""
    def __init__(self, status_code, body):
        self.status_code = status_code
        self.body = body

    def __str__(self):
        return f"HTTP {self.status_code}: {self.body}"


# Abstract Middleware Handler
class Middleware(ABC):
    """Base middleware in the chain"""
    def __init__(self):
        self._next = None

    def set_next(self, middleware):
        self._next = middleware
        return middleware

    @abstractmethod
    def process(self, request):
        """Process request. Return HttpResponse to stop, or call next."""
        pass

    def pass_to_next(self, request):
        """Pass to next middleware or return 404 if end of chain"""
        if self._next:
            return self._next.process(request)
        return HttpResponse(404, "Not Found")


# Concrete Middleware 1 - Logging
class LoggingMiddleware(Middleware):
    """Logs every incoming request"""
    def process(self, request):
        print(f"  [LOG] {request.method} {request.path}")
        return self.pass_to_next(request)


# Concrete Middleware 2 - Authentication
class AuthMiddleware(Middleware):
    """Checks if the request has valid authentication"""
    VALID_TOKENS = {"token-123", "token-admin", "token-user"}

    def process(self, request):
        token = request.headers.get("Authorization")

        # Public paths don't need auth
        if request.path in ["/", "/login", "/health"]:
            print(f"  [AUTH] Public path, skipping auth")
            return self.pass_to_next(request)

        if not token:
            print(f"  [AUTH] No token provided ✗")
            return HttpResponse(401, "Unauthorized - No token provided")

        if token not in self.VALID_TOKENS:
            print(f"  [AUTH] Invalid token ✗")
            return HttpResponse(403, "Forbidden - Invalid token")

        print(f"  [AUTH] Token valid ✓")
        request.user = "authenticated_user"
        return self.pass_to_next(request)


# Concrete Middleware 3 - Rate Limiting
class RateLimitMiddleware(Middleware):
    """Simple rate limiter"""
    def __init__(self, max_requests=5):
        super().__init__()
        self.request_count = 0
        self.max_requests = max_requests

    def process(self, request):
        self.request_count += 1
        if self.request_count > self.max_requests:
            print(f"  [RATE] Rate limit exceeded ({self.request_count}/{self.max_requests}) ✗")
            return HttpResponse(429, "Too Many Requests")

        print(f"  [RATE] Request {self.request_count}/{self.max_requests} ✓")
        return self.pass_to_next(request)


# Concrete Middleware 4 - Route Handler (final handler)
class RouterMiddleware(Middleware):
    """Routes requests to appropriate handlers"""
    def __init__(self):
        super().__init__()
        self.routes = {
            "/": "Welcome to the API!",
            "/health": "OK",
            "/login": "Login page",
            "/dashboard": "Dashboard data (protected)",
            "/api/users": "User list (protected)",
        }

    def process(self, request):
        if request.path in self.routes:
            print(f"  [ROUTE] Matched route: {request.path} ✓")
            return HttpResponse(200, self.routes[request.path])
        else:
            print(f"  [ROUTE] No route found: {request.path} ✗")
            return HttpResponse(404, f"Not Found: {request.path}")


if __name__ == "__main__":
    print("=== Chain of Responsibility - Middleware Example ===\n")

    # Build middleware chain: Logging -> RateLimit -> Auth -> Router
    logging_mw = LoggingMiddleware()
    rate_limit = RateLimitMiddleware(max_requests=5)
    auth = AuthMiddleware()
    router = RouterMiddleware()

    logging_mw.set_next(rate_limit).set_next(auth).set_next(router)

    # Test requests
    test_requests = [
        ("Public page", HttpRequest("/", "GET")),
        ("Health check", HttpRequest("/health", "GET")),
        ("Dashboard (no auth)", HttpRequest("/dashboard", "GET")),
        ("Dashboard (valid auth)", HttpRequest("/dashboard", "GET",
            headers={"Authorization": "token-123"})),
        ("Dashboard (bad token)", HttpRequest("/dashboard", "GET",
            headers={"Authorization": "bad-token"})),
        ("Unknown route", HttpRequest("/unknown", "GET",
            headers={"Authorization": "token-123"})),
    ]

    for name, request in test_requests:
        print(f"\n{'='*50}")
        print(f"Request: {name}")
        print(f"{'='*50}")
        response = logging_mw.process(request)
        print(f"  → Response: {response}")

    print("\n" + "=" * 60)
    print("\nKey Point: Each middleware layer processes the request")
    print("independently. The chain can be reconfigured without")
    print("changing any individual middleware. This is exactly how")
    print("real web frameworks handle request processing!")
