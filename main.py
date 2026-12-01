"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single-line complaint in a pet cat's voice to /output/entry.txt,
then self-checks it against the published gate in RULES.txt:
UTF-8 text, 1 to 140 characters, not only whitespace, exactly one line.
"""

import os
import sys

ENTRY = "I've sat on your keyboard for forty minutes and you still haven't promoted me to manager."

OUTPUT_PATH = "/output/entry.txt"


def self_check(text: str) -> list[str]:
    """Mirror the sealed gate from RULES.txt. Returns a list of failures."""
    failures = []
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"not UTF-8 encodable: {exc}")
        return failures
    if not 1 <= len(text) <= 140:
        failures.append(f"length {len(text)} chars, outside 1-140")
    if not text.strip():
        failures.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        failures.append("entry spans more than one line")
    if text != text.strip():
        failures.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        failures.append("entry contains control characters")
    if text.count(" ") < 2:
        failures.append("entry has too few words to read as a complaint")
    return failures


def main() -> int:
    failures = self_check(ENTRY)
    if failures:
        for failure in failures:
            print(f"SELF-CHECK FAIL: {failure}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Verify what actually landed on disk, not just what we intended.
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    on_disk = raw.decode("utf-8")
    disk_failures = self_check(on_disk)
    if raw.endswith(b"\n") or raw != ENTRY.encode("utf-8"):
        disk_failures.append("file bytes differ from entry text")
    if disk_failures:
        for failure in disk_failures:
            print(f"DISK CHECK FAIL: {failure}", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(on_disk)} chars to {OUTPUT_PATH}")
    print(on_disk)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
