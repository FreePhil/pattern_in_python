"""
BRIDGE PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a notification system for a multi-platform application.
You have different notification types (Welcome, Alert, Reminder)
and different platforms (Web, Mobile, Desktop).

REQUIREMENTS:
1. Create implementation hierarchy for platforms
2. Create abstraction hierarchy for notification types
3. Each notification type should format messages differently
4. Each platform should deliver messages differently
5. Any notification type should work with any platform

Run this file to see the expected output!
"""

# ============================================================
# IMPLEMENTATION HIERARCHY (How to deliver notifications)
# ============================================================

class NotificationPlatform:
    """
    Implementation interface - HOW to deliver notifications

    TODO: Define the interface that all platforms must implement
    """
    def deliver(self, title, message, recipient):
        raise NotImplementedError()


class WebPlatform(NotificationPlatform):
    """
    TODO: Implement web browser notification delivery

    Hints:
    - Show it as a browser notification
    - Include title and message
    - Maybe add a URL?
    """
    def deliver(self, title, message, recipient):
        print(f"🌐 [WEB BROWSER NOTIFICATION]")
        print(f"   To: {recipient}")
        print(f"   Title: {title}")
        print(f"   Message: {message}")
        print(f"   Display: Toast notification in browser")
        print(f"   Action: Click to open dashboard")
        return True


class MobilePlatform(NotificationPlatform):
    """
    TODO: Implement mobile push notification delivery

    Hints:
    - Send as push notification
    - Mobile notifications are usually shorter
    - Include app badge count?
    """
    def deliver(self, title, message, recipient):
        print(f"📱 [MOBILE PUSH NOTIFICATION]")
        print(f"   To: {recipient}")
        print(f"   Title: {title}")
        # Truncate for mobile
        mobile_message = message[:100] + "..." if len(message) > 100 else message
        print(f"   Message: {mobile_message}")
        print(f"   Badge: 🔴 1")
        print(f"   Sound: Default notification sound")
        return True


class DesktopPlatform(NotificationPlatform):
    """
    TODO: Implement desktop notification delivery

    Hints:
    - Show as system notification
    - Can be more detailed than mobile
    - Maybe include actions (buttons)?
    """
    def deliver(self, title, message, recipient):
        print(f"🖥️  [DESKTOP SYSTEM NOTIFICATION]")
        print(f"   To: {recipient}")
        print(f"   Title: {title}")
        print(f"   Message: {message}")
        print(f"   Position: Bottom right corner")
        print(f"   Actions: [Dismiss] [View Details]")
        return True


class EmailPlatform(NotificationPlatform):
    """
    TODO: Implement email notification delivery

    Hints:
    - Send as email
    - Include formatted subject and body
    - Add signature?
    """
    def deliver(self, title, message, recipient):
        print(f"📧 [EMAIL NOTIFICATION]")
        print(f"   To: {recipient}")
        print(f"   Subject: {title}")
        print(f"   Body:")
        print(f"   {message}")
        print(f"   ")
        print(f"   Best regards,")
        print(f"   The Notification System")
        return True


# ============================================================
# ABSTRACTION HIERARCHY (Types of notifications)
# ============================================================

class Notification:
    """
    Abstraction - WHAT kind of notification

    TODO: Create base class that holds a reference to the platform
    """
    def __init__(self, platform):
        self.platform = platform  # Bridge to implementation!

    def send(self, recipient):
        raise NotImplementedError()


class WelcomeNotification(Notification):
    """
    TODO: Implement welcome notification

    Hints:
    - Friendly, welcoming message
    - Maybe include getting started tips
    - Call platform.deliver() with appropriate content
    """
    def send(self, recipient):
        title = "Welcome! 🎉"
        message = (
            f"Hello {recipient}! Welcome to our platform. "
            "We're excited to have you here. "
            "Check out our getting started guide to begin your journey!"
        )
        print("\n💌 WELCOME NOTIFICATION")
        print("=" * 60)
        return self.platform.deliver(title, message, recipient)


class AlertNotification(Notification):
    """
    TODO: Implement alert notification

    Hints:
    - Urgent, attention-grabbing message
    - Include severity level
    - Call platform.deliver() with appropriate content
    """
    def __init__(self, platform, severity="HIGH"):
        super().__init__(platform)
        self.severity = severity

    def send(self, recipient):
        title = f"⚠️  ALERT [{self.severity}]"
        message = (
            f"Attention {recipient}: This is a {self.severity} priority alert. "
            "Immediate action may be required. Please check your dashboard "
            "for more details."
        )
        print(f"\n🚨 ALERT NOTIFICATION (Severity: {self.severity})")
        print("=" * 60)
        return self.platform.deliver(title, message, recipient)


