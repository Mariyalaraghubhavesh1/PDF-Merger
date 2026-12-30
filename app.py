import streamlit as st
from pathlib import Path
from tempfile import TemporaryDirectory
from merger import merge
st.title("📄 PDF Merger"); fs=st.file_uploader("PDFs in merge order",type="pdf",accept_multiple_files=True)
if st.button("Merge",disabled=len(fs or [])<2):
 with TemporaryDirectory() as t:
  ps=[]
  for i,f in enumerate(fs):
   p=Path(t)/f"{i}.pdf"; p.write_bytes(f.getvalue()); ps.append(p)
  out=Path(t)/"merged.pdf"
  try: st.success(f"Merged {merge(ps,out)} pages"); st.download_button("Download",out.read_bytes(),"merged.pdf")
  except Exception as e: st.error(str(e))