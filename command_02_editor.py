"""
Command Pattern - Text Editor with Undo/Redo
============================================

This example demonstrates a more complex use of the Command pattern
with a text editor that supports multiple operations and full undo/redo
functionality using command history.

Features Demonstrated:
1. Command History - Stack of executed commands
2. Undo/Redo - Navigate through command history
3. Multiple Command Types - Different operations on the same receiver
4. State Restoration - Commands store previous state for undo
"""

from abc import ABC, abstractmethod
from typing import List


# ============================================================================
# RECEIVER - Text Document
# ============================================================================

class Document:
    """The receiver that maintains the document content."""

    def __init__(self):
        self.content = ""

    def insert(self, position: int, text: str):
        """Insert text at the specified position."""
        self.content = self.content[:position] + text + self.content[position:]
        print(f"Inserted '{text}' at position {position}")

    def delete(self, position: int, length: int) -> str:
        """Delete text from the specified position and return deleted text."""
        deleted = self.content[position:position + length]
        self.content = self.content[:position] + self.content[position + length:]
        print(f"Deleted '{deleted}' from position {position}")
        return deleted

    def replace(self, position: int, length: int, text: str) -> str:
        """Replace text and return the old text."""
        old_text = self.content[position:position + length]
        self.content = self.content[:position] + text + self.content[position + length:]
        print(f"Replaced '{old_text}' with '{text}' at position {position}")
        return old_text

    def get_content(self) -> str:
        """Get the current document content."""
        return self.content

    def display(self):
        """Display the current document content."""
        print(f"Document: [{self.content}]")


# ============================================================================
# COMMAND INTERFACE
# ============================================================================

class Command(ABC):
    """Abstract base class for all editor commands."""

    @abstractmethod
    def execute(self):
        """Execute the command."""
        pass

    @abstractmethod
    def undo(self):
        """Undo the command."""
        pass

    def get_description(self) -> str:
        """Get a description of the command."""
        return self.__class__.__name__


# ============================================================================
# CONCRETE COMMANDS
# ============================================================================

class InsertCommand(Command):
    """Command to insert text into the document."""

    def __init__(self, document: Document, position: int, text: str):
        self.document = document
        self.position = position
        self.text = text

    def execute(self):
        """Insert text at the position."""
        self.document.insert(self.position, self.text)

    def undo(self):
        """Remove the inserted text."""
        self.document.delete(self.position, len(self.text))

    def get_description(self) -> str:
        return f"Insert '{self.text}' at {self.position}"


class DeleteCommand(Command):
    """Command to delete text from the document."""

    def __init__(self, document: Document, position: int, length: int):
        self.document = document
        self.position = position
        self.length = length
        self.deleted_text = ""  # Store for undo

    def execute(self):
        """Delete text and save it for undo."""
        self.deleted_text = self.document.delete(self.position, self.length)

    def undo(self):
        """Reinsert the deleted text."""
        self.document.insert(self.position, self.deleted_text)

    def get_description(self) -> str:
        return f"Delete {self.length} chars at {self.position}"


class ReplaceCommand(Command):
    """Command to replace text in the document."""

    def __init__(self, document: Document, position: int, length: int, new_text: str):
        self.document = document
        self.position = position
        self.length = length
        self.new_text = new_text
        self.old_text = ""  # Store for undo

    def execute(self):
        """Replace text and save the old text for undo."""
        self.old_text = self.document.replace(self.position, self.length, self.new_text)

    def undo(self):
        """Restore the old text."""
        self.document.replace(self.position, len(self.new_text), self.old_text)

    def get_description(self) -> str:
        return f"Replace at {self.position} with '{self.new_text}'"


# ============================================================================
# MACRO COMMAND - Composite of multiple commands
# ============================================================================

class MacroCommand(Command):
    """
    A command that executes multiple commands as a single unit.
    Useful for complex operations that should be undone together.
    """

    def __init__(self, commands: List[Command], description: str = "Macro"):
        self.commands = commands
        self.description = description

    def execute(self):
        """Execute all commands in order."""
        print(f"[Executing Macro: {self.description}]")
        for command in self.commands:
            command.execute()

    def undo(self):
        """Undo all commands in reverse order."""
        print(f"[Undoing Macro: {self.description}]")
        for command in reversed(self.commands):
            command.undo()

    def get_description(self) -> str:
        return f"Macro: {self.description} ({len(self.commands)} operations)"


# ============================================================================
# INVOKER - Text Editor with Command History
# ============================================================================

