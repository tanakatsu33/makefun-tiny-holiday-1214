import os
from pathlib import Path


# Join the holiday name and its one-line celebration with the fixed separator.
HOLIDAY_NAME = "Almost-There Day"
CELEBRATION = (
    "at 3 p.m., finish the one tiny last step of something 90% done, "
    "then give it a full standing ovation."
)
TEXT = f"{HOLIDAY_NAME}: {CELEBRATION}"


def main():
    if not TEXT.strip():
        raise ValueError("Holiday text must not be empty or whitespace-only")
    if "\r" in TEXT or "\n" in TEXT:
        raise ValueError("Holiday text must be a single line")
    if len(TEXT) > 140:
        raise ValueError("Holiday text must be at most 140 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
