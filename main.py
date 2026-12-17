#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun one-liner entry.

Writes the cat's out-of-office auto-reply to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
import tempfile

ENTRY = (
    "I'm Biscuit, acting manager while Dave's on vacation: I've approved "
    "my raise (second breakfast), cancelled Mondays, and your email is "
    "queued behind a moth."
)


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must be a single line with no control characters")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # Atomic write via a temp file in the same directory, then rename.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    os.chmod(target, 0o644)

    # Read back and verify content and permissions before exiting.
    with open(target, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise RuntimeError("read-back mismatch")
    validate(written.rstrip("\n"))
    mode = os.stat(target).st_mode & 0o777
    if mode != 0o644:
        raise RuntimeError(f"unexpected output mode {oct(mode)}")

    print(f"wrote {target}: {len(ENTRY)} chars, mode {oct(mode)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
