# The Tibia "469" Bonelord books

**The 70 Hellgate books are pieces of a calculator's output, copied, cut and shuffled.** Set a scientific calculator to degrees, type `1` and press `tan`, `sin`, `dms`, `ln`. Runs of four or more digits from those four results cover 64.9% of the 11,263 digits in the books. Nobody has published a translation of any passage that can be checked, and we found no sign of a message.

| Key | Digits on the display |
|---|---|
| `tan` | `0174550649282175857651288952197278` |
| `sin` | `304648349434350816709042159561145` |
| `dms` | `109673405796366294015255177442012` |
| `ln` | `911800364672435345275601996847709` |

**We did not discover this.** [u/001745506493 published the key sequence](https://www.reddit.com/r/TibiaMMO/comments/1yhjk3i/the_469_library_is_likely_meaningless_copypaste/) on 10 December 2026. [Gustavo Marthos and Claude](https://doi.org/10.5281/zenodo.25071596) released a detailed paper the same day. We recomputed the digits and repeated the comparison with our own copy of the books.

*Not affiliated with or endorsed by CipSoft GmbH. CipSoft has not commented on the calculator, as far as we know.*

## What this repository got wrong

Until 22 December 2026 this page said the books were a solved two-digit cipher and that every number system had been ruled out. Both claims were wrong.

| June 2026 claim | What the evidence shows |
|---|---|
| The number-system explanation is exhausted | We never tried a tangent. Our [audit of 22 June](analysis/numeric_innovation_source_audit_20260622/reports/final_numeric_innovation_source_audit.md) tested 31 sources, including π, *e*, square roots and random number generators. Our own notes already quoted the in-game line "It was me who assisted the great calculator to assemble the bonelords language". |
| 99 codes map to 14 symbols with zero ambiguity | That holds only after 195 missing zeroes are put back at positions we had annotated. From the digits and the number of codes alone, 68 of the 70 books can be read in more than one way. |
| An outside source independently supports our symbols | Our table matches [the one TibiaSecrets published in 2024](https://www.tibiasecrets.com/article160) on 82 of the 83 codes they share, and our workbook lists that article among its references. The article starts from a guess that a number spells NARCISSIST. Our language statistics rest on that table. |
| The books are provably free of any message | Copying makes a text compressible whether or not the original pieces meant something. The calculator is the real reason to doubt a message. We cannot rule out meaning in the order of the pieces. |
| The books and the spoken phrases are two unrelated ciphers | The split holds only in part. The two long strings spoken by A Wrinkled Bonelord occur digit for digit in the books, as does Chayenne's 2009 reply. Other phrases, such as Knightmare's and Avar Tar's poem, do not, and show no trace of the four results. Their origin is unknown. |
| The Kharos text mixes books 2 and 13 with new digits | It has exactly the digits of book 22, in another order. |

**What still holds.** Twenty books sit whole inside another book. No published translation, German or English, has passed a test. [Full account and controls](docs/wiki/19-calculator-origin.md)

## Why "469"?

469² = 219,961, which is 611 full turns plus 1 degree. Its tangent is therefore the tangent of 1°, and `469` `x²` `tan` `sin` `dms` `ln` gives the same four results. [Kiowen Vonry posted this](https://www.tibia.com/forum/?action=thread&threadid=5004171&postid=39624256#post39624256) on the official forum on 17 December 2026, crediting someone else. It may be a coincidence: 40 of the 900 three-digit numbers behave the same way.

## Check it yourself

With Python 3 and no other packages, in a few seconds:

```sh
python3 analysis/calculator_origin_20261222/verify.py
python3 analysis/calculator_origin_20261222/leftovers.py
```

## What is still open

- About 35% of the digits lie outside any run of four or more digits from the four results, so they cannot be attributed with confidence. They fit the same four results better than any alternative we tried.
- Who built the books, and on which calculator. The paper ran Windows 98 in an emulator and it shows exactly these 33 digits. No other old version was tested, and we have not run it ourselves.
- How the author chose where to cut and in what order to paste.
- Where the other phrases come from, and whether the name 469 refers to the square.

An older original, a statement from CipSoft or a passage whose meaning can be checked independently would settle some of this. [Open an issue](https://github.com/kimlage/tibia-469-cipher-casestudy/issues) if you have one.

## What is in this repository

| Document | Contents |
|---|---|
| [Where the digits come from](docs/wiki/19-calculator-origin.md) | Current findings, controls and corrections |
| [Scripts and results](analysis/calculator_origin_20261222/README.md) | How to reproduce the numbers on this page |
| [Final report, June 2026](docs/469_final_report.md) | The original study, kept as written |
| [Project wiki](docs/wiki/README.md) | Background, experiments and dead ends, mostly from June |
| [Case study](case-study/README.md) | The method, what it caught and what it missed |
| [June audit data](analysis/audit_20260609/README.md) and [exploratory scripts](scripts/README.md) | Inputs and raw outputs |

## License, data and trademarks

The analysis, code and documentation use the [MIT License](LICENSE). The numeric data come from *Tibia* and are included to make the study reproducible. *Tibia* and *Bonelord* are trademarks of CipSoft GmbH. [Data provenance](NOTICE)
