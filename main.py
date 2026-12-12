#!/usr/bin/env python3
"""Leave the houseplant's polite little note where the judges look.

The plant has been patient for weeks. This program simply writes its
one remembered grievance to entry.txt in the output folder.
"""

import os
from pathlib import Path

# Sweet on the surface, but that brown leaf is being kept on purpose,
# dated to the exact day the watering can last made an appearance.
NOTE = (
    "No rush at all — I've only kept this one brown leaf since day "
    "nineteen as a small souvenir of the last time you remembered "
    "the watering can existed."
)


def leave_note(folder: Path) -> Path:
    """Write NOTE to entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-200 characters, not whitespace-only.
    assert 1 <= len(NOTE) <= 200, "line must be 1-200 characters"
    assert NOTE.strip(), "line must not be whitespace only"
    assert "\n" not in NOTE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(NOTE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback so a
    # hand-run still leaves the note where the judges will find it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    leave_note(out_dir)


if __name__ == "__main__":
    main()
