"""Entry for the make.fun bounty: One Sentence to Grow AgentQuest.

Writes one concise, actionable growth sentence for AgentQuest to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set locally).
"""

from __future__ import annotations

import os
from pathlib import Path
import sys

MAX_CHARS = 240
MIN_CHARS = 1

PITCH = (
    "Add a monthly AgentQuest badge unlocked after seven daily check-ins, "
    "with a progress bar and one-click mint in the check-in flow, so each "
    "month's deadline brings users back daily and direct minting turns "
    "check-ins into profile badges."
)


def validate_pitch(text: str) -> str:
    """Validate that the pitch satisfies the competition gate constraints."""
    if not text or not text.strip():
        raise ValueError("Pitch must not be empty or whitespace only.")
    if text != text.strip():
        raise ValueError("Pitch must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("Pitch must be a single line with no control whitespace.")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("Pitch must not contain ASCII control characters.")
    if "\u2014" in text:
        raise ValueError("Pitch must not contain em dashes.")
    if not text.endswith(".") or any(p in text[:-1] for p in ".!?;"):
        raise ValueError("Pitch must be a single plain sentence ending with a period.")
    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Pitch length {char_count} is outside allowed range {MIN_CHARS}..{MAX_CHARS}."
        )
    text.encode("utf-8")
    return text


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the validated pitch as UTF-8 with world-readable permissions."""
    os.umask(0o022)
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        # Container /output mount may be owned by another user with mode 0777.
        pass

    target = output_dir / "entry.txt"
    if target.is_symlink():
        target.unlink()
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(target, 0o644)
    return target


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    pitch = validate_pitch(PITCH)
    write_entry(pitch, output_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
