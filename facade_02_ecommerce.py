"""
Facade Pattern - E-commerce Order Processing System

This example demonstrates how the Facade pattern simplifies complex
business processes involving multiple subsystems.

Scenario: Processing an order requires coordination between inventory,
payment, shipping, and notification systems. The OrderFacade provides
a simple interface for the entire workflow.
"""

from datetime import datetime
from typing import List, Dict, Optional
from enum import Enum


# Enums
class PaymentStatus(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    DECLINED = "declined"
    REFUNDED = "refunded"


class ShippingMethod(Enum):
    STANDARD = "standard"
    EXPRESS = "express"
    OVERNIGHT = "overnight"


# Subsystem 1: Inventory Management
class InventorySystem:
    """Manages product inventory and stock levels"""

    def __init__(self):
        self.stock = {
            "LAPTOP001": {"name": "Gaming Laptop", "quantity": 10, "price": 1299.99},
            "MOUSE001": {"name": "Wireless Mouse", "quantity": 50, "price": 29.99},
            "KEYBOARD001": {"name": "Mechanical Keyboard", "quantity": 25, "price": 89.99},
            "MONITOR001": {"name": "4K Monitor", "quantity": 15, "price": 449.99},
        }

    def check_availability(self, product_id: str, quantity: int) -> bool:
        """Check if product is in stock"""
        if product_id not in self.stock:
            print(f"[Inventory] Product {product_id} not found")
            return False

        available = self.stock[product_id]["quantity"]
        is_available = available >= quantity

        print(f"[Inventory] Checking {product_id}: "
              f"{quantity} requested, {available} available - "
              f"{'OK' if is_available else 'INSUFFICIENT'}")

        return is_available

    def reserve_items(self, items: List[Dict]) -> bool:
        """Reserve items for an order"""
        print("\n[Inventory] Reserving items...")

        for item in items:
            product_id = item["product_id"]
            quantity = item["quantity"]

            if not self.check_availability(product_id, quantity):
                print(f"[Inventory] Reservation failed for {product_id}")
                return False

            self.stock[product_id]["quantity"] -= quantity
            print(f"[Inventory] Reserved {quantity}x {product_id}")

        print("[Inventory] All items reserved successfully")
        return True

    def release_items(self, items: List[Dict]):
        """Release reserved items back to inventory"""
        print("\n[Inventory] Releasing reserved items...")

        for item in items:
            product_id = item["product_id"]
            quantity = item["quantity"]
            self.stock[product_id]["quantity"] += quantity
            print(f"[Inventory] Released {quantity}x {product_id}")

    def get_price(self, product_id: str) -> float:
        """Get product price"""
        return self.stock[product_id]["price"]


# Subsystem 2: Payment Processing
class PaymentProcessor:
    """Handles payment transactions"""

    def __init__(self):
        self.transactions = {}
        self.transaction_counter = 1000

    def validate_card(self, card_number: str, cvv: str, expiry: str) -> bool:
        """Validate credit card details"""
        print(f"\n[Payment] Validating card ending in {card_number[-4:]}")

        # Simulate validation
        is_valid = len(card_number) == 16 and len(cvv) == 3
        print(f"[Payment] Card validation: {'PASSED' if is_valid else 'FAILED'}")

        return is_valid

    def authorize_payment(self, card_number: str, amount: float) -> Optional[str]:
        """Authorize payment and return transaction ID"""
        print(f"\n[Payment] Authorizing ${amount:.2f} on card {card_number[-4:]}")

        # Simulate payment authorization
        transaction_id = f"TXN{self.transaction_counter}"
        self.transaction_counter += 1

        self.transactions[transaction_id] = {
            "amount": amount,
            "status": PaymentStatus.APPROVED,
            "timestamp": datetime.now(),
            "card": card_number[-4:]
        }

        print(f"[Payment] Payment authorized - Transaction ID: {transaction_id}")
        return transaction_id

    def capture_payment(self, transaction_id: str) -> bool:
        """Capture the authorized payment"""
        print(f"\n[Payment] Capturing payment for {transaction_id}")

        if transaction_id in self.transactions:
            print(f"[Payment] Payment captured successfully")
            return True

        print(f"[Payment] Transaction not found")
        return False

    def refund_payment(self, transaction_id: str) -> bool:
        """Refund a payment"""
        print(f"\n[Payment] Processing refund for {transaction_id}")

        if transaction_id in self.transactions:
            self.transactions[transaction_id]["status"] = PaymentStatus.REFUNDED
            amount = self.transactions[transaction_id]["amount"]
            print(f"[Payment] Refunded ${amount:.2f}")
            return True

        return False


# Subsystem 3: Shipping Service
class ShippingService:
    """Manages shipping and logistics"""

    def __init__(self):
        self.shipments = {}
        self.tracking_counter = 5000

        self.shipping_rates = {
            ShippingMethod.STANDARD: 5.99,
            ShippingMethod.EXPRESS: 15.99,
            ShippingMethod.OVERNIGHT: 29.99
        }

    def calculate_shipping(self, address: Dict, method: ShippingMethod) -> float:
        """Calculate shipping cost"""
        base_rate = self.shipping_rates[method]
        print(f"[Shipping] Calculating {method.value} shipping to {address['zip']}: "
              f"${base_rate:.2f}")
        return base_rate

    def validate_address(self, address: Dict) -> bool:
        """Validate shipping address"""
        print(f"\n[Shipping] Validating address: "
              f"{address['street']}, {address['city']}, {address['state']} {address['zip']}")

        required_fields = ['street', 'city', 'state', 'zip']
        is_valid = all(field in address and address[field] for field in required_fields)

        print(f"[Shipping] Address validation: {'PASSED' if is_valid else 'FAILED'}")
        return is_valid

    def create_shipment(self, address: Dict, items: List[Dict],
                        method: ShippingMethod) -> str:
        """Create a shipment and return tracking number"""
        print(f"\n[Shipping] Creating {method.value} shipment...")

        tracking_number = f"TRACK{self.tracking_counter}"
        self.tracking_counter += 1

        self.shipments[tracking_number] = {
            "address": address,
            "items": items,
            "method": method,
            "created": datetime.now(),
            "status": "PENDING"
        }

        print(f"[Shipping] Shipment created - Tracking: {tracking_number}")
        return tracking_number

    def schedule_pickup(self, tracking_number: str):
        """Schedule carrier pickup"""
        print(f"[Shipping] Scheduling pickup for {tracking_number}")
        self.shipments[tracking_number]["status"] = "SCHEDULED"


# Subsystem 4: Notification Service
class NotificationService:
    """Sends notifications to customers"""

    def send_email(self, email: str, subject: str, message: str):
        """Send email notification"""
        print(f"\n[Notification] Sending email to {email}")
        print(f"[Notification] Subject: {subject}")
        print(f"[Notification] Message preview: {message[:50]}...")

    def send_sms(self, phone: str, message: str):
        """Send SMS notification"""
        print(f"\n[Notification] Sending SMS to {phone}")
        print(f"[Notification] Message: {message}")

    def send_order_confirmation(self, email: str, order_id: str, total: float):
        """Send order confirmation"""
        subject = f"Order Confirmation - {order_id}"
        message = f"Thank you for your order! Total: ${total:.2f}"
        self.send_email(email, subject, message)

    def send_shipping_notification(self, email: str, tracking_number: str):
        """Send shipping notification"""
        subject = "Your order has shipped!"
        message = f"Track your package: {tracking_number}"
        self.send_email(email, subject, message)


# FACADE - Simplified Order Processing Interface
class OrderProcessingFacade:
    """
    Facade that orchestrates the entire order processing workflow.
    Provides a simple interface for complex multi-system operations.
    """

    def __init__(self):
        self.inventory = InventorySystem()
        self.payment = PaymentProcessor()
        self.shipping = ShippingService()
        self.notifications = NotificationService()
        self.order_counter = 10000

    def process_order(self, customer: Dict, items: List[Dict],
                      payment_info: Dict, shipping_info: Dict) -> Optional[Dict]:
        """
        Single method to process an entire order.
        Coordinates all subsystems and handles the complete workflow.
        """
        print("\n" + "=" * 70)
        print("PROCESSING ORDER")
        print("=" * 70)

        order_id = f"ORD{self.order_counter}"
        self.order_counter += 1

        try:
            # Step 1: Validate and reserve inventory
            if not self.inventory.reserve_items(items):
                raise Exception("Inventory reservation failed")

            # Step 2: Calculate total cost
            subtotal = sum(
                self.inventory.get_price(item["product_id"]) * item["quantity"]
                for item in items
            )
            shipping_cost = self.shipping.calculate_shipping(
                shipping_info["address"],
                shipping_info["method"]
            )
            total = subtotal + shipping_cost

            print(f"\n[Order] Subtotal: ${subtotal:.2f}")
            print(f"[Order] Shipping: ${shipping_cost:.2f}")
            print(f"[Order] Total: ${total:.2f}")

            # Step 3: Validate payment method
            if not self.payment.validate_card(
                payment_info["card_number"],
                payment_info["cvv"],
                payment_info["expiry"]
            ):
                raise Exception("Card validation failed")

            # Step 4: Authorize payment
            transaction_id = self.payment.authorize_payment(
                payment_info["card_number"],
                total
            )
            if not transaction_id:
                raise Exception("Payment authorization failed")

            # Step 5: Validate shipping address
            if not self.shipping.validate_address(shipping_info["address"]):
                raise Exception("Address validation failed")

            # Step 6: Create shipment
            tracking_number = self.shipping.create_shipment(
                shipping_info["address"],
                items,
                shipping_info["method"]
            )

            # Step 7: Capture payment
            if not self.payment.capture_payment(transaction_id):
                raise Exception("Payment capture failed")

            # Step 8: Schedule pickup
            self.shipping.schedule_pickup(tracking_number)

            # Step 9: Send confirmations
            self.notifications.send_order_confirmation(
                customer["email"],
                order_id,
                total
            )
            self.notifications.send_shipping_notification(
                customer["email"],
                tracking_number
            )

            # Success!
            order_result = {
                "order_id": order_id,
                "transaction_id": transaction_id,
                "tracking_number": tracking_number,
                "total": total,
                "status": "COMPLETED"
            }

            print("\n" + "=" * 70)
            print(f"ORDER PROCESSED SUCCESSFULLY - {order_id}")
            print("=" * 70)

            return order_result

        except Exception as e:
            # Rollback on failure
            print(f"\n[Order] ERROR: {str(e)}")
            print("[Order] Rolling back transaction...")

            self.inventory.release_items(items)

            if 'transaction_id' in locals():
                self.payment.refund_payment(transaction_id)

            print("\n" + "=" * 70)
            print("ORDER PROCESSING FAILED")
            print("=" * 70)

            return None

    def cancel_order(self, order_id: str, transaction_id: str, items: List[Dict]):
        """Cancel an order and reverse all operations"""
        print(f"\n[Order] Canceling order {order_id}...")

        self.inventory.release_items(items)
        self.payment.refund_payment(transaction_id)

        print(f"[Order] Order {order_id} cancelled successfully")


def demonstrate_complex_workflow():
    """Show the facade simplifying complex multi-system workflow"""

    print("\n" + "=" * 70)
    print("E-COMMERCE ORDER PROCESSING FACADE")
    print("=" * 70)

    # Create facade
    order_system = OrderProcessingFacade()

    # Customer information
    customer = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1-555-0123"
    }

    # Order items
    items = [
        {"product_id": "LAPTOP001", "quantity": 1},
        {"product_id": "MOUSE001", "quantity": 2}
    ]

    # Payment information
    payment_info = {
        "card_number": "4532123456789012",
        "cvv": "123",
        "expiry": "12/25"
    }

    # Shipping information
    shipping_info = {
        "address": {
            "street": "123 Main St",
            "city": "San Francisco",
            "state": "CA",
            "zip": "94102"
        },
        "method": ShippingMethod.EXPRESS
    }

    # Process order with ONE method call!
    # (Internally coordinates 4 subsystems and 15+ operations)
    order = order_system.process_order(
        customer,
        items,
        payment_info,
        shipping_info
    )

    if order:
        print(f"\nOrder Details:")
        print(f"  Order ID: {order['order_id']}")
        print(f"  Transaction: {order['transaction_id']}")
        print(f"  Tracking: {order['tracking_number']}")
        print(f"  Total: ${order['total']:.2f}")
        print(f"  Status: {order['status']}")

    # Demonstrate error handling
    print("\n\n" + "=" * 70)
    print("TESTING ERROR HANDLING - Invalid Card")
    print("=" * 70)

    bad_payment_info = {
        "card_number": "1234",  # Invalid card
        "cvv": "123",
        "expiry": "12/25"
    }

    failed_order = order_system.process_order(
        customer,
        items,
        bad_payment_info,
        shipping_info
    )

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("""
Without Facade:
- Client must understand 4 different subsystems
- Client must coordinate 15+ method calls
- Client must handle complex error recovery
- Client must manage transaction rollback
- Easy to miss steps or get sequence wrong

With Facade:
- Client calls ONE method: process_order()
- All coordination handled internally
- Automatic error handling and rollback
- Guaranteed correct execution sequence
- Business logic encapsulated in facade

The facade acts as a transaction coordinator, ensuring all-or-nothing
semantics for complex multi-system operations.
    """)


if __name__ == "__main__":
    demonstrate_complex_workflow()
