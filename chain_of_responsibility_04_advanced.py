"""
CHAIN OF RESPONSIBILITY PATTERN - Advanced Concepts

This example explores advanced variations of the pattern:

1. CLASSIC CHAIN - Request stops at first handler that can process it
2. PIPELINE CHAIN - Every handler processes the request (like middleware)
3. DYNAMIC CHAIN - Handlers can be added/removed at runtime

Python also supports a functional approach using decorators!
"""

from abc import ABC, abstractmethod


# ============================================================
# APPROACH 1: CLASSIC CHAIN (Stop at first match)
# ============================================================

class ClassicHandler(ABC):
    """Classic chain - first handler to match processes the request"""
    def __init__(self, name):
        self.name = name
        self._next = None

    def set_next(self, handler):
        self._next = handler
        return handler

    def handle(self, request):
        if self.can_handle(request):
            return self.process(request)
        elif self._next:
            return self._next.handle(request)
        return None

    @abstractmethod
    def can_handle(self, request):
        pass

    @abstractmethod
    def process(self, request):
        pass


class SpamFilter(ClassicHandler):
    SPAM_WORDS = {"free money", "click here", "winner"}

    def can_handle(self, request):
        return any(word in request.lower() for word in self.SPAM_WORDS)

    def process(self, request):
        return f"[{self.name}] BLOCKED as spam: '{request}'"


class ProfanityFilter(ClassicHandler):
    BAD_WORDS = {"badword1", "badword2"}

    def can_handle(self, request):
        return any(word in request.lower() for word in self.BAD_WORDS)

    def process(self, request):
        return f"[{self.name}] BLOCKED for profanity: '{request}'"


class ContentPassthrough(ClassicHandler):
    def can_handle(self, request):
        return True  # Catch-all

    def process(self, request):
        return f"[{self.name}] APPROVED: '{request}'"


# ============================================================
# APPROACH 2: PIPELINE CHAIN (All handlers process)
# ============================================================

class PipelineHandler(ABC):
    """Pipeline - every handler transforms the data and passes it along"""
    def __init__(self, name):
        self.name = name
        self._next = None

    def set_next(self, handler):
        self._next = handler
        return handler

    def handle(self, data):
        result = self.process(data)
        print(f"  [{self.name}] → {result}")
        if self._next:
            return self._next.handle(result)
        return result

    @abstractmethod
    def process(self, data):
        pass


class StripWhitespace(PipelineHandler):
    def process(self, data):
        return data.strip()


class Lowercase(PipelineHandler):
    def process(self, data):
        return data.lower()


class RemoveSpecialChars(PipelineHandler):
    def process(self, data):
        return ''.join(c for c in data if c.isalnum() or c.isspace())


class ReplaceSpaces(PipelineHandler):
    def process(self, data):
        return data.replace(' ', '_')


# ============================================================
# APPROACH 3: DYNAMIC CHAIN (Add/remove at runtime)
# ============================================================

class DynamicChain:
    """A chain where handlers can be added/removed dynamically"""
    def __init__(self):
        self.handlers = []

    def add_handler(self, handler):
        """Add a handler to the end of the chain"""
        self.handlers.append(handler)
        return self

    def remove_handler(self, handler):
        """Remove a handler from the chain"""
        self.handlers.remove(handler)
        return self

    def handle(self, request):
        """Pass request through all handlers in order"""
        for handler in self.handlers:
            result = handler(request)
            if result is not None:
                return result
        return None


# Simple handler functions for the dynamic chain
def handle_greeting(msg):
    if msg.lower().startswith("hello"):
        return f"Greeting handler: Hi there! You said '{msg}'"
    return None

def handle_question(msg):
    if msg.strip().endswith("?"):
        return f"Question handler: That's a great question! '{msg}'"
    return None

def handle_complaint(msg):
    complaint_words = {"angry", "upset", "terrible", "worst"}
    if any(word in msg.lower() for word in complaint_words):
        return f"Complaint handler: Sorry to hear that! '{msg}'"
    return None

def handle_default(msg):
    return f"Default handler: Received '{msg}'"


if __name__ == "__main__":
    print("=== Chain of Responsibility - Advanced Concepts ===\n")

    # ---- Classic Chain Demo ----
    print("1. CLASSIC CHAIN (Stop at first match)")
    print("=" * 50)

    spam = SpamFilter("Spam")
    profanity = ProfanityFilter("Profanity")
    passthrough = ContentPassthrough("Content")
    spam.set_next(profanity).set_next(passthrough)

    messages = [
        "Hello, how are you?",
        "Click here for free money!",
        "Normal business email",
    ]

    for msg in messages:
        result = spam.handle(msg)
        print(f"  {result}")

    # ---- Pipeline Chain Demo ----
    print(f"\n\n2. PIPELINE CHAIN (All handlers process)")
    print("=" * 50)

    strip_ws = StripWhitespace("Strip")
    lower = Lowercase("Lower")
    remove_special = RemoveSpecialChars("CleanChars")
    replace_spaces = ReplaceSpaces("Underscores")

    strip_ws.set_next(lower).set_next(remove_special).set_next(replace_spaces)

    test_inputs = [
        "  Hello World!  ",
        "  My Cool Blog Post #2024!  ",
    ]

    for text in test_inputs:
        print(f"\n  Input: '{text}'")
        result = strip_ws.handle(text)
        print(f"  Final: '{result}'")

    # ---- Dynamic Chain Demo ----
    print(f"\n\n3. DYNAMIC CHAIN (Add/remove at runtime)")
    print("=" * 50)

    chain = DynamicChain()
    chain.add_handler(handle_greeting)
    chain.add_handler(handle_question)
    chain.add_handler(handle_complaint)
    chain.add_handler(handle_default)

    test_messages = [
        "Hello everyone!",
        "What time is it?",
        "I'm so angry about this!",
        "Just a regular message",
    ]

    print("\n  With all handlers:")
    for msg in test_messages:
        result = chain.handle(msg)
        print(f"    {result}")

    # Remove greeting handler dynamically
    chain.remove_handler(handle_greeting)
    print("\n  After removing greeting handler:")
    result = chain.handle("Hello everyone!")
    print(f"    {result}")

    print("\n" + "=" * 60)
    print("\n📚 WHEN TO USE WHICH:\n")
    print("Classic Chain:")
    print("  ✓ When only ONE handler should process the request")
    print("  ✓ Events, exception handling, request routing")

    print("\nPipeline Chain:")
    print("  ✓ When ALL handlers should process/transform the data")
    print("  ✓ Data processing, middleware, text transformation")

    print("\nDynamic Chain:")
    print("  ✓ When handlers need to change at runtime")
    print("  ✓ Plugin systems, configurable processing")
    print("=" * 60)
