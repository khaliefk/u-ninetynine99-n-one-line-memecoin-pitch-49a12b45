#!/usr/bin/env python3
"""DraftCoin — one-line memecoin pitch entry for make.fun.

Writes the entry text to /output/entry.txt, falling back to ./entry.txt
when /output is not writable. Deterministic, standard library only.
"""

ENTRY = (
    "DraftCoin pays interest on every 2am text you typed but never sent, "
    "the first asset that grows by not ruining your life."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # One sentence: exactly one sentence-ending period, at the end.
    assert ENTRY.endswith("."), "entry must end with a period"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    data = ENTRY.encode("utf-8")
    try:
        with open("/output/entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        with open("./entry.txt", "wb") as f:
            f.write(data)


if __name__ == "__main__":
    main()