class TextEditor:
    """
    The invoker that manages command execution and maintains history
    for undo/redo functionality.
    """

    def __init__(self):
        self.document = Document()
        self.history: List[Command] = []  # Executed commands
        self.current_position = -1  # Current position in history

    def execute_command(self, command: Command):
        """Execute a command and add it to history."""
        # If we're in the middle of history, discard redo commands
        if self.current_position < len(self.history) - 1:
            self.history = self.history[:self.current_position + 1]

        command.execute()
        self.history.append(command)
        self.current_position += 1

    def undo(self):
        """Undo the last command."""
        if self.current_position < 0:
            print("Nothing to undo!")
            return

        print(f"\nUndoing: {self.history[self.current_position].get_description()}")
        self.history[self.current_position].undo()
        self.current_position -= 1

    def redo(self):
        """Redo the next command."""
        if self.current_position >= len(self.history) - 1:
            print("Nothing to redo!")
            return

        self.current_position += 1
        print(f"\nRedoing: {self.history[self.current_position].get_description()}")
        self.history[self.current_position].execute()

    def can_undo(self) -> bool:
        """Check if undo is available."""
        return self.current_position >= 0

    def can_redo(self) -> bool:
        """Check if redo is available."""
        return self.current_position < len(self.history) - 1

    def show_history(self):
        """Display the command history."""
        print("\n--- Command History ---")
        if not self.history:
            print("(empty)")
            return

        for i, command in enumerate(self.history):
            marker = " -> " if i == self.current_position else "    "
            status = "CURRENT" if i == self.current_position else \
                     "DONE" if i < self.current_position else "UNDONE"
            print(f"{marker}[{i}] {command.get_description()} ({status})")

    def display_document(self):
        """Display the current document."""
        self.document.display()


# ============================================================================
# CLIENT CODE
# ============================================================================

def main():
    """Demonstrate the Command pattern with a text editor."""

    print("=" * 70)
    print("COMMAND PATTERN - Text Editor with Undo/Redo")
    print("=" * 70)

    editor = TextEditor()

    print("\n--- Initial Operations ---")
    # Build "Hello World!"
    editor.execute_command(InsertCommand(editor.document, 0, "Hello"))
    editor.display_document()

    editor.execute_command(InsertCommand(editor.document, 5, " World"))
    editor.display_document()

    editor.execute_command(InsertCommand(editor.document, 11, "!"))
    editor.display_document()

    print("\n--- Undo Operations ---")
    editor.undo()  # Remove "!"
    editor.display_document()

    editor.undo()  # Remove " World"
    editor.display_document()

    print("\n--- Redo Operations ---")
    editor.redo()  # Re-add " World"
    editor.display_document()

    editor.redo()  # Re-add "!"
    editor.display_document()

    print("\n--- Delete and Replace ---")
    editor.execute_command(DeleteCommand(editor.document, 6, 5))  # Delete "World"
    editor.display_document()

    editor.execute_command(ReplaceCommand(editor.document, 0, 5, "Hi"))  # Replace "Hello" with "Hi"
    editor.display_document()

    editor.undo()  # Undo replace
    editor.display_document()

    print("\n--- Macro Command Example ---")
    # Create a macro to format text
    doc2 = Document()
    macro = MacroCommand([
        InsertCommand(doc2, 0, "Python"),
        InsertCommand(doc2, 6, " is"),
        InsertCommand(doc2, 9, " awesome"),
        InsertCommand(doc2, 17, "!")
    ], "Write Python Message")

    print("\nExecuting macro on new document:")
    macro.execute()
    doc2.display()

    print("\nUndoing entire macro:")
    macro.undo()
    doc2.display()

    print("\n--- Command History ---")
    editor.show_history()

    print("\n" + "=" * 70)
    print("KEY CONCEPTS DEMONSTRATED:")
    print("=" * 70)
    print("1. Command History: Stack tracks all executed commands")
    print("2. Undo/Redo: Navigate through command history")
    print("3. State Storage: Commands store data needed for undo")
    print("4. Macro Commands: Group multiple commands into one")
    print("5. History Management: Redo stack cleared when new command executed")


if __name__ == "__main__":
    main()


# ============================================================================
# DESIGN NOTES:
# ============================================================================
"""
Why Command Pattern is Perfect for Editors:

1. UNDO/REDO SUPPORT
   - Each command knows how to undo itself
   - History stack enables unlimited undo/redo
   - Commands store necessary state for reversal

2. COMMAND COMPOSITION
   - Macro commands combine simple commands
   - Complex operations become atomic units
   - Enables high-level operations (e.g., "Format Document")

3. COMMAND LOGGING
   - History can be saved/loaded for crash recovery
   - Command sequence can be replayed
   - Useful for debugging and testing

4. EXTENSIBILITY
   - New commands added without modifying editor
   - Each command encapsulates its own logic
   - Open/Closed Principle maintained

5. TESTABILITY
   - Commands can be tested independently
   - Mock receivers for unit testing
   - History can be verified programmatically
"""
