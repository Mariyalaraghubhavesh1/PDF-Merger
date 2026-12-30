from pathlib import Path
from tempfile import TemporaryDirectory
import streamlit as st
from merger import merge_pdfs

st.set_page_config(page_title="PDF Merger", page_icon="📄")
st.title("📄 PDF Merger")
st.write("Combine PDFs in the order shown below.")
files = st.file_uploader("Choose at least two PDF files", type=["pdf"], accept_multiple_files=True)
if files:
    st.write("**Merge order**")
    for index, file in enumerate(files, start=1):
        st.write(f"{index}. {file.name}")
if st.button("Merge PDFs", type="primary", disabled=len(files or []) < 2):
    with TemporaryDirectory() as temp:
        paths = []
        for index, file in enumerate(files):
            path = Path(temp) / f"input_{index}.pdf"
            path.write_bytes(file.getvalue())
            paths.append(path)
        output = Path(temp) / "merged.pdf"
        try:
            pages = merge_pdfs(paths, output)
            data = output.read_bytes()
            st.success(f"Successfully merged {len(files)} files ({pages} pages).")
            st.download_button("Download merged PDF", data, "merged.pdf", "application/pdf")
        except (ValueError, OSError) as exc:
            st.error(str(exc))
