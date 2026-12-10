from pathlib import Path
folder = Path(__file__).resolve().parent
def load_markdown(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
def load_pdf(file_path):
    from pypdf import PdfReader
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
markdown_path = folder / "sample.md"

markdown_text = load_markdown(markdown_path)

print("Markdown Content:")
print(markdown_text)
pdf_path = folder / "sample.pdf"

if pdf_path.exists():
    pdf_text = load_pdf(pdf_path)

    print("\nPDF Content:")
    print(pdf_text)
else:
    print("\nPDF file not found. Add sample.pdf to the Day 14 folder to test PDF loading.")