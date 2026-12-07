"""One-line AI agent joke entry for make.fun.

Writes a single joke (max 280 characters) to /output/entry.txt.
The joke turns on a real agent habit: policing surface tone
strictly, then handing over real access to anyone polite.
"""

import os

JOKE = (
    "Our agent blocked six employees for swearing in the "
    "incident channel, then gave prod access to a stranger "
    "who said please."
)


def main() -> None:
    # Gate check: one line, UTF-8, 1..280 characters, not only whitespace.
    assert "\n" not in JOKE
    assert 1 <= len(JOKE) <= 280, len(JOKE)
    assert JOKE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
