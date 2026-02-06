"""
Strategy Pattern - Payment Processing Example

This example demonstrates how the Strategy pattern can be used to handle
different payment methods in an e-commerce system. Each payment method
has its own algorithm for processing payments.

Key Benefits:
- Easy to add new payment methods without modifying existing code
- Each payment method encapsulates its own validation and processing logic
- Payment method can be selected at runtime based on user choice
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional
from datetime import datetime
import re


@dataclass
class PaymentDetails:
    """Data class to hold payment information."""
    amount: float
    currency: str = "USD"
    description: str = ""


# Strategy Interface
class PaymentStrategy(ABC):
    """Abstract base class for all payment strategies."""

    @abstractmethod
    def pay(self, amount: float) -> bool:
        """Process payment and return success status."""
        pass

    @abstractmethod
    def validate(self) -> bool:
        """Validate payment credentials."""
        pass

    @abstractmethod
    def get_payment_method_name(self) -> str:
        """Return the name of this payment method."""
        pass


# Concrete Strategy 1: Credit Card Payment
class CreditCardPayment(PaymentStrategy):
    """Strategy for processing credit card payments."""

    def __init__(self, card_number: str, cvv: str, expiry_date: str, cardholder_name: str):
        self.card_number = card_number
        self.cvv = cvv
        self.expiry_date = expiry_date
        self.cardholder_name = cardholder_name

    def validate(self) -> bool:
        """Validate credit card information."""
        # Validate card number (basic Luhn algorithm check)
        if not self._luhn_check(self.card_number):
            print("Invalid credit card number")
            return False

        # Validate CVV
        if not re.match(r'^\d{3,4}$', self.cvv):
            print("Invalid CVV")
            return False

        # Validate expiry date
        if not self._check_expiry_date(self.expiry_date):
            print("Card has expired or invalid expiry date")
            return False

        # Validate cardholder name
        if not self.cardholder_name or len(self.cardholder_name) < 3:
            print("Invalid cardholder name")
            return False

        return True

    def pay(self, amount: float) -> bool:
        """Process credit card payment."""
        if not self.validate():
            return False

        print(f"\nProcessing Credit Card Payment:")
        print(f"  Card: **** **** **** {self.card_number[-4:]}")
        print(f"  Cardholder: {self.cardholder_name}")
        print(f"  Amount: ${amount:.2f}")
        print("  Contacting payment gateway...")
        print("  Verifying with bank...")
        print("  Payment approved!")

        return True

    def get_payment_method_name(self) -> str:
        return "Credit Card"

    def _luhn_check(self, card_number: str) -> bool:
        """Validate card number using Luhn algorithm."""
        # Remove spaces and dashes
        card_number = card_number.replace(" ", "").replace("-", "")

        if not card_number.isdigit() or len(card_number) < 13:
            return False

        # Luhn algorithm
        total = 0
        reverse_digits = card_number[::-1]

        for i, digit in enumerate(reverse_digits):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n

        return total % 10 == 0

    def _check_expiry_date(self, expiry: str) -> bool:
        """Check if card expiry date is valid and not expired."""
        try:
            month, year = expiry.split('/')
            exp_month = int(month)
            exp_year = int(year)

            # Handle 2-digit years
            if exp_year < 100:
                exp_year += 2000

            # Check valid month
            if not 1 <= exp_month <= 12:
                return False

            # Check not expired
            now = datetime.now()
            if exp_year < now.year or (exp_year == now.year and exp_month < now.month):
                return False

            return True
        except (ValueError, AttributeError):
            return False


# Concrete Strategy 2: PayPal Payment
class PayPalPayment(PaymentStrategy):
    """Strategy for processing PayPal payments."""

    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password
        self._authenticated = False

    def validate(self) -> bool:
        """Validate PayPal credentials."""
        # Validate email format
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, self.email):
            print("Invalid email format")
            return False

        # Validate password
        if not self.password or len(self.password) < 6:
            print("Invalid password")
            return False

        return True

    def _authenticate(self) -> bool:
        """Simulate PayPal authentication."""
        print("  Authenticating with PayPal...")
        print(f"  Email: {self.email}")
        print("  Checking credentials...")
        self._authenticated = True
        print("  Authentication successful!")
        return True

    def pay(self, amount: float) -> bool:
        """Process PayPal payment."""
        if not self.validate():
            return False

        print(f"\nProcessing PayPal Payment:")
        print(f"  Amount: ${amount:.2f}")

        if not self._authenticated:
            if not self._authenticate():
                return False

        print("  Checking PayPal balance...")
        print("  Transferring funds...")
        print("  Payment completed!")

        return True

    def get_payment_method_name(self) -> str:
        return "PayPal"


# Concrete Strategy 3: Cryptocurrency Payment
class CryptoPayment(PaymentStrategy):
    """Strategy for processing cryptocurrency payments."""

    def __init__(self, wallet_address: str, crypto_type: str = "Bitcoin"):
        self.wallet_address = wallet_address
        self.crypto_type = crypto_type

    def validate(self) -> bool:
        """Validate cryptocurrency wallet address."""
        # Basic validation for Bitcoin address
        if self.crypto_type.lower() == "bitcoin":
            # Bitcoin addresses are 26-35 alphanumeric characters
            if not 26 <= len(self.wallet_address) <= 35:
                print("Invalid Bitcoin wallet address length")
                return False

            if not self.wallet_address.isalnum():
                print("Invalid Bitcoin wallet address format")
                return False

        # For Ethereum
        elif self.crypto_type.lower() == "ethereum":
            # Ethereum addresses start with 0x and are 42 characters
            if not (self.wallet_address.startswith("0x") and len(self.wallet_address) == 42):
                print("Invalid Ethereum wallet address")
                return False

        return True

    def pay(self, amount: float) -> bool:
        """Process cryptocurrency payment."""
        if not self.validate():
            return False

        print(f"\nProcessing {self.crypto_type} Payment:")
        print(f"  Wallet: {self.wallet_address[:10]}...{self.wallet_address[-6:]}")
        print(f"  Amount: ${amount:.2f} USD")

        # Simulate conversion to crypto
        if self.crypto_type.lower() == "bitcoin":
            crypto_amount = amount / 45000  # Simulated BTC price
            print(f"  Converted: {crypto_amount:.6f} BTC")
        elif self.crypto_type.lower() == "ethereum":
            crypto_amount = amount / 3000   # Simulated ETH price
            print(f"  Converted: {crypto_amount:.6f} ETH")

        print("  Connecting to blockchain network...")
        print("  Creating transaction...")
        print("  Waiting for confirmation...")
        print("  Transaction confirmed!")
        print("  Payment completed!")

        return True

    def get_payment_method_name(self) -> str:
        return f"{self.crypto_type} Cryptocurrency"


# Context Class
class PaymentProcessor:
    """
    Context class that processes payments using a payment strategy.
    This is the main class that e-commerce application would use.
    """

    def __init__(self, strategy: Optional[PaymentStrategy] = None):
        self._strategy = strategy
        self._transaction_history = []

    def set_payment_method(self, strategy: PaymentStrategy) -> None:
        """Set or change the payment strategy at runtime."""
        self._strategy = strategy
        print(f"\nPayment method set to: {strategy.get_payment_method_name()}")

    def process_payment(self, payment_details: PaymentDetails) -> bool:
        """Process payment using the current strategy."""
        if not self._strategy:
            print("Error: No payment method selected")
            return False

        print("=" * 60)
        print(f"Payment Request: {payment_details.description}")
        print("=" * 60)

        success = self._strategy.pay(payment_details.amount)

        # Record transaction
        transaction = {
            'method': self._strategy.get_payment_method_name(),
            'amount': payment_details.amount,
            'currency': payment_details.currency,
            'success': success,
            'timestamp': datetime.now()
        }
        self._transaction_history.append(transaction)

        if success:
            print(f"\n{'SUCCESS'} - Payment of ${payment_details.amount:.2f} completed")
        else:
            print(f"\n{'FAILED'} - Payment could not be processed")

        return success

    def get_transaction_history(self):
        """Return transaction history."""
        return self._transaction_history


# WITHOUT Strategy Pattern - Using if/else (BAD APPROACH)
class MonolithicPaymentProcessor:
    """
    Example of how NOT to implement payment processing.
    This approach uses conditional logic and violates SOLID principles.
    """

    def process_payment(self, amount: float, method: str, **credentials):
        """Process payment using specified method."""

        if method == "credit_card":
            # Credit card logic
            card_number = credentials.get('card_number')
            cvv = credentials.get('cvv')
            expiry = credentials.get('expiry')
            # ... validation and processing code here
            print(f"Processing credit card payment: ${amount}")

        elif method == "paypal":
            # PayPal logic
            email = credentials.get('email')
            password = credentials.get('password')
            # ... validation and processing code here
            print(f"Processing PayPal payment: ${amount}")

        elif method == "crypto":
            # Cryptocurrency logic
            wallet = credentials.get('wallet_address')
            crypto_type = credentials.get('crypto_type')
            # ... validation and processing code here
            print(f"Processing crypto payment: ${amount}")

        else:
            raise ValueError(f"Unsupported payment method: {method}")

        # PROBLEMS with this approach:
        # 1. Violates Single Responsibility Principle
        # 2. Violates Open/Closed Principle (must modify to add new payment methods)
        # 3. Hard to test individual payment methods
        # 4. Code becomes very long with many payment methods
        # 5. Credentials handling is messy with **kwargs
        # 6. Difficult to maintain and extend


def demonstrate_payment_strategies():
    """Demonstrate different payment strategies."""

    print("=" * 70)
    print("STRATEGY PATTERN DEMONSTRATION - PAYMENT PROCESSING")
    print("=" * 70)

    # Create payment processor
    processor = PaymentProcessor()

    # Scenario 1: Credit Card Payment
    print("\n" + "=" * 70)
    print("SCENARIO 1: Credit Card Payment")
    print("=" * 70)

    credit_card = CreditCardPayment(
        card_number="4532015112830366",  # Valid test card number
        cvv="123",
        expiry_date="12/2026",
        cardholder_name="John Doe"
    )

    processor.set_payment_method(credit_card)
    payment1 = PaymentDetails(
        amount=99.99,
        description="Premium Subscription"
    )
    processor.process_payment(payment1)

    # Scenario 2: PayPal Payment
    print("\n" + "=" * 70)
    print("SCENARIO 2: PayPal Payment")
    print("=" * 70)

    paypal = PayPalPayment(
        email="user@example.com",
        password="securepassword123"
    )

    processor.set_payment_method(paypal)
    payment2 = PaymentDetails(
        amount=49.99,
        description="Digital Product Purchase"
    )
    processor.process_payment(payment2)

    # Scenario 3: Cryptocurrency Payment
    print("\n" + "=" * 70)
    print("SCENARIO 3: Cryptocurrency Payment")
    print("=" * 70)

    crypto = CryptoPayment(
        wallet_address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
        crypto_type="Bitcoin"
    )

    processor.set_payment_method(crypto)
    payment3 = PaymentDetails(
        amount=199.99,
        description="Hardware Purchase"
    )
    processor.process_payment(payment3)

    # Show transaction history
    print("\n" + "=" * 70)
    print("TRANSACTION HISTORY")
    print("=" * 70)
    for i, transaction in enumerate(processor.get_transaction_history(), 1):
        print(f"\nTransaction {i}:")
        print(f"  Method: {transaction['method']}")
        print(f"  Amount: ${transaction['amount']:.2f}")
        print(f"  Status: {'Success' if transaction['success'] else 'Failed'}")
        print(f"  Time: {transaction['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")


def demonstrate_runtime_selection():
    """Demonstrate runtime payment method selection based on user input."""

    print("\n" + "=" * 70)
    print("RUNTIME PAYMENT METHOD SELECTION")
    print("=" * 70)

    def select_payment_strategy(user_choice: str) -> Optional[PaymentStrategy]:
        """Factory method to create payment strategy based on user choice."""

        strategies = {
            '1': lambda: CreditCardPayment("4532015112830366", "123", "12/2026", "Jane Smith"),
            '2': lambda: PayPalPayment("jane@example.com", "password123"),
            '3': lambda: CryptoPayment("0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb", "Ethereum"),
        }

        strategy_factory = strategies.get(user_choice)
        return strategy_factory() if strategy_factory else None

    # Simulate user selections
    print("\nAvailable Payment Methods:")
    print("1. Credit Card")
    print("2. PayPal")
    print("3. Cryptocurrency")

    processor = PaymentProcessor()

    for choice, method_name in [('1', 'Credit Card'), ('2', 'PayPal'), ('3', 'Crypto')]:
        print(f"\n[User selects: {choice} - {method_name}]")

        strategy = select_payment_strategy(choice)
        if strategy:
            processor.set_payment_method(strategy)
            payment = PaymentDetails(amount=75.50, description="Product Purchase")
            processor.process_payment(payment)
        else:
            print("Invalid payment method selected")


def demonstrate_failed_payment():
    """Demonstrate handling of failed payments."""

    print("\n" + "=" * 70)
    print("HANDLING FAILED PAYMENTS")
    print("=" * 70)

    processor = PaymentProcessor()

    # Invalid credit card
    print("\n[Attempt 1: Invalid Credit Card]")
    invalid_card = CreditCardPayment(
        card_number="1234567890123456",  # Invalid card number
        cvv="12",  # Invalid CVV
        expiry_date="01/2020",  # Expired
        cardholder_name="X"  # Too short
    )

    processor.set_payment_method(invalid_card)
    payment = PaymentDetails(amount=100.00, description="Test Payment")
    processor.process_payment(payment)


if __name__ == "__main__":
    demonstrate_payment_strategies()
    demonstrate_runtime_selection()
    demonstrate_failed_payment()

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS - PAYMENT STRATEGY PATTERN")
    print("=" * 70)
    print("""
1. Each payment method encapsulates its own validation and processing logic
2. Easy to add new payment methods without modifying existing code
3. Payment methods can be switched at runtime based on user preference
4. Each strategy is independently testable
5. Eliminates complex if/else chains for different payment types
6. Credentials are type-safe and specific to each payment method
7. Follows Open/Closed Principle and Single Responsibility Principle

Real-world applications:
- E-commerce platforms (Amazon, eBay)
- Payment gateways (Stripe, Square)
- Subscription services (Netflix, Spotify)
- Mobile payment apps (Venmo, Cash App)
    """)
