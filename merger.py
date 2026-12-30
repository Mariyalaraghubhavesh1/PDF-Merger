from pathlib import Path
from pypdf import PdfReader,PdfWriter
def merge(paths,out):
 if len(paths)<2: raise ValueError("Select at least two PDFs")
 w=PdfWriter(); n=0
 for p in paths:
  p=Path(p)
  if p.suffix.lower()!=".pdf": raise ValueError("PDF files only")
  r=PdfReader(str(p))
  if r.is_encrypted: raise ValueError("Encrypted PDF unsupported")
  for page in r.pages: w.add_page(page); n+=1
 with open(out,"wb") as f: w.write(f)
 return n
