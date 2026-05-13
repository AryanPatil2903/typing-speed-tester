"""
core/scorer.py — Core logic for calculating WPM, accuracy, and errors.
All scoring functions are pure (no side effects) for easy testing.
"""

from difflib import SequenceMatcher


def calculate_wpm(text: str, elapsed_seconds: float) -> float:
    """
    Standard WPM = (characters typed / 5) / minutes elapsed.
    Dividing by 5 is the industry standard for average word length.
    """
    if elapsed_seconds <= 0:
        return 0.0
    minutes = elapsed_seconds / 60
    word_count = len(text) / 5
    return round(word_count / minutes, 2)


def calculate_accuracy(original: str, typed: str) -> float:
    """
    Use SequenceMatcher to find character-level similarity ratio.
    Returns a percentage between 0.0 and 100.0.
    """
    if not original:
        return 0.0
    matcher = SequenceMatcher(None, original, typed)
    ratio = matcher.ratio()
    return round(ratio * 100, 2)


def get_errors(original: str, typed: str) -> list:
    """
    Returns a list of (index, expected_char, typed_char) for every mismatch.
    Handles cases where typed string is shorter or longer than original.
    """
    errors = []
    max_len = max(len(original), len(typed))

    for i in range(max_len):
        orig_char = original[i] if i < len(original) else "<missing>"
        type_char = typed[i] if i < len(typed) else "<extra>"
        if orig_char != type_char:
            errors.append((i, orig_char, type_char))

    return errors


def score_summary(original: str, typed: str, elapsed: float) -> dict:
    """
    Returns a full summary dict with all metrics.
    Used by both CLI display and web API response.
    """
    wpm = calculate_wpm(typed, elapsed)
    accuracy = calculate_accuracy(original, typed)
    errors = get_errors(original, typed)

    return {
        "wpm": wpm,
        "accuracy": accuracy,
        "error_count": len(errors),
        "errors": errors,
        "time_elapsed": round(elapsed, 2),
        "original": original,
        "typed": typed,
        "chars_typed": len(typed),
        "chars_expected": len(original),
    }