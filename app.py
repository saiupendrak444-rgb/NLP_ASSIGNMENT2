from flask import Flask, render_template, request, jsonify
from transformers import MarianMTModel, MarianTokenizer
import torch
from bleu import compute_bleu_report

app = Flask(__name__)

DEFAULT_MODEL = "Helsinki-NLP/opus-mt-en-fr"
CURRENT_MODEL_NAME = DEFAULT_MODEL

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_model(model_name):
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    model.to(DEVICE)
    model.eval()
    return model, tokenizer

MODEL, TOKENIZER = load_model(DEFAULT_MODEL)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json or {}

    src_text = data.get('source', '')
    references = data.get('references', [])
    model_name = data.get('model', DEFAULT_MODEL)
    num_beams = int(data.get('num_beams', 4))
    num_return_sequences = int(data.get('num_return_sequences', 1))

    global MODEL, TOKENIZER, CURRENT_MODEL_NAME

    # Reload model if changed
    if model_name != CURRENT_MODEL_NAME:
        MODEL, TOKENIZER = load_model(model_name)
        CURRENT_MODEL_NAME = model_name

    # Split input into lines (multi-line safe)
    sentences = [s.strip() for s in src_text.split('\n') if s.strip()]

    all_candidates_per_sentence = []

    for sentence in sentences:
        tokenized = TOKENIZER(
            [sentence],
            return_tensors='pt',
            padding=True,
            truncation=True
        ).to(DEVICE)

        with torch.no_grad():
            generated = MODEL.generate(
                **tokenized,
                num_beams=num_beams,
                num_return_sequences=num_return_sequences,
                max_length=256
            )

        decoded = TOKENIZER.batch_decode(
            generated,
            skip_special_tokens=True
        )

        all_candidates_per_sentence.append(decoded)

    # Merge translations line-by-line
    candidates = []
    for i in range(num_return_sequences):
        merged_translation = "\n".join(
            [all_candidates_per_sentence[j][i]
             for j in range(len(all_candidates_per_sentence))]
        )
        candidates.append(merged_translation)

    # Compute BLEU
    report = compute_bleu_report(candidates, references)

    return jsonify({
        'candidates': candidates,
        'report': report
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)