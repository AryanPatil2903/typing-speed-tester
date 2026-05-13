"""
cli/tester.py — Main CLI game loop.
Handles round flow: show sentence → get input with timer → show results.
"""

import time
from core.sentences import get_sentence
from core.scorer import score_summary
from cli.display import (
    print_header, print_sentence, print_result,
    print_final_stats, CYAN, YELLOW, RESET, BOLD, GREEN
)
from cli.stats import SessionStats


def run_cli(difficulty: str = "medium", rounds: int = 3):
    """Main entry point for CLI mode."""
    print_header()
    print(f"  Difficulty : {YELLOW}{BOLD}{difficulty.upper()}{RESET}")
    print(f"  Rounds     : {rounds}")
    print(f"\n{CYAN}Press ENTER when ready to start each round.{RESET}")

    session = SessionStats()

    for round_num in range(1, rounds + 1):
        print(f"\n{CYAN}{BOLD}── Round {round_num} of {rounds} ──{RESET}")
        sentence = get_sentence(difficulty)
        print_sentence(sentence)

        input(f"{CYAN}  Press ENTER to start typing...{RESET}")

        print(f"\n{YELLOW}  Start typing now!{RESET}\n  > ", end="", flush=True)

        start_time = time.time()
        typed = input()
        elapsed = time.time() - start_time

        summary = score_summary(sentence, typed, elapsed)
        session.add_round(summary)

        print_result(summary, round_num)

        if round_num < rounds:
            again = input(f"\n{CYAN}  Continue to next round? (ENTER / q to quit): {RESET}")
            if again.strip().lower() == "q":
                print(f"\n{YELLOW}  Exiting early...{RESET}")
                break

    print_final_stats(session.get_all())