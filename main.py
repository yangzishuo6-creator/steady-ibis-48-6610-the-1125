# The contest limit applies to the UTF-8 file, including the trailing newline.
import os
from pathlib import Path

TEXT = "May I buy you a drink? My logs suggest you respond well to liquids."


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8", newline="\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
