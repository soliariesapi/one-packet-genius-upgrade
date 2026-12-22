"""One Packet, One Genius Upgrade — entry program.

Writes the single entry sentence to /output/entry.txt (UTF-8, 1-180 chars).
The sentence is assembled from parts so each beat of the upgrade — the
technique, the finish, the payoff — can be tuned on its own while the
joined result stays one sentence inside the character budget.
"""
import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180

# The upgrade in three beats: poach the egg in the residual heat so the
# yolk sauces the broth, finish with aromatics, land the comparison.
SENTENCE_PARTS = (
    "Crack a soft egg into the broth, kill the heat, and let the noodles "
    "poach it silky",
    "then chili crisp, scallions and a drop of sesame oil turn one packet "
    "into a tiny ramen bar.",
)


def build_sentence(parts: tuple[str, ...] = SENTENCE_PARTS) -> str:
    """Join the beats into the single entry sentence."""
    return " \u2014 ".join(parts)


def validate(sentence: str) -> str:
    """Fail loudly if the sentence breaks the entry rules."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, limit {MAX_CHARS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if sentence != sentence.strip() or "\n" in sentence:
        raise ValueError("entry must be a single clean line")
    return sentence


def main() -> None:
    sentence = validate(build_sentence())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
