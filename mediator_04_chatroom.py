"""
MEDIATOR PATTERN - Chat Room System

This example demonstrates the Mediator pattern with a chat room where
users communicate through a central mediator instead of directly.
The chat room manages message routing, user presence, and chat features.

Without mediator: each user would need references to all other users.
With mediator: users only know about the chat room.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from datetime import datetime


# ============================================================
# MEDIATOR INTERFACE
# ============================================================

class ChatMediator(ABC):
    """Abstract mediator for chat communication"""

    @abstractmethod
    def send_message(self, message: str, sender: 'User', recipient: str = None):
        """Send message (to all or specific user)"""
        pass

    @abstractmethod
    def add_user(self, user: 'User'):
        """Add user to chat"""
        pass

    @abstractmethod
    def remove_user(self, user: 'User'):
        """Remove user from chat"""
        pass

    @abstractmethod
    def get_online_users(self) -> List[str]:
        """Get list of online user names"""
        pass


# ============================================================
# COLLEAGUE - User
# ============================================================

class User:
    """Chat user that communicates through the mediator"""

    def __init__(self, name: str):
        self.name = name
        self.chat: Optional[ChatMediator] = None
        self.messages: List[str] = []
        self.is_online = False

    def join(self, chat: ChatMediator):
        self.chat = chat
        self.is_online = True
        chat.add_user(self)

    def leave(self):
        if self.chat:
            self.chat.remove_user(self)
            self.is_online = False
            self.chat = None

    def send(self, message: str, to: str = None):
        """Send a message through the mediator"""
        if not self.chat:
            print(f"  [{self.name}] Not in any chat room!")
            return
        self.chat.send_message(message, self, to)

    def receive(self, message: str, from_user: str):
        """Receive a message (called by mediator)"""
        formatted = f"  [{self.name}] received from {from_user}: {message}"
        self.messages.append(formatted)
        print(formatted)

    def show_history(self):
        print(f"\n  Message history for {self.name}:")
        if not self.messages:
            print("    (no messages)")
        for msg in self.messages:
            print(f"    {msg}")


# ============================================================
# CONCRETE MEDIATOR - Chat Room
# ============================================================

class ChatRoom(ChatMediator):
    """
    Concrete mediator that manages chat communication.
    Handles message routing, user management, and chat features.
    """

    def __init__(self, name: str):
        self.name = name
        self.users: Dict[str, User] = {}
        self.message_log: List[str] = []
        self.blocked_words: List[str] = []

    def add_user(self, user: User):
        if user.name in self.users:
            print(f"  [Room:{self.name}] {user.name} is already in the room")
            return

        self.users[user.name] = user
        timestamp = datetime.now().strftime("%H:%M:%S")
        announcement = f"[{timestamp}] {user.name} joined the room"
        self.message_log.append(announcement)
        print(f"  [Room:{self.name}] {announcement}")

        # Notify other users
        for name, other_user in self.users.items():
            if name != user.name:
                other_user.receive(f"{user.name} has joined", "System")

    def remove_user(self, user: User):
        if user.name in self.users:
            del self.users[user.name]
            timestamp = datetime.now().strftime("%H:%M:%S")
            announcement = f"[{timestamp}] {user.name} left the room"
            self.message_log.append(announcement)
            print(f"  [Room:{self.name}] {announcement}")

            # Notify remaining users
            for other_user in self.users.values():
                other_user.receive(f"{user.name} has left", "System")

    def send_message(self, message: str, sender: User, recipient: str = None):
        # Content filtering
        filtered_message = self._filter_message(message)

        timestamp = datetime.now().strftime("%H:%M:%S")

        if recipient:
            # Private message
            if recipient in self.users:
                log_entry = f"[{timestamp}] {sender.name} -> {recipient}: {filtered_message}"
                self.message_log.append(log_entry)
                print(f"  [Room:{self.name}] (private) {sender.name} -> {recipient}")
                self.users[recipient].receive(f"(private) {filtered_message}", sender.name)
            else:
                print(f"  [Room:{self.name}] User '{recipient}' not found")
        else:
            # Broadcast to all except sender
            log_entry = f"[{timestamp}] {sender.name}: {filtered_message}"
            self.message_log.append(log_entry)
            print(f"  [Room:{self.name}] {sender.name} says: {filtered_message}")

            for name, user in self.users.items():
                if name != sender.name:
                    user.receive(filtered_message, sender.name)

    def _filter_message(self, message: str) -> str:
        """Simple content filter"""
        result = message
        for word in self.blocked_words:
            result = result.replace(word, "***")
        return result

    def add_blocked_word(self, word: str):
        self.blocked_words.append(word)

    def get_online_users(self) -> List[str]:
        return list(self.users.keys())

    def show_log(self):
        print(f"\n  Chat log for '{self.name}':")
        print(f"  {'='*50}")
        for entry in self.message_log:
            print(f"    {entry}")

    def get_user_count(self) -> int:
        return len(self.users)


# ============================================================
# WITHOUT MEDIATOR (for comparison)
# ============================================================

class UserWithoutMediator:
    """User that must manage direct references to all other users"""

    def __init__(self, name: str):
        self.name = name
        self.contacts: Dict[str, 'UserWithoutMediator'] = {}

    def add_contact(self, user: 'UserWithoutMediator'):
        self.contacts[user.name] = user

    def send(self, message: str, to: str = None):
        if to:
            if to in self.contacts:
                self.contacts[to].receive(message, self.name)
            else:
                print(f"  {self.name}: Can't find {to}!")
        else:
            # Must iterate over ALL contacts manually
            for name, contact in self.contacts.items():
                contact.receive(message, self.name)

    def receive(self, message: str, from_user: str):
        print(f"  [{self.name}] from {from_user}: {message}")


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Mediator Pattern - Chat Room System")
    print("=" * 70)

    # Example 1: Without mediator
    print("\n" + "=" * 70)
    print("EXAMPLE 1: WITHOUT Mediator (Direct References)")
    print("=" * 70)

    alice_no_med = UserWithoutMediator("Alice")
    bob_no_med = UserWithoutMediator("Bob")
    charlie_no_med = UserWithoutMediator("Charlie")

    # Every user must know about every other user!
    alice_no_med.add_contact(bob_no_med)
    alice_no_med.add_contact(charlie_no_med)
    bob_no_med.add_contact(alice_no_med)
    bob_no_med.add_contact(charlie_no_med)
    charlie_no_med.add_contact(alice_no_med)
    charlie_no_med.add_contact(bob_no_med)

    print("\nAlice broadcasts:")
    alice_no_med.send("Hello everyone!")

    print("\nProblem: With N users, each needs N-1 references")
    print("  3 users = 6 connections")
    print("  10 users = 90 connections")
    print("  100 users = 9,900 connections!")

    # Example 2: With mediator
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: WITH Mediator (Chat Room)")
    print("=" * 70)

    room = ChatRoom("General")

    alice = User("Alice")
    bob = User("Bob")
    charlie = User("Charlie")
    diana = User("Diana")

    print("\n--- Users joining ---")
    alice.join(room)
    bob.join(room)
    charlie.join(room)

    print(f"\nOnline users: {room.get_online_users()}")

    # Broadcast message
    print("\n--- Broadcasting ---")
    alice.send("Hello everyone!")
    bob.send("Hey Alice!")

    # Private message
    print("\n--- Private message ---")
    charlie.send("Secret message for Alice only", to="Alice")

    # New user joins
    print("\n--- New user joins ---")
    diana.join(room)
    diana.send("Hi, I'm new here!")

    # User leaves
    print("\n--- User leaves ---")
    bob.leave()
    alice.send("Where did Bob go?")

    # Example 3: Content filtering
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Content Filtering")
    print("=" * 70)

    moderated_room = ChatRoom("Moderated")
    moderated_room.add_blocked_word("spam")
    moderated_room.add_blocked_word("bad")

    user1 = User("User1")
    user2 = User("User2")
    user1.join(moderated_room)
    user2.join(moderated_room)

    print("\n--- Filtered messages ---")
    user1.send("This is a normal message")
    user1.send("This is spam content with bad words")

    # Example 4: Multiple chat rooms
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Multiple Chat Rooms")
    print("=" * 70)

    general = ChatRoom("General")
    tech = ChatRoom("Tech")

    alice2 = User("Alice")
    bob2 = User("Bob")
    charlie2 = User("Charlie")

    alice2.join(general)
    bob2.join(general)
    bob2_tech = User("Bob")  # Bob in tech room
    charlie2.join(tech)
    bob2_tech.join(tech)

    print(f"\nGeneral room: {general.get_online_users()}")
    print(f"Tech room: {tech.get_online_users()}")

    print("\n--- Messages stay in their rooms ---")
    alice2.send("General chat message")
    charlie2.send("Tech discussion here")

    # Show chat log
    print("\n--- Chat Logs ---")
    general.show_log()
    tech.show_log()

    # Connection comparison
    print("\n\n" + "=" * 70)
    print("CONNECTION COMPARISON")
    print("=" * 70)
    print("""
    WITHOUT Mediator (N users):
    - Each user stores N-1 references
    - Total connections: N * (N-1) = O(N^2)
    - Adding a user: must update ALL existing users
    - 10 users = 90 connections

    WITH Mediator (N users):
    - Each user stores 1 reference (to mediator)
    - Mediator stores N references
    - Total connections: 2N = O(N)
    - Adding a user: update only the mediator
    - 10 users = 20 connections
    """)

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. DECOUPLED COMMUNICATION:
   - Users don't know about each other
   - All communication goes through the chat room
   - Easy to add/remove users without affecting others

2. CENTRALIZED LOGIC:
   - Message routing in one place
   - Content filtering in one place
   - User presence management in one place
   - Logging and audit trails in one place

3. SCALABILITY:
   - O(N) connections instead of O(N^2)
   - New features (filtering, logging) don't affect users
   - Multiple rooms are independent mediators

4. REAL-WORLD EXAMPLES:
   - Chat applications (Slack, Discord, Teams)
   - Message brokers (RabbitMQ, Kafka)
   - Air traffic control (planes communicate via tower)
   - Event bus systems in software architectures
""")
