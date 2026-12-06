"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original joke about AI agents to entry.txt inside the
output directory (MAKEFUN_OUTPUT_DIR, falling back to /output).
One line, well under the 280-character cap.
"""

import os

JOKE = (
    "My agent couldn't find the function it needed, so it invented one, "
    "called it with total confidence, then wrote the documentation "
    "for a function that never existed."
)


def main() -> None:
    # Self-validate the entry line against the competition gate before
    # writing anything: it must be a non-empty single line of 1-280 chars.
    # A blank or over-long line fails loudly instead of shipping broken.
    line = JOKE.strip()
    assert line, "entry line must not be blank"
    assert 1 <= len(line) <= 280, f"entry line is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
