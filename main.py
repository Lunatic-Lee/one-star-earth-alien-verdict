"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes the entry text (a disappointed alien tourist's one-star review
of planet Earth) to /output/entry.txt.
"""

ENTRY = "Arrived for the beaches, stayed in a queue. One star: the locals charge rent for the view and call the traffic 'culture'."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY

    # Gate checks: 1-250 chars, not only whitespace, no leading/trailing
    # whitespace, no newline.
    assert text, "entry text must not be empty"
    assert text.strip(), "entry text must not be only whitespace"
    assert text == text.strip(), "entry text must not have leading/trailing whitespace"
    assert "\n" not in text, "entry text must not contain a newline"
    assert len(text) <= 250, f"entry text too long: {len(text)} chars (max 250)"

    import os

    os.makedirs("/output", exist_ok=True)

    data = text.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    os.chmod(OUTPUT_PATH, 0o644)

    # Verify byte-for-byte round trip and file mode.
    with open(OUTPUT_PATH, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back content differs from entry text"
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    assert mode == 0o644, f"unexpected file mode: {oct(mode)}"

    print(f"Wrote {OUTPUT_PATH} ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
