# PDF Merger

[![Tests](https://github.com/Mariyalaraghubhavesh1/PDF-Merger/actions/workflows/tests.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/PDF-Merger/actions/workflows/tests.yml) · [Live app](https://pdf-merger-5jfh.onrender.com) · [MIT License](LICENSE)

A lightweight Streamlit tool for combining multiple PDF files in the exact order you select.

## Features
- Upload two or more PDF files
- Review filenames and merge order
- Validate unreadable or encrypted inputs
- Download the merged PDF

## Live demo

**[Open PDF Merger](https://pdf-merger-5jfh.onrender.com)**

The public demo runs on Render's free instance and may take a short time to wake after inactivity. Do not upload confidential documents.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
python -m pytest -q
```

## Screenshots
See [screenshots/README.md](screenshots/README.md) for genuine capture guidance. The screenshot folder is kept separate from generated or sample images.

## Stack
Python · Streamlit · pypdf · pytest

## License
Distributed under the [MIT License](LICENSE).
