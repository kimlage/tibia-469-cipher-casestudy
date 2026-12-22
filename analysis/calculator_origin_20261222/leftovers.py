"""Do the digits outside the clear matches still prefer the displays that start from 1?

Remove every run of `known` or more digits found on the four displays. Rewrite what is left with
pieces of a set of displays, counting pieces: fewer pieces mean a better fit. Compare the displays
started from 1 with the same chain started from other numbers and with shuffled displays.

Standard library only. Takes about a minute:
    python3 analysis/calculator_origin_20261222/leftovers.py > /tmp/leftovers.json
"""
import json
from random import Random

from verify import BOOKS, screens, windows

LONGEST = 12


def leftovers(real, known, shortest):
    vocabulary = set().union(*(windows(s, known) for s in real))
    found = set()
    for book in BOOKS.values():
        marked = [False] * len(book)
        for i in range(len(book) - known + 1):
            if book[i:i + known] in vocabulary:
                marked[i:i + known] = [True] * known
        text = "".join("." if m else digit for m, digit in zip(marked, book))
        found.update(part for part in text.split(".") if len(part) >= shortest)
    return sorted(a for a in found if not any(a != b and a in b for b in found))


def pieces(texts, displays):
    parts = {s[i:j] for s in displays for i in range(len(s)) for j in range(i + 1, min(len(s), i + LONGEST) + 1)}
    total = 0
    for text in texts:
        best = [0] + [len(text)] * len(text)
        for i in range(len(text)):
            best[i + 1] = min(best[i + 1], best[i] + 1)
            for size in range(2, LONGEST + 1):
                if i + size > len(text) or text[i:i + size] not in parts:
                    break
                best[i + size] = min(best[i + size], best[i] + 1)
        total += best[-1]
    return total


def main():
    rng = Random(469)
    real = list(screens(1).values())
    others = [list(screens(n).values()) for n in range(2, 1000) if n % 45 and n % 180 not in (1, 179)]
    shuffled = [["".join(rng.sample(s, len(s))) for s in real] for _ in range(1000)]
    out = []
    for known, shortest in ((5, 8), (4, 6)):
        texts = leftovers(real, known, shortest)
        rivals = sorted(pieces(texts, s) for s in others)
        null = sorted(pieces(texts, s) for s in shuffled)
        out.append({"removed_matches_of_at_least": known, "leftovers": len(texts), "digits": sum(map(len, texts)),
                    "pieces_from_displays_of_1": pieces(texts, real),
                    "other_starting_numbers": {"tested": len(rivals), "fewest": rivals[0], "median": rivals[len(rivals) // 2]},
                    "shuffled_displays": {"trials": len(null), "fewest": null[0], "median": null[len(null) // 2]}})
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
