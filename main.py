import os

ENTRY = (
    "Our codebase is a shared house where utils_final2.py is the master key, "
    "the fuse box is labelled in pencil, and one switch marked 'porch' "
    "also turns off billing."
)


class GateError(RuntimeError):
    pass


def check_gate(text):
    if not text.strip():
        raise GateError("gate_empty: entry text is blank")
    if not 1 <= len(text) <= 199:
        raise GateError(f"gate_length: {len(text)} chars, need 1..199")
    if "\n" in text or "\r" in text:
        raise GateError("gate_single_line: entry text spans lines")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise GateError("gate_utf8: entry text is not valid UTF-8") from exc


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
