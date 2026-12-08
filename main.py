"""Write one office one-liner to /output/entry.txt."""

import os

JOKE = "Dave's 'quick question' now has its own recurring calendar invite \u2014 I'm the only attendee, and I still decline it."

OUTPUT_PATH = "/output/entry.txt"


def main():
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
