"""
FACTORY METHOD PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a notification system for a multi-channel communication
platform. The system needs to send notifications via different channels:
Email, SMS, Push Notifications, and Slack.

Each notification type has different formatting, delivery methods, and
metadata requirements.

REQUIREMENTS:
1. Create a Notification base class with common interface
2. Create concrete notification types (Email, SMS, Push, Slack)
3. Create NotificationSender factory with factory method
4. Create concrete senders for each channel
5. Support different urgency levels (Info, Warning, Critical)
6. Add template methods for common notification workflows

Run this file to see the expected output!
"""

# ============================================================
# PRODUCT INTERFACE
# ============================================================

class Notification:
    """
    Base notification class

    Attributes to include:
    - recipient, subject, message
    - urgency (info, warning, critical)
    - timestamp
    """
    def __init__(self, recipient, subject, message, urgency="info"):
        self.recipient = recipient
        self.subject = subject
        self.message = message
        self.urgency = urgency
        self.timestamp = None

    def format_message(self):
        """Format the message for this notification type"""
        raise NotImplementedError()

    def send(self):
        """Send the notification"""
        raise NotImplementedError()

    def get_delivery_status(self):
        """Get delivery confirmation"""
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS
# ============================================================

class EmailNotification(Notification):
    """Email notification with HTML formatting"""

    def format_message(self):
        urgency_colors = {
            "info": "#3498db",
            "warning": "#f39c12",
            "critical": "#e74c3c"
        }
        color = urgency_colors.get(self.urgency, "#3498db")

        return f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        .notification {{
            border-left: 4px solid {color};
            padding: 20px;
            font-family: Arial, sans-serif;
        }}
        .urgency {{
            color: {color};
            font-weight: bold;
            text-transform: uppercase;
        }}
    </style>
</head>
<body>
    <div class="notification">
        <div class="urgency">[{self.urgency}]</div>
        <h2>{self.subject}</h2>
        <p>{self.message}</p>
    </div>
