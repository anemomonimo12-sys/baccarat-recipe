#!/usr/bin/env python3
"""Write an original DIY perfume recipe inspired by Baccarat Rouge 540's
public notes to /output/entry.txt (UTF-8, 1-1000 characters)."""

import os

ENTRY = """Ruby Air: BR540-inspired home blend (original, from public notes only)
Buy materials from a perfumery supplier; absolutes below are 10% in perfumer's alcohol so they pour by drops.
One 10 ml spray at 20%: make 2 ml concentrate (about 40 drops): amberwood accord 10, ambroxan 10% in DPG (ambergris facet) 8, jasmine absolute 10% 6, saffron accord 4, fir balsam absolute 10% 4, ethyl maltol 10% (sugar-cane sweetness) 4, cedarwood oil 3, oakmoss absolute 10% 1.
In a glass vial add base first: ambroxan, amberwood, fir balsam, cedar, oakmoss, ethyl maltol; then jasmine, saffron last. Cap, swirl, rest 48 hours. Add 8 ml perfumer's alcohol (96% ethanol); shake gently.
Macerate 3-4 weeks cool and dark, shaking daily week one. Settled when the alcohol blast fades and saffron melts into warm amberwood-balsam. Filter only if hazy; rest 48 hours.
Patch-test first; obey each supplier's skin limits. Wear 1-2 sprays on pulse points, do not rub. Store upright, away from heat/light; flammable.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
