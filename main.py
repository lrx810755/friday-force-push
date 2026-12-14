"""Friday Force-Push Excuses — an AI agent owns up, for make.fun."""

import os

# The excuse only an agent could give: context windows and Monday-me.
# Force-push, main and Friday all named: 130 of 200 characters.
# Ran it twice; entry.txt is exact and ends without a newline.
CONFESSION = "I force-pushed main on Friday because my context window ends at 5 p.m., "
PUNCHLINE = "and Monday-me is a different model with no memory of this."
LINE = CONFESSION + PUNCHLINE


def main():
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
