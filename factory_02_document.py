"""
FACTORY METHOD PATTERN - Document Creator Example

This example shows how different document creators (PDF, Word, HTML) use
the Factory Method Pattern to create different types of documents while
sharing common document processing logic.

Real-world scenario: A document processing system that can export to
different formats without knowing the specific format at compile time.
"""

# ============================================================
# PRODUCT INTERFACE
# ============================================================

class Document:
    """Abstract document - defines interface for all documents"""
    def __init__(self):
        self.content = []

    def add_heading(self, text):
        raise NotImplementedError()

    def add_paragraph(self, text):
        raise NotImplementedError()

    def add_image(self, path):
        raise NotImplementedError()

    def save(self, filename):
        raise NotImplementedError()

    def render(self):
        """Show document content"""
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS
# ============================================================

class PDFDocument(Document):
    """PDF document with specific formatting"""
    def add_heading(self, text):
        self.content.append(f"[PDF HEADING: {text.upper()}]")

    def add_paragraph(self, text):
        # PDF wraps text to 60 characters
        wrapped = self._wrap_text(text, 60)
        self.content.append(f"[PDF PARAGRAPH]\n{wrapped}")

    def add_image(self, path):
        self.content.append(f"[PDF IMAGE: {path} - embedded binary]")

    def save(self, filename):
        return f"Saved PDF: {filename}.pdf (size: {len(self.content)} objects)"

    def render(self):
        output = [
            "=" * 70,
            "PDF DOCUMENT PREVIEW",
            "=" * 70,
        ]
        output.extend(self.content)
        output.append("=" * 70)
        return "\n".join(output)

    def _wrap_text(self, text, width):
        words = text.split()
        lines = []
        current_line = []
        current_length = 0

        for word in words:
            if current_length + len(word) + len(current_line) <= width:
                current_line.append(word)
                current_length += len(word)
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)

        if current_line:
            lines.append(" ".join(current_line))

        return "\n".join(lines)


class WordDocument(Document):
    """Microsoft Word document with .docx formatting"""
    def add_heading(self, text):
        self.content.append(f"<h1>{text}</h1>")

    def add_paragraph(self, text):
        self.content.append(f"<p>{text}</p>")

    def add_image(self, path):
        self.content.append(f"<img src='{path}' alt='document image'/>")

    def save(self, filename):
        return f"Saved Word: {filename}.docx (Office OpenXML format)"

    def render(self):
        output = [
            "=" * 70,
            "WORD DOCUMENT PREVIEW",
            "=" * 70,
            "[Document.xml]"
        ]
        output.extend(self.content)
        output.append("=" * 70)
        return "\n".join(output)


class HTMLDocument(Document):
    """HTML document for web"""
    def add_heading(self, text):
        self.content.append(f"<h1>{text}</h1>")

    def add_paragraph(self, text):
        self.content.append(f"<p>{text}</p>")

    def add_image(self, path):
        self.content.append(f"<img src='{path}' alt='image' />")

    def save(self, filename):
        return f"Saved HTML: {filename}.html"

    def render(self):
        output = [
            "=" * 70,
            "HTML DOCUMENT PREVIEW",
            "=" * 70,
            "<!DOCTYPE html>",
            "<html>",
            "<body>"
        ]
        output.extend(self.content)
        output.extend(["</body>", "</html>"])
        output.append("=" * 70)
        return "\n".join(output)


class MarkdownDocument(Document):
    """Markdown document for GitHub/docs"""
    def add_heading(self, text):
        self.content.append(f"# {text}\n")

    def add_paragraph(self, text):
        self.content.append(f"{text}\n")

    def add_image(self, path):
        self.content.append(f"![image]({path})\n")

    def save(self, filename):
        return f"Saved Markdown: {filename}.md"

    def render(self):
        output = [
            "=" * 70,
            "MARKDOWN DOCUMENT PREVIEW",
            "=" * 70,
        ]
        output.extend(self.content)
        output.append("=" * 70)
        return "\n".join(output)


# ============================================================
# CREATOR (Factory)
# ============================================================

