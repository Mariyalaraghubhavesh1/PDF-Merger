from pathlib import Path
import pytest
from pypdf import PdfWriter
from merger import merge_pdfs

def make_pdf(path: Path, pages: int):
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=72, height=72)
    with path.open("wb") as stream:
        writer.write(stream)

def test_merge_counts_pages(tmp_path):
    a, b, out = tmp_path / "a.pdf", tmp_path / "b.pdf", tmp_path / "out.pdf"
    make_pdf(a, 1)
    make_pdf(b, 2)
    assert merge_pdfs([a, b], out) == 3
    assert out.exists()

def test_requires_two_files(tmp_path):
    with pytest.raises(ValueError):
        merge_pdfs([tmp_path / "a.pdf"], tmp_path / "out.pdf")
