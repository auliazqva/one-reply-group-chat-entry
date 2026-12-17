"""Write the one-reply group-chat entry to OUTPUT_PATH.

Bounty: "The One Reply That Ends Any Group-Chat Argument"
Slug: u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26

Gate: output/entry.txt must contain one message of 1-280 characters
and at most 25 words. OUTPUT_PATH (default /output/entry.txt) is taken
from the environment, so the script produces the same artifact from
any working directory.

Workshop note: the joke works because it raises the social cost of
replying — nobody wants to perform the whole thread, voices included,
for a stranger — so the argument starves instead of escalating.
"""

import os
from pathlib import Path

ENTRY = (
    "New rule: whoever types next has to explain this whole argument "
    "out loud to a stranger tomorrow, doing all the voices."
)

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    assert OUTPUT_PATH.name == "entry.txt", f"OUTPUT_PATH must end in entry.txt: {OUTPUT_PATH}"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars; gate allows 1-280"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words; gate allows at most 25"
    assert "\n" not in ENTRY, "entry must be a single message on one line"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8").strip()
    assert written == ENTRY, "written output does not match ENTRY"
    print(f"Wrote {len(ENTRY)} chars / {len(ENTRY.split())} words to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
