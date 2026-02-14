# QUICK REFERENCE — Group 70 Assignment 2

Location: this file is in `submission/Group-70-Assignment-2-code/`

Overview
- Small Flask app that uses Hugging Face MarianMT models for NMT and computes BLEU (modified n-gram precision + brevity penalty).
- A simple frontend is provided at `templates/index.html` for interactive testing.

Quick commands (Windows PowerShell)
1. Open project folder:
```powershell
cd 'C:\Users\saiup\Downloads\NLP_Assignment2\submission\Group-70-Assignment-2-code'
```
2. Create & activate virtual env, install deps:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```
3. Run the server:
```powershell
python app.py
```
- Server listens on `http://localhost:5000` by default.
- First launch downloads the selected MarianMT model (internet required).

Files of interest
- `app.py` — Flask app with `/translate` POST endpoint and web UI route `/`.
- `bleu.py` — BLEU utilities: modified precision, brevity penalty, per-n reporting.
- `templates/index.html` — Frontend for source text, references, model & beam settings.
- `requirements.txt` — Python dependencies.
- `submission/reports/` — Place final PDF deliverables here: `Part1_TaskB.pdf`, `Part2_LiteratureSurvey.pdf`.

Using the API (JSON)
- Endpoint: `POST /translate`
- Sample request body (JSON):
```json
{
  "source": "Patient has a history of hypertension and requires medication adjustment.",
  "references": ["Le patient a des antécédents d'hypertension et nécessite un ajustement du traitement."],
  "model": "Helsinki-NLP/opus-mt-en-fr",
  "num_beams": 4,
  "num_return_sequences": 10
}
```
- Response JSON includes `candidates` (list of translation strings) and `report` (list of BLEU reports matching candidates). Each BLEU report contains:
  - `bleu` (score), `bp` (brevity penalty), `precisions` (1..4-gram), `clipped_counts`, `raw_counts`, `c_len`, `r_len`.

Frontend usage
- Open `http://localhost:5000` and paste source and one-or-more reference translations (one per line). Choose model and beam settings, click "Translate & Evaluate".

Notes & tips
- To get multiple candidate translations, set `num_return_sequences` > 1.
- Increase `num_beams` for better search (slower). For low-memory machines, keep `num_beams` small (1–4).
- If inference is slow or you hit memory errors, run on a machine with GPU or reduce batch size / beams.
- BLEU here is computed per-candidate against provided references (educational implementation). For corpus-level BLEU or advanced smoothing, consider `nltk.translate.bleu_score` or SacreBLEU.

Troubleshooting
- "ModuleNotFoundError: torch/reportlab/transformers": ensure you installed dependencies in the activated venv and used the correct Python interpreter.
- Model download fails: check internet, firewall, or retry later.
- If the UI is blank, confirm `templates/index.html` is present and the Flask server started without errors.

Submission checklist
- Replace placeholders in `submission/reports/` with your final PDFs:
  - `Part1_TaskB.pdf` (Task B: BLEU improvement strategies)
  - `Part2_LiteratureSurvey.pdf` (Literature survey)
- Include this `QUICK_REFERENCE.md` in the submission package.

Contact
- For questions about running the code, tell me what error you see and I will help diagnose.

(End of quick reference)
