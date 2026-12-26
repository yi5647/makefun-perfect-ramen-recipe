"""One-line recipe for the perfect bowl of ramen.

Writes one cookable sentence, 200 characters or fewer, to
/output/entry.txt: broth, noodle timing, seasoning, toppings,
and the finishing trick (toasted sesame oil last).
"""
import os

ENTRY = (
    "Simmer chicken stock with ginger, garlic, soy, mirin and "
    "miso; cook fresh noodles 2 minutes, add broth, a jammy "
    "6.5-minute egg, spring onion, nori, chilli oil, and "
    "toasted sesame oil last."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
