"""
BRIDGE PATTERN - Real-World Messaging Example

Scenario: You have different types of messages (Email, SMS, Push Notification)
and different ways to send them (SMTP, Twilio API, Firebase).

Without Bridge: 3 message types × 3 senders = 9 classes!
With Bridge: 3 message types + 3 senders = 6 classes

The Bridge pattern prevents class explosion.
"""

# ============================================================
# IMPLEMENTATION HIERARCHY (How messages are sent)
# ============================================================

class MessageSender:
    """Implementation interface - HOW to send messages"""
    def send(self, recipient, content):
        raise NotImplementedError()


class EmailSender(MessageSender):
    """Concrete Implementation - Send via Email/SMTP"""
    def send(self, recipient, content):
        print(f"📧 [EMAIL SENDER]")
        print(f"   To: {recipient}")
        print(f"   Sending via SMTP...")
        print(f"   Content: {content}")
        print(f"   ✓ Email sent successfully!\n")


class SMSSender(MessageSender):
    """Concrete Implementation - Send via SMS/Twilio"""
    def send(self, recipient, content):
        print(f"📱 [SMS SENDER]")
        print(f"   To: {recipient}")
        print(f"   Sending via Twilio API...")
        # SMS has character limit
        truncated = content[:160]
        print(f"   Content: {truncated}")
        if len(content) > 160:
            print(f"   ⚠️  Message truncated to 160 chars")
        print(f"   ✓ SMS sent successfully!\n")


class PushNotificationSender(MessageSender):
    """Concrete Implementation - Send via Push Notification"""
    def send(self, recipient, content):
        print(f"🔔 [PUSH NOTIFICATION SENDER]")
        print(f"   To: {recipient}")
        print(f"   Sending via Firebase Cloud Messaging...")
        # Push notifications are typically shorter
        preview = content[:100]
        print(f"   Preview: {preview}...")
        print(f"   ✓ Push notification sent successfully!\n")


class SlackSender(MessageSender):
    """Concrete Implementation - Send via Slack"""
    def send(self, recipient, content):
        print(f"💬 [SLACK SENDER]")
        print(f"   To: #{recipient}")
        print(f"   Sending via Slack API...")
        print(f"   Content: {content}")
        print(f"   ✓ Slack message sent successfully!\n")


# ============================================================
# ABSTRACTION HIERARCHY (Types of messages)
# ============================================================

class Message:
    """Abstraction - WHAT kind of message"""
    def __init__(self, sender):
        self.sender = sender  # Bridge to implementation

    def send(self, recipient, content):
        raise NotImplementedError()


class UrgentMessage(Message):
    """Refined Abstraction - Urgent messages"""
    def send(self, recipient, content):
        print("⚠️  URGENT MESSAGE")
        urgent_content = f"[URGENT] {content}"
        self.sender.send(recipient, urgent_content)


class EncryptedMessage(Message):
    """Refined Abstraction - Encrypted messages"""
    def send(self, recipient, content):
        print("🔒 ENCRYPTED MESSAGE")
        # Simple "encryption" for demo
        encrypted = f"[ENCRYPTED: {len(content)} chars] " + "*" * len(content)
        self.sender.send(recipient, encrypted)


class MarketingMessage(Message):
    """Refined Abstraction - Marketing messages with footer"""
    def send(self, recipient, content):
        print("📢 MARKETING MESSAGE")
        footer = "\n\nUnsubscribe: http://example.com/unsubscribe"
        marketing_content = content + footer
        self.sender.send(recipient, marketing_content)


class SimpleMessage(Message):
    """Refined Abstraction - Simple message, no modifications"""
    def send(self, recipient, content):
        print("💌 SIMPLE MESSAGE")
        self.sender.send(recipient, content)


# ============================================================
# CLIENT CODE
# ============================================================

class NotificationService:
    """High-level service using the bridge pattern"""
    def __init__(self):
        self.messages_sent = 0

    def notify_user(self, message, recipient, content):
        message.send(recipient, content)
        self.messages_sent += 1


if __name__ == "__main__":
    print("=== Bridge Pattern - Messaging System ===\n")

    service = NotificationService()

    print("SCENARIO 1: Send urgent alert via SMS")
    print("=" * 60)
    urgent_sms = UrgentMessage(SMSSender())
    service.notify_user(
        urgent_sms,
        "+1-555-0123",
        "Server CPU usage at 95%. Please investigate immediately."
    )

    print("SCENARIO 2: Send marketing email")
    print("=" * 60)
    marketing_email = MarketingMessage(EmailSender())
    service.notify_user(
        marketing_email,
        "customer@example.com",
        "Check out our amazing new features! Limited time offer."
    )

    print("SCENARIO 3: Send encrypted message via Slack")
    print("=" * 60)
    encrypted_slack = EncryptedMessage(SlackSender())
    service.notify_user(
        encrypted_slack,
        "security-team",
        "Confidential security audit results for Q1"
    )

    print("SCENARIO 4: Send simple push notification")
    print("=" * 60)
    simple_push = SimpleMessage(PushNotificationSender())
    service.notify_user(
        simple_push,
        "user_device_token_abc123",
        "Your order #12345 has been shipped!"
    )

    print("SCENARIO 5: Same urgent message, different channel (Email)")
    print("=" * 60)
    urgent_email = UrgentMessage(EmailSender())
    service.notify_user(
        urgent_email,
        "admin@example.com",
        "Database backup failed. Immediate action required."
    )

    print("=" * 60)
    print(f"\n📊 Total messages sent: {service.messages_sent}")

    print("\n" + "=" * 60)
    print("🔑 BRIDGE PATTERN BENEFITS:")
    print("=" * 60)
    print("\n1. SEPARATION OF CONCERNS:")
    print("   - Message types (urgent, encrypted, marketing)")
    print("   - Sending mechanisms (email, SMS, push, Slack)")
    print("   - Can change independently")

    print("\n2. FLEXIBILITY:")
    print("   - Add new message types without changing senders")
    print("   - Add new senders without changing message types")
    print("   - Mix and match: Any message type with any sender")

    print("\n3. NO CLASS EXPLOSION:")
    print("   - Without Bridge: 4 message types × 4 senders = 16 classes")
    print("   - With Bridge: 4 message types + 4 senders = 8 classes")

    print("\n4. RUNTIME FLEXIBILITY:")
    print("   - Can switch senders at runtime")
    print("   - Same message type can use different senders")
