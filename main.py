"""Write the fridge's one-line dating profile to /output/entry.txt."""

import os

LINE = (
    "Single, emotionally available, and stocked accordingly: four mustards, "
    "one heroic egg, no milk, and a Tupperware from 2024 he's still not "
    "ready to open up about."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
