"""One-line excuse for being late to work (115 of 160 characters).

The snooze button gets the punchline: everyone has negotiated with it.
"""

from pathlib import Path

LINE = (
    "I'm late because my alarm did its job, I did mine by ignoring it, "
    "and the snooze button quietly filed for overtime."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
