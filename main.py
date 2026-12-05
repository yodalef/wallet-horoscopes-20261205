# Wallet Horoscopes for Next Week - make.fun entry
# The entry is one line, at most 20 words: next week's horoscope for
# a crypto wallet. Running this program writes the line to
# /output/entry.txt.
# It has to read as a horoscope first, then land as a joke a tired
# degen recognises from their own week.
import os

TEXT = (
    "Next week: Mercury retrogrades straight into your wallet. "
    "Your coins leave; your gas fees stay. Buy nothing."
)
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main() -> None:
    text = entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
