import os


ENTRY = "because the whole login flow depends on a USB stick in my drawer labelled DO NOT REMOVE, which my daughter took to school."

MAX_CHARS = 200


def validate(entry):
    if not entry.strip():
        raise ValueError("entry must not be blank or whitespace only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without newlines")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(entry), MAX_CHARS)
        )


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
