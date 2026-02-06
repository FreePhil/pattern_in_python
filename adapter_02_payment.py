"""
ADAPTER PATTERN - Real-World Payment Processing Example

Scenario: Your e-commerce app uses a standard payment interface,
but you need to integrate with different payment providers
(PayPal, Stripe, Square) that have different APIs.
"""

# Target Interface - What our application expects
class PaymentProcessor:
    """Standard payment interface our app uses"""
    def process_payment(self, amount, customer_email):
        raise NotImplementedError("Subclasses must implement this method")


# Adaptee 1 - PayPal's existing API (incompatible interface)
class PayPalAPI:
    """PayPal's third-party API with different method names"""
    def __init__(self):
        self.name = "PayPal"

    def send_payment(self, email, dollars):
        print(f"[PayPal] Processing ${dollars:.2f} payment for {email}")
        return {"status": "success", "transaction_id": "PP-12345"}


# Adaptee 2 - Stripe's existing API (different interface)
class StripeAPI:
    """Stripe's third-party API with different method names"""
    def __init__(self):
        self.name = "Stripe"

    def create_charge(self, amount_cents, customer_info):
        dollars = amount_cents / 100
        print(f"[Stripe] Charging ${dollars:.2f} to {customer_info['email']}")
        return {"success": True, "charge_id": "ch_987654"}


# Adaptee 3 - Square's existing API (yet another interface)
class SquareAPI:
    """Square's third-party API with different structure"""
    def __init__(self):
        self.name = "Square"

    def make_payment(self, payment_details):
        amount = payment_details['amount']
        email = payment_details['customer_email']
        print(f"[Square] Payment of ${amount:.2f} for {email}")
        return {"payment_status": "completed", "receipt_id": "SQ-56789"}


# Adapter 1 - Makes PayPal compatible with our interface
class PayPalAdapter(PaymentProcessor):
    """Adapter for PayPal API"""
    def __init__(self):
        self.paypal = PayPalAPI()

    def process_payment(self, amount, customer_email):
        # Translate our interface to PayPal's interface
        result = self.paypal.send_payment(customer_email, amount)
        return result['status'] == 'success'


# Adapter 2 - Makes Stripe compatible with our interface
class StripeAdapter(PaymentProcessor):
    """Adapter for Stripe API"""
    def __init__(self):
        self.stripe = StripeAPI()

    def process_payment(self, amount, customer_email):
        # Convert dollars to cents and format customer info
        amount_cents = int(amount * 100)
        customer_info = {'email': customer_email}
        result = self.stripe.create_charge(amount_cents, customer_info)
        return result['success']


# Adapter 3 - Makes Square compatible with our interface
class SquareAdapter(PaymentProcessor):
    """Adapter for Square API"""
    def __init__(self):
        self.square = SquareAPI()

    def process_payment(self, amount, customer_email):
        # Format payment details as Square expects
        payment_details = {
            'amount': amount,
            'customer_email': customer_email
        }
        result = self.square.make_payment(payment_details)
        return result['payment_status'] == 'completed'


# Client Code - Our e-commerce application
class ShoppingCart:
    """Our shopping cart uses the standard PaymentProcessor interface"""
    def __init__(self, payment_processor):
        self.payment_processor = payment_processor
        self.items = []

    def add_item(self, item, price):
        self.items.append({'item': item, 'price': price})

    def checkout(self, customer_email):
        total = sum(item['price'] for item in self.items)
        print(f"\nTotal: ${total:.2f}")
        print(f"Processing payment for {customer_email}...")

        success = self.payment_processor.process_payment(total, customer_email)

        if success:
            print("✓ Payment successful! Order confirmed.\n")
        else:
            print("✗ Payment failed!\n")

        return success


if __name__ == "__main__":
    print("=== Adapter Pattern - Payment Processing Example ===\n")

    # Test with PayPal
    print("--- Using PayPal ---")
    cart1 = ShoppingCart(PayPalAdapter())
    cart1.add_item("Laptop", 999.99)
    cart1.add_item("Mouse", 29.99)
    cart1.checkout("customer@example.com")

    # Test with Stripe
    print("--- Using Stripe ---")
    cart2 = ShoppingCart(StripeAdapter())
    cart2.add_item("Keyboard", 149.99)
    cart2.add_item("Monitor", 299.99)
    cart2.checkout("john.doe@example.com")

    # Test with Square
    print("--- Using Square ---")
    cart3 = ShoppingCart(SquareAdapter())
    cart3.add_item("Headphones", 79.99)
    cart3.checkout("jane.smith@example.com")

    print("\n" + "="*60)
    print("Key Point: Our ShoppingCart doesn't know which payment")
    print("provider is being used. All providers work through the")
    print("same interface thanks to the Adapter Pattern!")
