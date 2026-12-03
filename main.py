"""One word. The whole bounty.

The chosen word is "hiraeth" — a Welsh word for a deep, aching longing
for a home that no longer exists, or that never was. It is a real word,
it lands in one breath, and it carries beauty, strangeness, and power
at once: homesickness with no home to return to. It is not the obvious
first word anyone reaches for, and it needs no explanation to hit.

Reconsidered against the alternatives before finalising: "petrichor" is
beautiful but the single most obvious pick, so it loses on freshness and
risks colliding with identical entries; "saudade" is close — deep longing,
musical — but more familiar and less strange; "vellichor" is a coined
neologism and risks failing the judge's "a real single word" test;
"ineffable" is clever but cold, "defenestration" funny but one-note.
"Hiraeth" beats them all on the judge's own order: real word, emotional
punch, charge, freshness, stands alone.
"""

import os

WORD = "hiraeth"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
