"""
STATE PATTERN - Document Workflow Example

Scenario: A document publishing system where documents go through
different states with different permissions and actions.

States:
- Draft: Author can edit
- Moderation: Moderator can approve/reject
- Published: Public, read-only
- Archived: Read-only, hidden from public
"""

from datetime import datetime


# ============================================================
# STATE INTERFACE
# ============================================================

class DocumentState:
    """Base state for document"""
    def publish(self, document):
        raise NotImplementedError()

    def approve(self, document, user):
        raise NotImplementedError()

    def reject(self, document, user, reason):
        raise NotImplementedError()

    def archive(self, document):
        raise NotImplementedError()

    def edit(self, document, content):
        raise NotImplementedError()

    def get_status_display(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE STATES
# ============================================================

class DraftState(DocumentState):
    """Document is being written"""
    def publish(self, document):
        print("📝 Submitting document for moderation...")
        document.submitted_at = datetime.now()
        document.set_state(ModerationState())

    def approve(self, document, user):
        print("❌ Cannot approve a draft. Submit for moderation first!")

    def reject(self, document, user, reason):
        print("❌ Cannot reject a draft!")

    def archive(self, document):
        print("📦 Archiving draft...")
        document.set_state(ArchivedState())

    def edit(self, document, content):
        print(f"✏️  Editing document...")
        document.content = content
        document.modified_at = datetime.now()

    def get_status_display(self):
        return "📝 DRAFT"


class ModerationState(DocumentState):
    """Document submitted, waiting for approval"""
    def publish(self, document):
        print("❌ Document is already in moderation!")

    def approve(self, document, user):
        if user.role != "moderator":
            print(f"❌ Only moderators can approve! You are: {user.role}")
            return

        print(f"✅ Document approved by {user.name}")
        document.approved_by = user.name
        document.published_at = datetime.now()
        document.set_state(PublishedState())

    def reject(self, document, user, reason):
        if user.role != "moderator":
            print(f"❌ Only moderators can reject! You are: {user.role}")
            return

        print(f"❌ Document rejected by {user.name}")
        print(f"   Reason: {reason}")
        document.rejection_reason = reason
        document.set_state(DraftState())

    def archive(self, document):
        print("❌ Cannot archive document in moderation!")

    def edit(self, document, content):
        print("❌ Cannot edit document in moderation! Wait for approval/rejection.")

    def get_status_display(self):
        return "🔍 IN MODERATION"


class PublishedState(DocumentState):
    """Document is published and public"""
    def publish(self, document):
        print("ℹ️  Document is already published!")

    def approve(self, document, user):
        print("ℹ️  Document is already approved!")

    def reject(self, document, user, reason):
        print("❌ Cannot reject published document! Archive it first.")

    def archive(self, document):
        print("📦 Archiving published document...")
        document.archived_at = datetime.now()
        document.set_state(ArchivedState())

    def edit(self, document, content):
        print("❌ Cannot edit published document! Archive and create new version.")

    def get_status_display(self):
        return "✅ PUBLISHED"


class ArchivedState(DocumentState):
    """Document is archived"""
    def publish(self, document):
        print("❌ Cannot publish archived document! Create new version.")

    def approve(self, document, user):
        print("❌ Cannot approve archived document!")

    def reject(self, document, user, reason):
        print("❌ Cannot reject archived document!")

    def archive(self, document):
        print("ℹ️  Document is already archived!")

    def edit(self, document, content):
        print("❌ Cannot edit archived document! Create new version.")

    def get_status_display(self):
        return "📦 ARCHIVED"


# ============================================================
# CONTEXT
# ============================================================

class Document:
    """Document that goes through workflow states"""
    def __init__(self, title, author, content):
        self.title = title
        self.author = author
        self.content = content
        self._state = DraftState()

        # Timestamps
        self.created_at = datetime.now()
        self.modified_at = datetime.now()
        self.submitted_at = None
        self.published_at = None
        self.archived_at = None

        # Metadata
        self.approved_by = None
        self.rejection_reason = None

    def set_state(self, state):
        """Change document state"""
        old_status = self._state.get_status_display()
        self._state = state
        new_status = self._state.get_status_display()
        print(f"   State changed: {old_status} → {new_status}")

    def publish(self):
        """Submit for publication"""
        self._state.publish(self)

    def approve(self, user):
        """Approve document"""
        self._state.approve(self, user)

    def reject(self, user, reason):
        """Reject document"""
        self._state.reject(self, user, reason)

    def archive(self):
        """Archive document"""
        self._state.archive(self)

    def edit(self, content):
        """Edit document content"""
        self._state.edit(self, content)

    def get_status(self):
        """Get current status"""
        return self._state.get_status_display()

    def show_info(self):
        """Display document information"""
        print(f"\n{'='*60}")
        print(f"Document: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {self.get_status()}")
        print(f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        if self.published_at:
            print(f"Published: {self.published_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Approved by: {self.approved_by}")
        if self.rejection_reason:
            print(f"Last rejection: {self.rejection_reason}")
        print(f"{'='*60}")


# ============================================================
# USER
# ============================================================

class User:
    """User with a role"""
    def __init__(self, name, role):
        self.name = name
        self.role = role  # "author", "moderator", "admin"


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("    State Pattern - Document Workflow System")
    print("="*60)

    # Create users
    alice = User("Alice", "author")
    bob = User("Bob", "moderator")
    charlie = User("Charlie", "author")

    # Create a document
    doc = Document(
        "Introduction to Design Patterns",
        alice.name,
        "Design patterns are reusable solutions to common problems..."
    )

    doc.show_info()

    # Workflow 1: Draft → Moderation → Published
    print("\n" + "="*60)
    print("WORKFLOW 1: Normal Publication Flow")
    print("="*60)

    print("\n1. Try to edit (allowed in draft):")
    doc.edit("Updated content with more examples...")

    print("\n2. Submit for moderation:")
    doc.publish()

    print("\n3. Try to edit (not allowed in moderation):")
    doc.edit("Trying to edit...")

    print("\n4. Author tries to approve (not allowed):")
    doc.approve(alice)

    print("\n5. Moderator approves:")
    doc.approve(bob)

    print("\n6. Try to edit published document:")
    doc.edit("Trying to edit published doc...")

    doc.show_info()

    # Workflow 2: Rejection and resubmission
    print("\n\n" + "="*60)
    print("WORKFLOW 2: Rejection and Resubmission")
    print("="*60)

    doc2 = Document(
        "Advanced Python Techniques",
        charlie.name,
        "This article covers advanced Python..."
    )

    print("\n1. Submit for moderation:")
    doc2.publish()

    print("\n2. Moderator rejects:")
    doc2.reject(bob, "Needs more examples and better formatting")

    doc2.show_info()

    print("\n3. Author edits (back in draft):")
    doc2.edit("Revised content with examples...")

    print("\n4. Resubmit:")
    doc2.publish()

    print("\n5. Approve:")
    doc2.approve(bob)

    # Workflow 3: Archiving
    print("\n\n" + "="*60)
    print("WORKFLOW 3: Archiving")
    print("="*60)

    print("\n1. Archive published document:")
    doc.archive()

    print("\n2. Try to edit archived document:")
    doc.edit("Cannot edit this...")

    print("\n3. Try to publish archived document:")
    doc.publish()

    doc.show_info()

    # Summary
    print("\n\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. STATE TRANSITIONS:
   Draft → Moderation → Published → Archived
              ↓
           Draft (if rejected)

2. STATE-BASED PERMISSIONS:
   - Draft: Can edit, can submit
   - Moderation: Cannot edit, moderator can approve/reject
   - Published: Cannot edit, can archive
   - Archived: Cannot edit, cannot publish

3. ROLE-BASED ACTIONS:
   - Author: Can edit drafts
   - Moderator: Can approve/reject in moderation

4. BENEFITS:
   ✓ Clear workflow definition
   ✓ State-specific logic encapsulated
   ✓ Easy to add new states (e.g., "Scheduled")
   ✓ Prevents invalid operations

5. WITHOUT STATE PATTERN:
   def edit(self, content):
       if self.status == "draft":
           self.content = content
       elif self.status == "moderation":
           print("Cannot edit!")
       elif self.status == "published":
           print("Cannot edit!")
       # Messy! Every method has this logic!

6. WITH STATE PATTERN:
   ✓ Each state knows what's allowed
   ✓ No if/else checking status everywhere
   ✓ Clean, maintainable code
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD USES:")
    print("="*60)
    print("""
- Content Management Systems (WordPress, Drupal)
- Order processing (Pending → Paid → Shipped → Delivered)
- Pull requests (Open → Review → Merged/Closed)
- Bug tracking (New → Assigned → Fixed → Verified → Closed)
- User accounts (Active → Suspended → Banned → Deleted)
""")
