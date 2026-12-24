"""Generate the 3 PM refill text entry for make.fun."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

MESSAGE = (
    "hey, right by your mouse. it's 3pm. I'm all cold dregs and a dried coffee ring. "
    "pls refill me. that 40oz water bottle keeps you hydrated. I keep you employed."
)


def build_entry() -> str:
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(MESSAGE) <= 159):
        raise ValueError(f"Entry length must be 1-159 chars, got {len(MESSAGE)}.")
    return MESSAGE


def main() -> None:
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{entry}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
