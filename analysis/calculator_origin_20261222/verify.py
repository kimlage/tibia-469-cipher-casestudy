"""Check that the 70 Hellgate books are cut-up output of a scientific calculator.

Key sequence (degrees): 1 -> tan -> sin -> dms -> ln.
Published by u/001745506493 on 10 December 2026; see README.md for credits.

Standard library only, no network. Run from anywhere:
    python3 analysis/calculator_origin_20261222/verify.py > /tmp/results.json
    cmp /tmp/results.json analysis/calculator_origin_20261222/results.json
"""
import json
from decimal import Decimal, getcontext, ROUND_FLOOR
from pathlib import Path
from random import Random

getcontext().prec = 70
ROOT = Path(__file__).resolve().parents[1]
BOOKS = json.loads((ROOT / "audit_20260609/books_digits.json").read_text())
CODES = json.loads((ROOT / "audit_20260609/hs_corpus.json").read_text())["books"]
SYMBOLS = json.loads((ROOT / "mechanism_model_20260618/mechanical_formula_469.json").read_text())["code_to_symbol"]
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
RAD = PI / 180
SEED = 469

KHAROS = ("5159564611414519058452176521972783046487963661252757896721277889438872785726118576421761458895219618"
          "0031651288899751121615127215196805970")
# Spoken by A Wrinkled Bonelord (Hellgate library) and by Chayenne (interview, 2009).
OLD_SPEECH = {"A Wrinkled Bonelord 1": "485611800364197", "A Wrinkled Bonelord 2": "78572611857643646724",
              "Chayenne 1": "114514519485611451908304576512282177", "Chayenne 2": "6612527570584"}
# Numeric speech that does not occur in the books, in the groups used by its sources.
LATER_SPEECH = {who: groups.replace(" ", "") for who, groups in {
    "Knightmare": "3478 67 90871 97664 3466 0 345",
    "The Evil Eye": "653 768 764",
    "Elder Bonelord": "659 978 54 764",
    "Avar Tar": "29639 46781 9063376290 3222011 677 80322429 67538 14805394 6880326 677 63378129 "
                "337011 72683 149630 4378 453 639 578300 986372 2953639",
    "Your True Colour (2012)": "78567 34334 989 135 65142",
    "Poll option C (2020)": "663 902073 7223 67538 467 80097"}.items()}
# Final table of TibiaSecrets article 160 (Antonio Stradivarius, 6 May 2024); a point is a blank cell.
ARTICLE_160 = ("*NRVF.IIIT", "NEFNAETVII", "RFAOL.NS.N", "VNOEBLVATN", "FALB.FN..N",
               ".E.LF.IET.", "ITNVNIEACV", "IVSA.EANEA", "II.T..CEAT", "T.NNNIVAT.")


def sin(x):
    x = x.remainder_near(2 * PI)
    term = total = x
    n = 1
    while abs(term) > Decimal(10) ** -68:
        term *= -x * x / ((n + 1) * (n + 2))
        n += 2
        total += term
    return total


def tan(x):
    return sin(x) / sin(x + PI / 2)


def dms(x):
    x = abs(x)
    degrees = x.to_integral_value(ROUND_FLOOR)
    minutes = (x - degrees) * 60
    whole = minutes.to_integral_value(ROUND_FLOOR)
    return degrees + whole / 100 + (minutes - whole) * 60 / 10000


def mantissa(x, digits):
    """The first significant digits of x, the last one rounded, without sign, point or exponent."""
    return f"{abs(x):.{digits - 1}e}".split("e")[0].replace(".", "")


def chain(start):
    """Values after tan, sin, dms, ln, never retyping a rounded number."""
    t = tan(start * RAD)
    s = sin(t * RAD)
    d = dms(s)
    return t, s, d, d.ln()


def screens(start, digits=33):
    values = chain(Decimal(start))
    shown = dict(zip(("tan", "sin", "dms", "ln"), (mantissa(v, digits) for v in values)))
    if Decimal("0.01") <= abs(values[0]) < Decimal("0.1"):
        # tan(1 degree) = 0.0174...: the zero after the point is on the display and in the books.
        shown["tan"] = "0" + shown["tan"]
    return shown


def windows(text, k):
    return {text[i:i + k] for i in range(len(text) - k + 1)}


def covered(text, vocabulary, k):
    marks = set()
    for i in range(len(text) - k + 1):
        if text[i:i + k] in vocabulary:
            marks.update(range(i, i + k))
    return len(marks)


def pair_parses(raw, tokens, codes):
    """Ways to read raw as `tokens` two-digit codes when the zero of 0x codes may be dropped."""
    ways = {0: 1}
    for _ in range(tokens):
        step = {}
        for pos, n in ways.items():
            for width in (1, 2):
                end = pos + width
                if end <= len(raw) and raw[pos:end].zfill(2) in codes:
                    step[end] = step.get(end, 0) + n
        ways = step
    return ways.get(len(raw), 0)


