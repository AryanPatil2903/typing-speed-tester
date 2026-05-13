"""
cli/stats.py — Session stats tracker across multiple rounds.
"""


class SessionStats:
    def __init__(self):
        self.rounds = []

    def add_round(self, summary: dict):
        self.rounds.append(summary)

    def total_rounds(self) -> int:
        return len(self.rounds)

    def average_wpm(self) -> float:
        if not self.rounds:
            return 0.0
        return round(sum(r["wpm"] for r in self.rounds) / len(self.rounds), 2)

    def average_accuracy(self) -> float:
        if not self.rounds:
            return 0.0
        return round(sum(r["accuracy"] for r in self.rounds) / len(self.rounds), 2)

    def best_wpm(self) -> float:
        if not self.rounds:
            return 0.0
        return max(r["wpm"] for r in self.rounds)

    def total_errors(self) -> int:
        return sum(r["error_count"] for r in self.rounds)

    def get_all(self) -> list:
        return self.rounds