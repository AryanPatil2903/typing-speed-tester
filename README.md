# ⌨️ Typing Speed Tester

A Python project to measure your typing speed (WPM) and accuracy.
Supports both a rich CLI mode and a Flask web UI mode.

## Features
- WPM calculation using the standard 5-char word unit
- Character-level accuracy using SequenceMatcher
- Detailed error breakdown showing position, expected, and typed chars
- 3 difficulty levels: easy, medium, hard
- Multi-round CLI sessions with session stats
- Flask web UI with live scoring via REST API

## Project Structure
typing-speed-tester/
├── main.py              # Entry point
├── core/
│   ├── sentences.py     # Sentence bank by difficulty
│   └── scorer.py        # WPM, accuracy, error logic
├── cli/
│   ├── tester.py        # CLI game loop
│   ├── display.py       # ANSI color output
│   └── stats.py         # Session stats tracker
├── web/
│   ├── app.py           # Flask routes
│   ├── templates/       # index.html
│   └── static/          # CSS + JS
├── requirements.txt
└── .gitignore

## Setup
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux
pip install -r requirements.txt

## How to Run

### CLI mode
python main.py
python main.py --difficulty hard --rounds 5

### Web UI mode
python main.py --web
# Open http://127.0.0.1:5000