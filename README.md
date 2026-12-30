# PDF Merger

A lightweight Streamlit tool for combining multiple PDF files in the exact order you select.

## Features
- Upload two or more PDFs
- Review filenames and merge order
- Validate unreadable or encrypted inputs
- Download the merged PDF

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
pytest -q
```

## Screenshots
Add genuine screenshots from your running app to `screenshots/`.

## Deployment
A Render Blueprint is included. Deploy only after reviewing the service settings and approving the deployment in your Render account.

## Stack
Python · Streamlit · pypdf · pytest

## License
MIT
