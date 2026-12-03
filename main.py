"""One-Star Earth: An Alien's Verdict -- make.fun entry writer.

Writes the competition entry (an alien's one-star review of Earth) to
/output/entry.txt as plain UTF-8 bytes with no trailing newline, after
checking it against the entry gate: non-empty, no surrounding
whitespace, no newlines, at most 250 characters, exactly two
sentence-ending periods, and 121 bytes when UTF-8 encoded.
"""

import os
import stat

ENTRY = "Arrived for the beaches, stayed in a queue. One star: the locals charge rent for the view and call the traffic 'culture'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Entry gate checks.
    assert ENTRY, "entry must not be empty"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.strip() == ENTRY, "entry must have no leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must contain no newline"
    assert len(ENTRY) <= 250, "entry must be at most 250 characters"
    assert ENTRY.count(".") == 2, "entry must contain exactly two sentence-ending periods"

    data = ENTRY.encode("utf-8")
    assert len(data) == 121, "entry must be 121 bytes when UTF-8 encoded"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte identical, with mode 0644.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "written file differs from entry text"
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
