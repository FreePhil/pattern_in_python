"""
Mediator Pattern - Basic Chat Room Example
==========================================

The Mediator pattern defines an object that encapsulates how a set of objects interact.
It promotes loose coupling by keeping objects from referring to each other explicitly.

This example shows:
1. How direct communication creates tight coupling
2. How a mediator reduces dependencies
3. Basic message routing through a central hub
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import datetime


# ============================================================================
# WITHOUT MEDIATOR - Tangled Dependencies
# ============================================================================

class UserWithoutMediator:
    """User that directly communicates with other users - creates tight coupling"""

    def __init__(self, name: str):
        self.name = name
        self.contacts: List['UserWithoutMediator'] = []

    def add_contact(self, user: 'UserWithoutMediator'):
        """Each user must maintain references to all other users"""
        self.contacts.append(user)

    def send_message(self, message: str, recipient: 'UserWithoutMediator'):
        """Direct communication - sender must know about recipient"""
        print(f"{self.name} -> {recipient.name}: {message}")
        recipient.receive_message(message, self)

    def receive_message(self, message: str, sender: 'UserWithoutMediator'):
        print(f"{self.name} received from {sender.name}: {message}")


def demonstrate_without_mediator():
    """Problems: Every user must know about every other user"""
    print("=" * 70)
    print("WITHOUT MEDIATOR - Tangled Dependencies")
    print("=" * 70)

    alice = UserWithoutMediator("Alice")
    bob = UserWithoutMediator("Bob")
    charlie = UserWithoutMediator("Charlie")

    # Each user must maintain references to others - N*(N-1) connections!
    alice.add_contact(bob)
    alice.add_contact(charlie)
    bob.add_contact(alice)
    bob.add_contact(charlie)
    charlie.add_contact(alice)
    charlie.add_contact(bob)

    # Direct coupling between users
    alice.send_message("Hi Bob!", bob)
    bob.send_message("Hello Alice!", alice)

    print("\nProblems:")
    print("- Each user must know about all other users")
    print("- Adding a new user requires updating all existing users")
    print("- No central control over communication")
    print("- Difficult to add features like logging or filtering")


# ============================================================================
# WITH MEDIATOR - Clean Architecture
# ============================================================================

class ChatMediator(ABC):
    """Abstract mediator interface"""

    @abstractmethod
    def send_message(self, message: str, sender: 'User', recipient: Optional['User'] = None):
        """Send message through mediator"""
        pass

    @abstractmethod
    def add_user(self, user: 'User'):
        """Register a user with the mediator"""
        pass


class User:
    """User that communicates only through the mediator - no direct coupling"""

    def __init__(self, name: str, mediator: ChatMediator):
        self.name = name
        self.mediator = mediator
        self.mediator.add_user(self)

    def send(self, message: str, recipient: Optional['User'] = None):
        """Send message through mediator - don't need direct reference to recipient"""
        print(f"[{self.name}] Sending: {message}")
        self.mediator.send_message(message, self, recipient)

    def receive(self, message: str, sender: 'User'):
        """Receive message from mediator"""
        print(f"[{self.name}] Received from {sender.name}: {message}")


class ChatRoom(ChatMediator):
    """Concrete mediator - manages all communication between users"""

    def __init__(self, name: str):
        self.name = name
        self.users: List[User] = []

    def add_user(self, user: User):
        """Register user with chat room"""
        self.users.append(user)
        print(f"[ChatRoom] {user.name} joined {self.name}")

    def send_message(self, message: str, sender: User, recipient: Optional[User] = None):
        """Route message - broadcast or direct message"""
        if recipient:
            # Direct message
            recipient.receive(message, sender)
        else:
            # Broadcast to all except sender
            for user in self.users:
                if user != sender:
                    user.receive(message, sender)


