from pathlib import Path
from pypdf import PdfReader


def pdf_to_text(path):
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def extract_all(raw_dir="data/raw", out_dir="data/text"):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    for pdf in sorted(Path(raw_dir).glob("*.pdf")):
        text = pdf_to_text(pdf)
        Path(out_dir, pdf.stem + ".txt").write_text(text, encoding="utf-8")
        print(f"{pdf.name}: {len(text)} chars")


if __name__ == "__main__":
    extract_all()