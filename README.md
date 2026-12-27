# AuditArmor AI

Privacy-first legal and financial document review concept. This repository describes a local-first architecture; `demo/` contains a browser-only, no-backend prototype.

## Live demo
[![View the GitHub Pages demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-2563eb?style=for-the-badge)](https://tharun6370.github.io/AuditArmor-AI/)

## Demo
- Paste text or upload a TXT / MD / CSV file.
- Run heuristic checks for common contract-review patterns.
- View risk levels, evidence excerpts, review notes and estimated source location.
- Export findings as JSON.
- All demo analysis runs locally in the browser; no API key is needed.

## Run locally
```bash
cd demo
python -m http.server 8000
# open http://localhost:8000
```

## Privacy and limitations
This demo does not upload document text to a server. Findings are illustrative pattern matches, not legal opinions, not a complete compliance assessment, and not proof that a document is safe. Confidence values are heuristic placeholders, not calibrated model probabilities.

## Planned architecture
- Frontend: Streamlit or React
- API: FastAPI
- Local inference: Ollama / vLLM
- Retrieval: Qdrant or Chroma
- Parsing: PyMuPDF, OCR and structured extractors
- Audit trail: document, page, element, finding and source lineage

Keep sensitive legal and financial records local. Never commit API keys, customer documents, or private audit data.
