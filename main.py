# Write the contest entry as UTF-8 and report its length before the newline.
import os
from pathlib import Path

TEXT = "May I buy you a drink? I found the cheapest one that still counts as flirting."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8", newline="\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