</body>
</html>
"""

    def send(self):
        formatted = self.format_message()
        return f"Email sent to {self.recipient} via SMTP\nContent: {len(formatted)} bytes"

    def get_delivery_status(self):
        return f"Email delivered to {self.recipient} (opened: pending)"


class SMSNotification(Notification):
    """SMS notification with character limit"""

    def format_message(self):
        # SMS has 160 character limit
        urgency_prefix = {
            "info": "[INFO]",
            "warning": "[WARN]",
            "critical": "[URGENT]"
        }
        prefix = urgency_prefix.get(self.urgency, "[INFO]")

        # Calculate available space
        max_length = 160 - len(prefix) - len(self.subject) - 4  # 4 for spacing
        truncated_message = self.message[:max_length]
        if len(self.message) > max_length:
            truncated_message += "..."

        return f"{prefix} {self.subject}: {truncated_message}"

    def send(self):
        formatted = self.format_message()
        return f"SMS sent to {self.recipient} via Twilio\nMessage: '{formatted}'"

    def get_delivery_status(self):
        return f"SMS delivered to {self.recipient} (160 chars)"


class PushNotification(Notification):
    """Push notification for mobile apps"""

    def format_message(self):
        urgency_icons = {
            "info": "ℹ️",
            "warning": "⚠️",
            "critical": "🚨"
        }
        icon = urgency_icons.get(self.urgency, "ℹ️")

        return {
            "title": f"{icon} {self.subject}",
            "body": self.message,
            "badge": 1,
            "sound": "default" if self.urgency == "info" else "alarm",
            "priority": "high" if self.urgency == "critical" else "normal",
            "data": {
                "urgency": self.urgency,
                "timestamp": "2024-01-15T10:30:00Z"
            }
        }

    def send(self):
        formatted = self.format_message()
        return f"Push notification sent to {self.recipient} via FCM/APNS\nPayload: {formatted}"

    def get_delivery_status(self):
        return f"Push delivered to {self.recipient} (device: online)"


class SlackNotification(Notification):
    """Slack notification with rich formatting"""

    def format_message(self):
        urgency_colors = {
            "info": "#36a64f",
            "warning": "#ff9800",
            "critical": "#ff0000"
        }
        color = urgency_colors.get(self.urgency, "#36a64f")

        return {
            "text": f"*{self.subject}*",
            "attachments": [
                {
                    "color": color,
                    "fields": [
                        {
                            "title": "Urgency",
                            "value": self.urgency.upper(),
                            "short": True
                        },
                        {
                            "title": "Message",
                            "value": self.message,
                            "short": False
                        }
                    ]
                }
            ]
        }

    def send(self):
        formatted = self.format_message()
        return f"Slack message sent to {self.recipient} via Webhook\nChannel: #{self.recipient}"

    def get_delivery_status(self):
        return f"Slack message posted to #{self.recipient}"


# ============================================================
# CREATOR (Factory)
# ============================================================

class NotificationSender:
    """
    Abstract notification sender - defines factory method
    """

    def create_notification(self, recipient, subject, message, urgency="info"):
        """Factory method - subclasses override this"""
        raise NotImplementedError()

    def send_notification(self, recipient, subject, message, urgency="info"):
        """Template method - creates and sends notification"""
        print(f"\n{'=' * 70}")
        print(f"Sending {self.get_channel_name()} notification [{urgency.upper()}]")
        print("=" * 70)

        # Create notification using factory method
        notification = self.create_notification(recipient, subject, message, urgency)

        # Format
        formatted = notification.format_message()
        print(f"Formatted message:")
        print(f"{formatted}\n")

        # Send
        result = notification.send()
        print(f"Send result: {result}")

        # Confirm
        status = notification.get_delivery_status()
        print(f"Status: {status}")

        return notification

    def send_bulk_notifications(self, recipients, subject, message, urgency="info"):
        """Template method - send to multiple recipients"""
        print(f"\n{'=' * 70}")
        print(f"Bulk sending {self.get_channel_name()} notifications to {len(recipients)} recipients")
        print("=" * 70)

        notifications = []
        for recipient in recipients:
            notification = self.create_notification(recipient, subject, message, urgency)
            result = notification.send()
            print(f"✓ {recipient}: {result}")
            notifications.append(notification)

        return notifications

    def get_channel_name(self):
        """Get channel name for logging"""
        return self.__class__.__name__.replace("Sender", "")


# ============================================================
# CONCRETE CREATORS
# ============================================================

class EmailSender(NotificationSender):
    """Sends email notifications"""

    def create_notification(self, recipient, subject, message, urgency="info"):
        return EmailNotification(recipient, subject, message, urgency)


class SMSSender(NotificationSender):
    """Sends SMS notifications"""

    def create_notification(self, recipient, subject, message, urgency="info"):
        return SMSNotification(recipient, subject, message, urgency)


class PushSender(NotificationSender):
    """Sends push notifications"""

    def create_notification(self, recipient, subject, message, urgency="info"):
        return PushNotification(recipient, subject, message, urgency)


class SlackSender(NotificationSender):
    """Sends Slack notifications"""

    def create_notification(self, recipient, subject, message, urgency="info"):
        return SlackNotification(recipient, subject, message, urgency)


# ============================================================
# MULTI-CHANNEL NOTIFIER (Advanced)
# ============================================================

class MultiChannelNotifier:
    """Send notifications across multiple channels"""

    def __init__(self):
        self.channels = {
            "email": EmailSender(),
            "sms": SMSSender(),
            "push": PushSender(),
            "slack": SlackSender()
        }

    def notify(self, recipient, subject, message, channels=None, urgency="info"):
        """Send notification to specified channels"""
        if channels is None:
            channels = ["email"]  # Default to email

        print(f"\n{'=' * 70}")
        print(f"Multi-channel notification: {channels}")
        print("=" * 70)

        results = {}
        for channel_name in channels:
            sender = self.channels.get(channel_name)
            if sender:
                notification = sender.send_notification(recipient, subject, message, urgency)
                results[channel_name] = notification
            else:
                print(f"Warning: Unknown channel '{channel_name}'")

        return results

    def notify_by_urgency(self, recipient, subject, message, urgency="info"):
        """Auto-select channels based on urgency"""
        channel_map = {
            "info": ["email"],
            "warning": ["email", "slack"],
            "critical": ["email", "sms", "push", "slack"]
        }

        channels = channel_map.get(urgency, ["email"])
        print(f"\nAuto-selecting channels for urgency '{urgency}': {channels}")

        return self.notify(recipient, subject, message, channels, urgency)


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("      Factory Method Pattern - Notification System")
    print("=" * 70)

    # Test 1: Individual channel notifications
    print("\n" + "=" * 70)
    print("TEST 1: Individual Channel Notifications")
    print("=" * 70)

    # Email
    email_sender = EmailSender()
    email_sender.send_notification(
        "john@example.com",
        "Welcome to our platform",
        "Thank you for signing up! We're excited to have you on board.",
        "info"
    )

    # SMS
    sms_sender = SMSSender()
    sms_sender.send_notification(
        "+1-555-0100",
        "Verification Code",
        "Your verification code is 123456. It will expire in 10 minutes.",
        "warning"
    )

    # Push
    push_sender = PushSender()
    push_sender.send_notification(
        "device-token-abc123",
        "New Message",
        "You have a new message from Alice",
        "info"
    )

    # Slack
    slack_sender = SlackSender()
    slack_sender.send_notification(
        "engineering",
        "Deployment Complete",
        "Version 2.1.0 has been successfully deployed to production.",
        "info"
    )

    # Test 2: Different urgency levels
    print("\n\n" + "=" * 70)
    print("TEST 2: Different Urgency Levels")
    print("=" * 70)

    urgencies = ["info", "warning", "critical"]
    messages = {
        "info": "System maintenance scheduled for this weekend",
        "warning": "Your account will expire in 7 days",
        "critical": "Security breach detected! Change your password immediately!"
    }

    for urgency in urgencies:
        email_sender.send_notification(
            "admin@example.com",
            f"{urgency.upper()} Alert",
            messages[urgency],
            urgency
        )

    # Test 3: Bulk notifications
    print("\n\n" + "=" * 70)
    print("TEST 3: Bulk Notifications")
    print("=" * 70)

    recipients = [
        "alice@example.com",
        "bob@example.com",
        "charlie@example.com"
    ]

    email_sender.send_bulk_notifications(
        recipients,
        "Team Meeting",
        "Don't forget about the team meeting tomorrow at 2 PM",
        "info"
    )

    # Test 4: Multi-channel notifications
    print("\n\n" + "=" * 70)
    print("TEST 4: Multi-Channel Notifications")
    print("=" * 70)

    multi_notifier = MultiChannelNotifier()

    multi_notifier.notify(
        "user@example.com",
        "Password Changed",
        "Your password was successfully changed. If this wasn't you, contact support immediately.",
        channels=["email", "sms", "push"],
        urgency="warning"
    )

    # Test 5: Auto-select channels by urgency
    print("\n\n" + "=" * 70)
    print("TEST 5: Auto-Select Channels by Urgency")
    print("=" * 70)

    # Info - only email
    multi_notifier.notify_by_urgency(
        "user@example.com",
        "Newsletter",
        "Check out this month's newsletter!",
        urgency="info"
    )

    # Warning - email + slack
    multi_notifier.notify_by_urgency(
        "devops-team",
        "High CPU Usage",
        "Server CPU usage is at 85%",
        urgency="warning"
    )

    # Critical - all channels
    multi_notifier.notify_by_urgency(
        "admin@example.com",
        "System Down",
        "Production server is not responding!",
        urgency="critical"
    )

    # Test 6: Polymorphism demonstration
    print("\n\n" + "=" * 70)
    print("TEST 6: Polymorphism - Same Code, Different Channels")
    print("=" * 70)

    def send_alert(sender, recipient, issue):
        """Client code doesn't know which sender type"""
        return sender.send_notification(
            recipient,
            "System Alert",
            issue,
            "critical"
        )

    senders = [
        EmailSender(),
        SMSSender(),
        PushSender(),
        SlackSender()
    ]

    recipients_by_channel = [
        "ops@example.com",
        "+1-555-0200",
        "device-xyz789",
        "alerts"
    ]

    for sender, recipient in zip(senders, recipients_by_channel):
        send_alert(sender, recipient, "Database connection lost!")

    print("\n\n" + "=" * 70)
    print("KEY LEARNING POINTS:")
    print("=" * 70)
    print("""
1. FACTORY METHOD PATTERN:
   ✓ NotificationSender defines create_notification()
   ✓ Each concrete sender creates specific notification type
   ✓ Template methods (send_notification, send_bulk) use factory method
   ✓ Client works with abstract NotificationSender

2. DIFFERENT NOTIFICATION CHANNELS:
   ✓ Email: HTML formatting, SMTP delivery
   ✓ SMS: Character limit, plain text
   ✓ Push: JSON payload, FCM/APNS
   ✓ Slack: Rich attachments, webhooks

3. URGENCY LEVELS:
   ✓ Info: Normal notifications
   ✓ Warning: Important updates
   ✓ Critical: Immediate action required
   ✓ Each channel formats urgency differently

4. BENEFITS DEMONSTRATED:
   ✓ Easy to add new channels (WhatsApp, Telegram, etc.)
   ✓ Each channel isolated and testable
   ✓ Consistent interface for all channels
   ✓ Template methods reduce code duplication

5. REAL-WORLD APPLICATIONS:
   ✓ Alert systems (PagerDuty, Opsgenie)
   ✓ Marketing platforms (Mailchimp, SendGrid)
   ✓ Social media managers
   ✓ Customer communication platforms

6. MULTI-CHANNEL STRATEGY:
   ✓ Info: Single channel (email)
   ✓ Warning: Multiple channels (email + slack)
   ✓ Critical: All channels for maximum reach
   ✓ Ensures important messages get through

7. EXTENSIBILITY:
   Adding new channel (e.g., WhatsApp):
   - class WhatsAppNotification(Notification): ...
   - class WhatsAppSender(NotificationSender): ...
   - Add to MultiChannelNotifier.channels
   No changes to existing code!

8. TEMPLATE METHOD PATTERN (Bonus):
   ✓ send_notification() is a template method
   ✓ Defines notification workflow
   ✓ Uses factory method for creation
   ✓ Same flow for all channels

9. WITHOUT FACTORY PATTERN:
   ❌ if channel == "email": ...
   ❌ Hard to test each channel independently
   ❌ Duplicated code for similar operations
   ❌ Violates Open/Closed Principle

10. WITH FACTORY PATTERN:
    ✅ Each channel is a separate class
    ✅ Easy to test with mocks
    ✅ Reusable template methods
    ✅ Follows SOLID principles
""")

    print("\n" + "=" * 70)
    print("PRACTICAL USAGE SCENARIOS:")
    print("=" * 70)
    print("""
1. USER AUTHENTICATION:
   - Email: Verification links
   - SMS: 2FA codes
   - Push: Login notifications

2. E-COMMERCE:
   - Email: Order confirmations
   - SMS: Delivery updates
   - Push: Flash sales

3. MONITORING SYSTEMS:
   - Info: Daily reports (email)
   - Warning: Resource alerts (email + Slack)
   - Critical: System down (all channels)

4. SOCIAL PLATFORMS:
   - Email: Weekly digest
   - Push: Real-time interactions
   - SMS: Important account changes

5. CUSTOMER SUPPORT:
   - Email: Ticket updates
   - SMS: Appointment reminders
   - Slack: Internal team notifications

6. FINANCIAL SERVICES:
   - Email: Statements
   - SMS: Transaction alerts
   - Push: Stock price alerts
""")

    print("\n" + "=" * 70)
    print("CHALLENGE:")
    print("=" * 70)
    print("""
Extend the notification system with:

1. NOTIFICATION TEMPLATES:
   - Pre-defined message templates
   - Variable substitution
   - Multi-language support

2. DELIVERY SCHEDULING:
   - Send at specific time
   - Retry failed deliveries
   - Rate limiting

3. USER PREFERENCES:
   - Users choose preferred channels
   - Quiet hours (no SMS at night)
   - Frequency caps

4. ANALYTICS:
   - Track delivery rates
   - Open/click rates
   - Channel effectiveness

5. A/B TESTING:
   - Test different message versions
   - Track which performs better
   - Optimize based on results
""")