class AdvancedChatRoom(ChatMediator):
    """Enhanced mediator with additional features"""

    def __init__(self, name: str):
        self.name = name
        self.users: List[User] = []
        self.message_history: List[dict] = []
        self.banned_words = ['spam', 'badword']

    def add_user(self, user: User):
        self.users.append(user)
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] [ChatRoom] {user.name} joined {self.name}")

        # Notify all existing users
        for existing_user in self.users:
            if existing_user != user:
                existing_user.receive(f"{user.name} has joined the chat!", user)

    def send_message(self, message: str, sender: User, recipient: Optional[User] = None):
        """Enhanced routing with logging, filtering, and history"""
        timestamp = datetime.now().strftime("%H:%M:%S")

        # Filter banned words
        filtered_message = self._filter_message(message)
        if filtered_message != message:
            sender.receive("Your message contained banned words and was filtered!", sender)

        # Log message
        self.message_history.append({
            'timestamp': timestamp,
            'sender': sender.name,
            'recipient': recipient.name if recipient else 'ALL',
            'message': filtered_message
        })

        # Route message
        if recipient:
            print(f"[{timestamp}] Direct message: {sender.name} -> {recipient.name}")
            recipient.receive(filtered_message, sender)
        else:
            print(f"[{timestamp}] Broadcast from {sender.name}")
            for user in self.users:
                if user != sender:
                    user.receive(filtered_message, sender)

    def _filter_message(self, message: str) -> str:
        """Filter out banned words"""
        filtered = message
        for word in self.banned_words:
            filtered = filtered.replace(word, "***")
        return filtered

    def get_history(self) -> List[dict]:
        """Get message history - only possible with mediator!"""
        return self.message_history


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_basic_mediator():
    """Basic mediator example"""
    print("\n" + "=" * 70)
    print("WITH MEDIATOR - Basic Chat Room")
    print("=" * 70)

    # Create mediator
    chat_room = ChatRoom("Python Developers")

    # Create users - they only know about the mediator
    alice = User("Alice", chat_room)
    bob = User("Bob", chat_room)
    charlie = User("Charlie", chat_room)

    print("\n--- Broadcasting Messages ---")
    alice.send("Hello everyone!")

    print("\n--- Direct Messages ---")
    bob.send("Hi Alice, nice to meet you!", alice)

    print("\n--- Another Broadcast ---")
    charlie.send("Anyone want to pair program?")

    print("\nBenefits:")
    print("- Users only know about the mediator, not each other")
    print("- Adding new users doesn't affect existing users")
    print("- Centralized communication control")
    print("- Easy to add features like logging, filtering, etc.")


def demonstrate_advanced_mediator():
    """Advanced mediator with extra features"""
    print("\n" + "=" * 70)
    print("WITH MEDIATOR - Advanced Chat Room")
    print("=" * 70)

    # Create enhanced mediator
    advanced_chat = AdvancedChatRoom("Advanced Python Chat")

    # Create users
    alice = User("Alice", advanced_chat)
    bob = User("Bob", advanced_chat)

    print("\n--- Messages with Timestamps ---")
    alice.send("Check out this cool pattern!")
    bob.send("This spam message will be filtered")

    print("\n--- Adding New User (with notifications) ---")
    charlie = User("Charlie", advanced_chat)

    charlie.send("Thanks for the welcome!")

    print("\n--- Message History ---")
    print("Chat history (only possible with mediator):")
    for entry in advanced_chat.get_history():
        print(f"  [{entry['timestamp']}] {entry['sender']} -> {entry['recipient']}: {entry['message']}")


def compare_architectures():
    """Visual comparison of both approaches"""
    print("\n" + "=" * 70)
    print("ARCHITECTURE COMPARISON")
    print("=" * 70)

    print("\nWithout Mediator (N*(N-1) connections):")
    print("""
        User A ←→ User B
          ↕  ⤫     ↕
        User C ←→ User D

        - 4 users = 12 connections
        - Each user knows about all others
        - Complex, tangled dependencies
    """)

    print("\nWith Mediator (N connections):")
    print("""
        User A ↘
        User B → Mediator → User C
        User D ↗

        - 4 users = 4 connections
        - Users only know the mediator
        - Clean, centralized control
    """)


def main():
    """Run all demonstrations"""
    demonstrate_without_mediator()
    demonstrate_basic_mediator()
    demonstrate_advanced_mediator()
    compare_architectures()

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS")
    print("=" * 70)
    print("""
1. Mediator reduces coupling by centralizing communication
2. Components don't reference each other directly
3. Easy to add features (logging, filtering, validation)
4. Simplified component logic - just talk to mediator
5. Trade-off: Mediator can become complex (God object)
    """)


if __name__ == "__main__":
    main()