def main():
    rng = Random(SEED)
    books = list(BOOKS.values())
    total = sum(map(len, books))
    assert len(books) == len(set(books)) == 70 and total == 11263

    real = screens(1)
    out = {"screens": real, "coverage": {}}
    book_windows = {k: set().union(*(windows(b, k) for b in books)) for k in (4, 5, 6, 8)}
    for k in (4, 5, 6, 8):
        vocabulary = set().union(*(windows(s, k) for s in real.values()))
        hits = [covered(b, vocabulary, k) for b in books]
        out["coverage"][k] = {"digits": sum(hits), "percent": round(100 * sum(hits) / total, 2),
                              "books_with_a_match": sum(map(bool, hits)),
                              "distinct_shared": len(vocabulary & book_windows[k]),
                              "distinct_in_books": len(book_windows[k])}

    def shared(strings):
        return len(set().union(*(windows(s, 4) for s in strings)) & book_windows[4])

    shuffled = [shared(["".join(rng.sample(s, len(s))) for s in real.values()]) for _ in range(10000)]
    out["control_shuffled_screens"] = {"observed": shared(real.values()), "trials": len(shuffled),
                                       "mean": round(sum(shuffled) / len(shuffled), 2), "max": max(shuffled)}
    others = sorted(((shared(screens(n).values()), n) for n in range(2, 1000)
                     if n % 45 and n % 180 not in (1, 179)), reverse=True)
    out["control_other_starting_numbers"] = {
        "tested": len(others), "best": [{"start": n, "shared": v} for v, n in others[:3]],
        "note": "same chain started from every whole number 2-999, except multiples of 45 and the "
                "equivalents of 1 (n = 1 or 179 modulo 180)"}

    # The last digit on a display is rounded; the books keep the rounded digit.
    longer = screens(1, 45)
    ending = {}
    for name in ("tan", "ln"):
        size = len(real[name])
        shown, true = real[name][-7:], longer[name][:size][-7:]
        ending[name] = {"display_ends": shown, "in_books": sum(b.count(shown) for b in books),
                        "unrounded_digits": true, "unrounded_in_books": sum(b.count(true) for b in books)}
    out["rounding_at_33_digits"] = ending

    square = 469 ** 2
    alike = [n for n in range(100, 1000) if n * n % 180 == 1]
    out["square_of_469"] = {"value": square, "modulo_180": square % 180, "modulo_360": square % 360,
                            "same_four_screens": screens(square) == real,
                            "three_digit_numbers_with_square_1_modulo_180": len(alike),
                            "share_percent": round(100 * len(alike) / 900, 1),
                            "occurrences_of_219961_in_books": sum(b.count(str(square)) for b in books)}

    inside = [i for i, b in BOOKS.items() if any(b in c for j, c in BOOKS.items() if j != i)]
    out["assembly"] = {"books_contained_in_another": len(inside),
                       "kharos_is_a_rearrangement_of_book_22": sorted(KHAROS) == sorted(BOOKS["22"])
                       and KHAROS != BOOKS["22"]}

    out["speech_found_in_books"] = {who: sum(text in b for b in books) for who, text in OLD_SPEECH.items()}
    four = set().union(*(windows(s, 4) for s in real.values()))
    later = sum(len(windows(t, 4) & four) for t in LATER_SPEECH.values())
    null = [sum(len(windows("".join(rng.sample(t, len(t))), 4) & four) for t in LATER_SPEECH.values())
            for _ in range(2000)]
    out["later_speech"] = {"digits": sum(map(len, LATER_SPEECH.values())),
                           "books_containing_it": sum(t in b for t in LATER_SPEECH.values() for b in books),
                           "four_digit_matches_with_screens": later,
                           "shuffled_at_least_as_many_percent": round(100 * sum(x >= later for x in null) / len(null), 1)}

    # The June model reads the books as two-digit codes once the dropped zeroes are annotated.
    inventory = {c for codes in CODES.values() for c in codes}
    parses = {i: pair_parses(BOOKS[i], len(CODES[i]), inventory) for i in BOOKS}
    assert min(parses.values()) >= 1
    out["june_two_digit_reading"] = {
        "codes": len(inventory), "tokens": sum(map(len, CODES.values())),
        "books_with_a_single_parse": sorted((i for i, n in parses.items() if n == 1), key=int),
        "books_with_several_parses": sum(n > 1 for n in parses.values()),
        "median_parses": sorted(parses.values())[35]}
    filled = {f"{r}{c}": cell for r, row in enumerate(ARTICLE_160) for c, cell in enumerate(row)
              if cell != "." and f"{r}{c}" in SYMBOLS}  # code 39 never occurs in the books
    out["june_symbol_table"] = {
        "codes_in_both": len(filled), "same_symbol": sum(SYMBOLS[c] == v for c, v in filled.items()),
        "different": {c: {"article_160": v, "june_table": SYMBOLS[c]} for c, v in filled.items() if SYMBOLS[c] != v}}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
