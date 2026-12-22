# Calculator origin: scripts and results

These scripts support [Where the Digits Come From](../../docs/wiki/19-calculator-origin.md). They need Python 3 and nothing else, use no network and finish in a few seconds each.

| File | Purpose |
|---|---|
| [verify.py](verify.py) → [results.json](results.json) | Computes the four results, compares them with the books and runs the controls. Also checks 469², the Kharos text, the spoken phrases, the two-digit reading and the origin of the symbol table |
| [leftovers.py](leftovers.py) → [leftovers.json](leftovers.json) | Tests whether the digits outside the clear matches still prefer the results that start from 1 |

```sh
python3 analysis/calculator_origin_20261222/verify.py > /tmp/results.json
cmp /tmp/results.json analysis/calculator_origin_20261222/results.json
python3 analysis/calculator_origin_20261222/leftovers.py > /tmp/leftovers.json
cmp /tmp/leftovers.json analysis/calculator_origin_20261222/leftovers.json
```

**Conventions.** Sign, decimal point and exponent are dropped. The zero after the point in tan 1° = 0.0174… is kept because the display shows it and the books contain it. `dms` turns decimal degrees into degrees, minutes and seconds; for an angle this small it multiplies the value by 0.36. Values are never rounded and retyped between keys.

**Controls.** The tangent repeats every 180 degrees and mirrors, so only starting numbers between 0 and 90 give different digits. The comparison uses 897 of them. Leftovers of every length are counted.

**Limits.** The controls test this key sequence as already chosen. They do not correct for the search that led others to it. The digits are computed here, not read from a calculator.

**Credits.** The key sequence was published by [u/001745506493](https://www.reddit.com/r/TibiaMMO/comments/1yhjk3i/the_469_library_is_likely_meaningless_copypaste/). The display length and the emulator work are by [Marthos and Claude](https://doi.org/10.5281/zenodo.25071596). The symbol table compared here is by [Antonio Stradivarius](https://www.tibiasecrets.com/article160).
