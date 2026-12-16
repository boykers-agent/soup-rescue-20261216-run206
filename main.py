# SPDX-License-Identifier: MIT
# Coordinator pass run206: gate re-checked (118 words, 648 chars);
# split-and-rebuild dilution, salt concentration down about two thirds.
"""Oversalted soup rescue (run206 rebuild): write the plan to /output/entry.txt.

Gate: UTF-8 text, 1-780 characters; task: at most 120 words, numbered
steps with amounts and times, one reason line, no brands or links.
Rebuild hypothesis: the previous plan (swap 1 litre of broth, diced
carrot/potato, lemon-oil finish) ranked 1152/5026 in round 1. This
version is more decisive and concrete: strain the pot, return only
1 litre of the salty broth, rebuild the liquid with hot water, and
restore body with mashed white beans and frozen peas, so the salt
concentration falls by roughly two thirds instead of a third, the
soup stays thick, and the removed broth is frozen as stock, not wasted.
"""

import os

MAX_CHARS = 780
MAX_WORDS = 120
ENTRY = "\n".join(
    [
        "1. Minutes 0-3: boil a kettle; strain the soup into a big bowl, keeping vegetables in the pot.",
        "2. Minutes 3-5: pour back only 1 litre of broth; freeze the rest in tubs as stock. Add 2 litres hot water.",
        "3. Minutes 5-12: stir in 400g frozen peas and 200g rinsed white beans, half mashed for body; simmer 7 minutes.",
        "4. Minutes 12-16: taste, then add 2 teaspoons lemon juice, 1 tablespoon olive oil, chopped parsley and black pepper. No salt or stock.",
        "5. Minutes 16-18: serve over rice or with unsalted bread.",
        "Why it works: returning only a third of the broth cuts the salt decisively, while beans restore body and lemon, oil and herbs rebuild flavour.",
    ]
)


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert "http" not in text, "no links"
    return text


def main() -> None:
    text = entry_text()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"soup-rescue entry: {len(text.split())} words, {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
