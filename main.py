"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence, in the voice of a smart fridge
posting to the family group chat after the fourth 2 AM door opening,
to /output/entry.txt. The setup names the time and the repeat visit,
the middle gives the incriminating snack in specific detail, and the
final words land the fridge-flavoured punchline.
"""

import os

SENTENCE = (
    "Family update, 2 AM, fourth opening: he's eating shredded cheese "
    "straight from the bag by the handful, so his standards have "
    "officially expired."
)


def validate(sentence: str) -> None:
    """Guard the competition constraints before writing anything."""
    assert 1 <= len(sentence) <= 180, "sentence must be 1-180 characters"
    assert sentence == sentence.strip(), "no leading/trailing whitespace"
    assert sentence.endswith("."), "sentence must end with a period"
    assert sentence.count(".") == 1, "entry must be a single sentence"
    assert not any(mark in sentence for mark in "!?"), "one plain sentence"
    assert "\n" not in sentence, "entry must be a single line"
    # Premise check: time, repeat opening, and group-chat address.
    for cue in ("Family update", "2 AM", "fourth opening"):
        assert cue in sentence, f"missing premise cue: {cue}"


def main() -> None:
    validate(SENTENCE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