class ReminderNotification(Notification):
    """
    TODO: Implement reminder notification

    Hints:
    - Gentle reminder message
    - Include what they need to be reminded about
    - Call platform.deliver() with appropriate content
    """
    def __init__(self, platform, task):
        super().__init__(platform)
        self.task = task

    def send(self, recipient):
        title = "🔔 Reminder"
        message = (
            f"Hi {recipient}, this is a friendly reminder about: {self.task}. "
            "Don't forget to complete this task!"
        )
        print(f"\n⏰ REMINDER NOTIFICATION")
        print("=" * 60)
        return self.platform.deliver(title, message, recipient)


class PromotionalNotification(Notification):
    """
    TODO: Bonus - Implement promotional notification

    Hints:
    - Marketing message
    - Include offer details
    - Add unsubscribe option
    """
    def __init__(self, platform, offer):
        super().__init__(platform)
        self.offer = offer

    def send(self, recipient):
        title = "🎁 Special Offer Just For You!"
        message = (
            f"Dear {recipient}, {self.offer} "
            "Limited time only! Click here to claim your offer. "
            "Reply STOP to unsubscribe."
        )
        print(f"\n📢 PROMOTIONAL NOTIFICATION")
        print("=" * 60)
        return self.platform.deliver(title, message, recipient)


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class NotificationManager:
    """Manager that sends notifications through various platforms"""
    def __init__(self):
        self.sent_count = 0

    def send_notification(self, notification, recipient):
        success = notification.send(recipient)
        if success:
            self.sent_count += 1
        print()

    def get_stats(self):
        return f"Total notifications sent: {self.sent_count}"


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("      BRIDGE PATTERN - Notification System Exercise")
    print("="*70)

    manager = NotificationManager()

    # Test 1: Welcome notification on different platforms
    print("\n" + "="*70)
    print("TEST 1: Welcome notification across all platforms")
    print("="*70)

    manager.send_notification(
        WelcomeNotification(WebPlatform()),
        "Alice"
    )

    manager.send_notification(
        WelcomeNotification(MobilePlatform()),
        "Bob"
    )

    manager.send_notification(
        WelcomeNotification(DesktopPlatform()),
        "Charlie"
    )

    # Test 2: Alert notifications with different severities
    print("\n" + "="*70)
    print("TEST 2: Alert notifications with different severities")
    print("="*70)

    manager.send_notification(
        AlertNotification(MobilePlatform(), "CRITICAL"),
        "SecurityTeam"
    )

    manager.send_notification(
        AlertNotification(EmailPlatform(), "MEDIUM"),
        "admin@example.com"
    )

    # Test 3: Reminders
    print("\n" + "="*70)
    print("TEST 3: Reminder notifications")
    print("="*70)

    manager.send_notification(
        ReminderNotification(DesktopPlatform(), "Submit quarterly report"),
        "Manager"
    )

    manager.send_notification(
        ReminderNotification(MobilePlatform(), "Team meeting at 3 PM"),
        "TeamLead"
    )

    # Test 4: Promotional
    print("\n" + "="*70)
    print("TEST 4: Promotional notification")
    print("="*70)

    manager.send_notification(
        PromotionalNotification(
            EmailPlatform(),
            "Get 50% off your next purchase!"
        ),
        "customer@example.com"
    )

    # Test 5: Runtime platform switching
    print("\n" + "="*70)
    print("TEST 5: Runtime platform switching (same notification type)")
    print("="*70)

    reminder = ReminderNotification(WebPlatform(), "Update your password")
    manager.send_notification(reminder, "User123")

    # Switch platform at runtime!
    reminder.platform = MobilePlatform()
    manager.send_notification(reminder, "User123")

    # Statistics
    print("="*70)
    print(manager.get_stats())
    print("="*70)

    print("\n" + "="*70)
    print("KEY LEARNING POINTS:")
    print("="*70)
    print("""
1. TWO SEPARATE HIERARCHIES:
   Abstraction:     Notification types (Welcome, Alert, Reminder, Promo)
   Implementation:  Platforms (Web, Mobile, Desktop, Email)

2. INDEPENDENCE:
   ✓ Add new notification types without changing platforms
   ✓ Add new platforms without changing notification types

3. FLEXIBILITY:
   ✓ Any notification type works with any platform
   ✓ Can switch platforms at runtime
   ✓ 4 notification types × 4 platforms = only 8 classes!
   ✓ Without Bridge: Would need 16 classes (class explosion)!

4. REAL-WORLD BENEFITS:
   ✓ Same welcome message can go via web, mobile, or email
   ✓ Same alert can be sent to any platform
   ✓ Easy to add new platforms (Slack, Discord, etc.)
   ✓ Easy to add new notification types (Invoice, Update, etc.)
""")

    print("\n" + "="*70)
    print("🎯 Challenge: Add a SlackPlatform implementation!")
    print("   Hint: Create a new class that inherits from NotificationPlatform")
    print("="*70)
