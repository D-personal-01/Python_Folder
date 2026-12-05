from pypdf import PdfReader, PdfWriter
from pathlib import Path

folder = Path(r"D:\Lenovo\D\Python\Misc")
writer = PdfWriter()

pdf_files = [
    folder / "a.pdf",
    folder / "b.pdf",s
]

for pdf in pdf_files:
    reader = PdfReader(pdf)
    for page in reader.pages:
        writer.add_page(page)

with open(folder / "doc.pdf", "wb") as f:
    writer.write(f)
