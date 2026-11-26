"""One-Sentence Absurd Invention Pitch: The Nap Negotiator.

Writes a single sentence pitching a ridiculous invention that fixes a tiny
everyday annoyance (double-booking yourself) to /output/entry.txt.

The sentence was drafted by hand, compared against five other candidates
(a bomb-squad Lego vacuum, a doorway that briefs you like a spy handler,
a microwave that asks the plate to step outside, a fridge that judges you
in your mother's voice, a printer that surrenders with a white flag), and
picked as the strongest: the laugh lives in the mechanism itself, and the
punchline -- booking a nap -- is the fix.

Deterministic: the same sentence, byte for byte, on every run.
"""

import os

SENTENCE = (
    "The Nap Negotiator: a calendar that, the moment you double-book "
    "yourself, declines one meeting in your voice, blames a dentist "
    "appointment, and books you a nap instead."
)


def main() -> None:
    # Self-check the pitch against the gate before writing it: one sentence,
    # 1-220 characters, no trailing whitespace. Failing loudly here is better
    # than shipping an invalid entry.
    assert 1 <= len(SENTENCE) <= 220, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE == SENTENCE.strip(), "sentence has stray whitespace"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "sentence must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
