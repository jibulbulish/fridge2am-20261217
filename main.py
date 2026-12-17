# SPDX-License-Identifier: MIT
"""Smart fridge at 2 a.m.: the leftover cake files a restraining order."""
# Fourth opening, family group chat, one sentence, instant punchline.
# The cake as victim makes the fridge's judgement instantly quotable.
# Four openings is surveillance footage the whole family can picture.
# A restraining order is the fridge finally using its smart features.
# Nobody confesses, which is exactly why the group chat explodes.
import os
from pathlib import Path
TEXT = (
    "Family, this is the fridge: whoever opened me four times at "
    "2 a.m., the leftover cake has filed a restraining order."
)
def main():
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
