"""One reusable image prompt plus its forced detail (revised). Finisher pass: output verified deterministic.

Two lines, kept short enough that the pair also fits a 140-character
whole-file cap: a slot for any subject, then the concrete flaw.
"""
import os
from pathlib import Path

PROMPT = "Photo of [subject] where it really lives, one honest flaw, window light, unstaged."
DETAIL = "Flaw: one chipped blue enamel mug, tea ring inside."


def main():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(PROMPT + "\n" + DETAIL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()  # deterministic entrypoint