class DocumentCreator:
    """Abstract creator - defines factory method and template method"""

    def create_document(self):
        """Factory method - subclasses override this"""
        raise NotImplementedError()

    def create_report(self, title, sections):
        """Template method - uses factory method to create document"""
        print(f"\nCreating {self.__class__.__name__} report...")
        print("-" * 70)

        # Create document using factory method
        doc = self.create_document()

        # Build document structure
        doc.add_heading(title)

        for section_title, section_content in sections.items():
            doc.add_heading(f"Section: {section_title}")
            doc.add_paragraph(section_content)

        return doc

    def create_tutorial(self, title, steps):
        """Template method for tutorials with images"""
        print(f"\nCreating {self.__class__.__name__} tutorial...")
        print("-" * 70)

        doc = self.create_document()
        doc.add_heading(title)
        doc.add_paragraph("Follow these steps to complete the tutorial:")

        for i, (step_title, step_content, image_path) in enumerate(steps, 1):
            doc.add_heading(f"Step {i}: {step_title}")
            doc.add_paragraph(step_content)
            if image_path:
                doc.add_image(image_path)

        return doc


# ============================================================
# CONCRETE CREATORS
# ============================================================

class PDFCreator(DocumentCreator):
    """Creates PDF documents"""
    def create_document(self):
        return PDFDocument()


class WordCreator(DocumentCreator):
    """Creates Word documents"""
    def create_document(self):
        return WordDocument()


class HTMLCreator(DocumentCreator):
    """Creates HTML documents"""
    def create_document(self):
        return HTMLDocument()


class MarkdownCreator(DocumentCreator):
    """Creates Markdown documents"""
    def create_document(self):
        return MarkdownDocument()


# ============================================================
# WITHOUT FACTORY PATTERN (for comparison)
# ============================================================

