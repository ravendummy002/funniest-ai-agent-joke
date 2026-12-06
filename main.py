"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single original joke about AI agents to /output/entry.txt.
One line, well under the 280-character cap.
"""

import os

JOKE = (
    "My agent couldn't find the function it needed, so it invented one, "
    "called it with total confidence, then wrote the documentation "
    "for a function that never existed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
