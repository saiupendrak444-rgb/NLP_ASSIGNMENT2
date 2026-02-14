# NMT with BLEU Evaluation (Assignment 2)

This small project provides a Flask web app that uses Hugging Face MarianMT models for neural machine translation and computes BLEU scores (with brevity penalty and modified n-gram precision).

Files added:

- `app.py`: Flask application and `/translate` endpoint.
- `bleu.py`: BLEU computation utilities (modified precision, brevity penalty, per-n reports).
- `templates/index.html`: Simple frontend to enter source text, references, choose model and beam settings.
- `requirements.txt`: Python dependencies.

Quick run (create a venv first):

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5000` in your browser.

Notes:
- Models will be downloaded from Hugging Face on first use; ensure internet access.
- The BLEU implementation is a small educational utility (not corpus-level smoothing).

