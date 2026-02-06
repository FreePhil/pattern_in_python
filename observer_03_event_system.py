"""
OBSERVER PATTERN - Event System Example

This example shows how to build a generic event system (pub/sub)
using the Observer Pattern. Instead of observing the entire subject,
observers subscribe to specific events.

This is how event systems work in GUI frameworks, game engines,
and messaging platforms like Node.js EventEmitter.
"""


class EventEmitter:
    """
    Generic event system - observers subscribe to specific event names.

    This is a more flexible variation than the classic Observer Pattern.
    Instead of notifying ALL observers on any change, observers choose
    which events they care about.
    """
    def __init__(self):
        self._listeners = {}  # event_name -> list of callbacks

    def on(self, event, callback):
        """Subscribe to a specific event"""
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)

    def off(self, event, callback):
        """Unsubscribe from a specific event"""
        if event in self._listeners:
            self._listeners[event].remove(callback)

    def emit(self, event, *args, **kwargs):
        """Fire an event, notifying all subscribers"""
        if event in self._listeners:
            for callback in self._listeners[event]:
                callback(*args, **kwargs)


# ============================================================
# Example 1: User Account Events
# ============================================================

class UserAccount(EventEmitter):
    """User account that emits events on actions"""
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.logged_in = False

    def login(self, password):
        if password == "correct":
            self.logged_in = True
            self.emit("login", self.username)
        else:
            self.emit("login_failed", self.username, password)

    def logout(self):
        self.logged_in = False
        self.emit("logout", self.username)

    def change_password(self, old_pw, new_pw):
        if old_pw == "correct":
            self.emit("password_changed", self.username)
        else:
            self.emit("login_failed", self.username, old_pw)


# ============================================================
# Example 2: Shopping Cart Events
# ============================================================

class ShoppingCart(EventEmitter):
    """Shopping cart that emits events"""
    def __init__(self):
        super().__init__()
        self.items = []

    def add_item(self, item, price):
        self.items.append({"item": item, "price": price})
        self.emit("item_added", item, price)

        total = sum(i["price"] for i in self.items)
        if total > 100:
            self.emit("high_value_cart", total)

    def remove_item(self, item):
        self.items = [i for i in self.items if i["item"] != item]
        self.emit("item_removed", item)

    def checkout(self):
        total = sum(i["price"] for i in self.items)
        self.emit("checkout", self.items.copy(), total)
        self.items.clear()


if __name__ == "__main__":
    print("=== Observer Pattern - Event System Example ===\n")

    # ---- User Account Demo ----
    print("1. USER ACCOUNT EVENTS")
    print("=" * 50)

    user = UserAccount("john_doe")

    # Subscribe to events with different handlers
    user.on("login", lambda username:
        print(f"  [Security] User '{username}' logged in"))

    user.on("login", lambda username:
        print(f"  [Analytics] Track login for '{username}'"))

    user.on("login_failed", lambda username, pw:
        print(f"  [Security] Failed login attempt for '{username}'!"))

    user.on("logout", lambda username:
        print(f"  [Session] Cleaning up session for '{username}'"))

    user.on("password_changed", lambda username:
        print(f"  [Email] Sending confirmation to '{username}'"))

    print("\nAttempting login with wrong password:")
    user.login("wrong")

    print("\nAttempting login with correct password:")
    user.login("correct")

    print("\nChanging password:")
    user.change_password("correct", "new_password")

    print("\nLogging out:")
    user.logout()

    # ---- Shopping Cart Demo ----
    print(f"\n\n2. SHOPPING CART EVENTS")
    print("=" * 50)

    cart = ShoppingCart()

    # Subscribe to events
    cart.on("item_added", lambda item, price:
        print(f"  [UI] Added '{item}' (${price:.2f}) to cart"))

    cart.on("item_removed", lambda item:
        print(f"  [UI] Removed '{item}' from cart"))

    cart.on("high_value_cart", lambda total:
        print(f"  🎁 [Promo] Cart over $100 (${total:.2f})! "
              f"Showing discount banner"))

    cart.on("checkout", lambda items, total:
        print(f"  [Order] Processing {len(items)} items, total: ${total:.2f}"))

    cart.on("checkout", lambda items, total:
        print(f"  [Email] Sending order confirmation"))

    cart.on("checkout", lambda items, total:
        print(f"  [Inventory] Updating stock for {len(items)} items"))

    print("\nAdding items:")
    cart.add_item("Laptop", 899.99)
    cart.add_item("Mouse", 29.99)
    cart.add_item("Keyboard", 79.99)

    print("\nRemoving item:")
    cart.remove_item("Mouse")

    print("\nChecking out:")
    cart.checkout()

    print("\n" + "=" * 60)
    print("\nKey Point: The EventEmitter pattern lets observers subscribe")
    print("to SPECIFIC events rather than ALL changes. Multiple handlers")
    print("can react to the same event independently (checkout triggers")
    print("order processing, email, AND inventory updates).")
