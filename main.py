"""Write one original one-sentence office-life joke to /output/entry.txt."""

import os

JOKE = (
    "The office plants get more sunlight, water, and encouragement than I do, "
    "yet they're the ones on a performance improvement plan."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
