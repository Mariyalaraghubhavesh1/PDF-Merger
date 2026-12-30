from pathlib import Path
from pypdf import PdfReader, PdfWriter

def merge_pdfs(inputs: list[str | Path], output: str | Path) -> int:
    if len(inputs) < 2:
        raise ValueError("Select at least two PDF files.")
    writer = PdfWriter()
    total_pages = 0
    for item in inputs:
        try:
            reader = PdfReader(str(item), strict=False)
            if reader.is_encrypted:
                raise ValueError(f"Encrypted PDF is not supported: {Path(item).name}")
            if not reader.pages:
                raise ValueError(f"PDF contains no pages: {Path(item).name}")
            for page in reader.pages:
                writer.add_page(page)
                total_pages += 1
        except ValueError:
            raise
        except Exception as exc:
            raise ValueError(f"Could not read {Path(item).name}: {exc}") from exc
    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("wb") as stream:
        writer.write(stream)
    return total_pages