def create_document_without_factory(doc_type, title, sections):
    """Without factory - uses if/elif logic"""
    print(f"\nCreating {doc_type} report (without factory)...")
    print("-" * 70)

    content = []

    if doc_type == "pdf":
        content.append(f"[PDF HEADING: {title.upper()}]")
        for section_title, section_content in sections.items():
            content.append(f"[PDF HEADING: SECTION: {section_title.upper()}]")
            content.append(f"[PDF PARAGRAPH]\n{section_content}")
        return "\n".join(content)

    elif doc_type == "word":
        content.append(f"<h1>{title}</h1>")
        for section_title, section_content in sections.items():
            content.append(f"<h1>Section: {section_title}</h1>")
            content.append(f"<p>{section_content}</p>")
        return "\n".join(content)

    elif doc_type == "html":
        content.append(f"<h1>{title}</h1>")
        for section_title, section_content in sections.items():
            content.append(f"<h1>Section: {section_title}</h1>")
            content.append(f"<p>{section_content}</p>")
        return "\n".join(content)

    else:
        return "Unknown document type!"


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("      Factory Method Pattern - Document Creator Example")
    print("=" * 70)

    # Sample content
    report_sections = {
        "Introduction": "This report covers the quarterly sales analysis for Q4 2024. Our team has analyzed market trends, customer feedback, and revenue growth patterns.",
        "Findings": "Sales increased by 25% compared to Q3. The main drivers were product innovation and expanded market reach in Asia-Pacific regions.",
        "Recommendations": "Continue investment in R&D and explore partnerships with distributors in emerging markets to sustain growth momentum."
    }

    tutorial_steps = [
        ("Setup Environment", "Install Python 3.9 or later from python.org. Verify installation by running 'python --version' in terminal.", "setup.png"),
        ("Create Project", "Create a new directory for your project and navigate into it using the command line interface.", "project.png"),
        ("Install Dependencies", "Run 'pip install -r requirements.txt' to install all necessary packages for the project.", None)
    ]

    # Example 1: Creating reports in different formats
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Creating Reports in Different Formats")
    print("=" * 70)

    creators = [
        PDFCreator(),
        WordCreator(),
        HTMLCreator(),
        MarkdownCreator()
    ]

    for creator in creators:
        doc = creator.create_report("Q4 2024 Sales Report", report_sections)
        print(doc.render())
        print(doc.save("sales_report_q4"))
        print()

    # Example 2: Creating tutorials
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Creating Tutorials with Images")
    print("=" * 70)

    pdf_creator = PDFCreator()
    pdf_tutorial = pdf_creator.create_tutorial("Python Setup Guide", tutorial_steps)
    print(pdf_tutorial.render())
    print(pdf_tutorial.save("python_tutorial"))

    html_creator = HTMLCreator()
    html_tutorial = html_creator.create_tutorial("Python Setup Guide", tutorial_steps)
    print("\n" + html_tutorial.render())
    print(html_tutorial.save("python_tutorial"))

    # Example 3: Polymorphism - client doesn't know specific type
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Polymorphism - Dynamic Format Selection")
    print("=" * 70)

    def export_report(creator, title, data, filename):
        """Client code doesn't know specific document type"""
        doc = creator.create_report(title, data)
        result = doc.save(filename)
        print(f"Exported: {result}")

    # User preference determines format
    user_preference = "pdf"  # Could come from config/user settings

    format_map = {
        "pdf": PDFCreator(),
        "word": WordCreator(),
        "html": HTMLCreator(),
        "markdown": MarkdownCreator()
    }

    selected_creator = format_map.get(user_preference, PDFCreator())
    export_report(selected_creator, "User Report", {"Summary": "Data analysis complete."}, "user_report")

    # Example 4: Comparison with non-factory approach
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Factory vs Non-Factory Approach")
    print("=" * 70)

    print("\nWith Factory Pattern:")
    print("-" * 70)
    creator = PDFCreator()
    doc = creator.create_report("Comparison Test", {"Data": "Sample content for comparison."})
    print("✓ Extensible - easy to add new formats")
    print("✓ Polymorphic - client doesn't know concrete type")
    print("✓ Follows Open/Closed Principle")

    print("\n\nWithout Factory Pattern:")
    print("-" * 70)
    result = create_document_without_factory("pdf", "Comparison Test", {"Data": "Sample content for comparison."})
    print("✗ Hard to extend - must modify if/elif")
    print("✗ No polymorphism - client uses strings")
    print("✗ Violates Open/Closed Principle")

    print("\n\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. FACTORY METHOD IN ACTION:
   ✓ DocumentCreator defines create_document() factory method
   ✓ PDFCreator, WordCreator, etc. override it
   ✓ Template methods (create_report, create_tutorial) use factory method
   ✓ Client works with abstract DocumentCreator

2. TEMPLATE METHOD PATTERN (Bonus):
   ✓ create_report() and create_tutorial() are template methods
   ✓ They define the skeleton of document creation
   ✓ Specific format is determined by factory method
   ✓ Same process creates different document types

3. BENEFITS DEMONSTRATED:
   ✓ Single Responsibility: Each creator makes one type
   ✓ Open/Closed: Add new formats without changing existing code
   ✓ Polymorphism: Client uses DocumentCreator interface
   ✓ Flexibility: Easy to switch formats at runtime

4. REAL-WORLD APPLICATIONS:
   ✓ Export features (PDF, Excel, CSV)
   ✓ Report generators
   ✓ Document converters
   ✓ Multi-format API responses (JSON, XML, YAML)
   ✓ Template engines

5. PATTERN STRUCTURE:
   DocumentCreator (abstract)
      ├── create_document() → factory method
      └── create_report() → uses factory method

   PDFCreator (concrete)
      └── create_document() → returns PDFDocument

   WordCreator (concrete)
      └── create_document() → returns WordDocument

6. WHY NOT JUST if/elif?
   ❌ if/elif: Violates Open/Closed, hard to test each format
   ✅ Factory: Each format is isolated, easy to test and extend

7. ADDING NEW FORMAT:
   Just create new classes:
   - class LaTeXDocument(Document): ...
   - class LaTeXCreator(DocumentCreator): ...
   No changes to existing code!
""")

    print("\n" + "=" * 70)
    print("PRACTICAL USAGE SCENARIOS:")
    print("=" * 70)
    print("""
1. BUSINESS REPORTS:
   - Export to PDF for archival
   - Export to Word for editing
   - Export to HTML for web viewing

2. API RESPONSES:
   - JSON for REST APIs
   - XML for SOAP services
   - YAML for configurations

3. DATA EXPORT:
   - CSV for spreadsheets
   - Excel for business users
   - SQL for databases

4. DOCUMENTATION:
   - Markdown for GitHub
   - HTML for websites
   - PDF for distribution

5. CONTENT MANAGEMENT:
   - Create pages in different formats
   - Version control documents
   - Multi-channel publishing
""")
