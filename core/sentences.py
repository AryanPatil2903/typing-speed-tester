"""
core/sentences.py — Sentence bank organized by difficulty.
Add more sentences to any list to expand the pool.
"""

import random

SENTENCES = {
    "easy": [
        "The cat sat on the mat.",
        "I like to eat apples and oranges.",
        "The sun is bright today.",
        "She has a red bag.",
        "He runs very fast.",
        "The dog barked at the door.",
        "We went to the park today.",
        "It is a nice day outside.",
        "My name is easy to spell.",
        "Birds fly high in the sky.",
    ],
    "medium": [
        "The quick brown fox jumps over the lazy dog.",
        "Programming is the art of telling a computer what to do.",
        "Practice makes perfect when it comes to typing speed.",
        "The weather today is quite unpredictable and stormy.",
        "She carefully placed the fragile items in the box.",
        "Learning to type faster takes consistent daily practice.",
        "The library was full of books on every subject imaginable.",
        "He decided to take a different route home from work.",
        "Technology has changed the way we communicate with others.",
        "Reading books regularly improves your vocabulary and focus.",
    ],
    "hard": [
        "Exquisite craftsmanship requires unwavering dedication and meticulous attention to detail.",
        "The Byzantine Empire's administrative complexity baffled contemporary historians.",
        "Quantum entanglement challenges our fundamental understanding of locality and causality.",
        "Cryptographic algorithms underpin the security infrastructure of modern digital communications.",
        "Photosynthesis converts electromagnetic radiation into biochemical energy through complex enzymatic reactions.",
        "The juxtaposition of minimalism and maximalism defines postmodern architectural philosophy.",
        "Socioeconomic disparities perpetuate systemic inequalities across generations in urban environments.",
        "Ephemeral phenomena like bioluminescence captivate scientists and philosophers alike.",
        "The concatenation of asynchronous callbacks produces convoluted spaghetti code in JavaScript.",
        "Mitochondrial DNA analysis revolutionized anthropological research into prehistoric human migration.",
    ],
}


def get_sentence(difficulty: str = "medium") -> str:
    """Return a random sentence from the given difficulty pool."""
    pool = SENTENCES.get(difficulty, SENTENCES["medium"])
    return random.choice(pool)


def get_all_difficulties() -> list:
    return list(SENTENCES.keys())