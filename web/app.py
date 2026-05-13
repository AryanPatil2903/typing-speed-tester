"""
web/app.py — Flask web server for the typing speed tester.
Endpoints:
  GET  /          → serves index.html
  GET  /sentence  → returns a random sentence as JSON
  POST /score     → accepts typed text + time, returns score JSON
"""

from flask import Flask, render_template, request, jsonify
from core.sentences import get_sentence
from core.scorer import score_summary

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sentence")
def sentence():
    """Return a random sentence for the given difficulty."""
    difficulty = request.args.get("difficulty", "medium")
    text = get_sentence(difficulty)
    return jsonify({"sentence": text, "difficulty": difficulty})


@app.route("/score", methods=["POST"])
def score():
    """
    Expects JSON body:
    {
        "original": "The quick brown fox...",
        "typed": "The quick brown fox...",
        "elapsed": 12.5,
        "manual_errors": 2
    }
    Returns full score summary as JSON.
    """
    data = request.get_json()

    original = data.get("original", "")
    typed = data.get("typed", "")
    elapsed = float(data.get("elapsed", 1))

    if not original or not typed:
        return jsonify({"error": "Missing original or typed text"}), 400

    summary = score_summary(original, typed, elapsed)

    # Convert error tuples to dicts for JSON serialization
    summary["errors"] = [
        {"pos": e[0], "expected": e[1], "typed": e[2]}
        for e in summary["errors"]
    ]
    return jsonify(summary)


def run_web(host: str = "127.0.0.1", port: int = 5000, debug: bool = True):
    print(f"\n  Web UI running at http://{host}:{port}\n")
    app.run(host=host, port=port, debug=debug)