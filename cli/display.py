"""
cli/display.py — Terminal display helpers using ANSI color codes.
No external dependencies — works on any terminal that supports ANSI.
"""

RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"
DIM    = "\033[2m"


def print_header():
    print(f"""
{CYAN}{BOLD}
╔══════════════════════════════════════╗
║      ⌨️   TYPING SPEED TESTER        ║
║   Measure your WPM and Accuracy      ║
╚══════════════════════════════════════╝
{RESET}""")


def print_sentence(sentence: str):
    print(f"\n{YELLOW}{BOLD}Type this sentence:{RESET}")
    print(f"{BOLD}  {sentence}{RESET}\n")


def print_result(summary: dict, round_num: int = None):
    label = f"Round {round_num} Results" if round_num else "Results"
    print(f"\n{CYAN}{BOLD}── {label} ──────────────────────{RESET}")
    print(f"  ⏱  Time       : {summary['time_elapsed']}s")
    print(f"  🚀 WPM        : {GREEN}{BOLD}{summary['wpm']}{RESET}")
    print(f"  🎯 Accuracy   : {_accuracy_color(summary['accuracy'])}{summary['accuracy']}%{RESET}")
    print(f"  ❌ Errors     : {RED}{summary['error_count']}{RESET}")
    print(f"  📝 Chars typed: {summary['chars_typed']} / {summary['chars_expected']} expected")

    if summary['errors']:
        print(f"\n{DIM}  Error details (pos | expected → typed):{RESET}")
        for pos, expected, typed_char in summary['errors'][:10]:
            print(f"{DIM}    [{pos}]  '{expected}'  →  '{typed_char}'{RESET}")


def print_final_stats(all_summaries: list):
    if not all_summaries:
        return

    avg_wpm = round(sum(s["wpm"] for s in all_summaries) / len(all_summaries), 2)
    avg_acc = round(sum(s["accuracy"] for s in all_summaries) / len(all_summaries), 2)
    best_wpm = max(s["wpm"] for s in all_summaries)

    print(f"\n{CYAN}{BOLD}══ Final Session Stats ══════════════════{RESET}")
    print(f"  Rounds played : {len(all_summaries)}")
    print(f"  Avg WPM       : {GREEN}{BOLD}{avg_wpm}{RESET}")
    print(f"  Best WPM      : {GREEN}{BOLD}{best_wpm}{RESET}")
    print(f"  Avg Accuracy  : {_accuracy_color(avg_acc)}{avg_acc}%{RESET}")
    print(f"\n{CYAN}Thanks for practicing! Keep typing! 🚀{RESET}\n")


def _accuracy_color(accuracy: float) -> str:
    if accuracy >= 95:
        return GREEN + BOLD
    elif accuracy >= 80:
        return YELLOW
    else:
        return RED