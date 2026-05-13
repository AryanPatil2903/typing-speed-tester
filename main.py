"""
main.py — Entry point for Typing Speed Tester
Run CLI with: python main.py
Run Web UI with: python main.py --web
"""

import argparse
from cli.tester import run_cli
from web.app import run_web


def main():
    parser = argparse.ArgumentParser(
        description="Typing Speed Tester — Measure your WPM & accuracy"
    )
    parser.add_argument(
        "--web", action="store_true",
        help="Launch the Flask web interface instead of CLI"
    )
    parser.add_argument(
        "--difficulty", choices=["easy", "medium", "hard"],
        default="medium", help="Sentence difficulty level (CLI only)"
    )
    parser.add_argument(
        "--rounds", type=int, default=3,
        help="Number of rounds (CLI only)"
    )
    args = parser.parse_args()

    if args.web:
        run_web()
    else:
        run_cli(difficulty=args.difficulty, rounds=args.rounds)


if __name__ == "__main__":
    main()