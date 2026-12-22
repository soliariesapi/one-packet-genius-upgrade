"""
One Packet, One Genius Upgrade — entry program.

Writes the single entry sentence to /output/entry.txt (UTF-8, 1-180 chars).
"""
import os

SENTENCE = (
    "Crack a soft egg into the broth, kill the heat, and let the noodles "
    "poach it silky \u2014 then chili crisp and scallions make it taste "
    "like a tiny ramen bar."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
