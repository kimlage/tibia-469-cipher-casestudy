---
page_id: calculator-origin
page_type: finding
context: bonelord-469
visibility: public_candidate
status: closed
updated_at: 2026-12-22
moc_parent: README.md
source_refs: [analysis/calculator_origin_20261222]
---

# 19. Where the Digits Come From

[Wiki home](README.md) · [Scripts and results](../../analysis/calculator_origin_20261222/README.md)

**The 70 Hellgate books are made of pieces of four calculator results.** In degrees, type `1` and press `tan`, `sin`, `dms`, `ln`, each key acting on the previous result. This page replaces the June account of the books as a two-digit cipher.

## Who found it

| Date (2026) | Event |
|---|---|
| 10 December | u/001745506493 [publishes the key sequence](https://www.reddit.com/r/TibiaMMO/comments/1yhjk3i/the_469_library_is_likely_meaningless_copypaste/) on Reddit |
| 10 December | Gustavo Marthos and Claude release [a paper with data and code](https://doi.org/10.5281/zenodo.25071596). They date their own derivation to 8 December and leave priority of publication to the Reddit post |
| 17 December | Kiowen Vonry [writes on the official forum](https://www.tibia.com/forum/?action=thread&threadid=5004171&postid=39624256#post39624256) that 469 squared is equivalent to 1 in degrees, crediting someone else |
| 22 December | This repository repeats the calculation and corrects its June claims |

## The evidence

We recomputed the four results to 33 digits and compared them with the books [as archived here in June](../../analysis/audit_20260609/books_digits.json).

| Shortest run counted | Digits covered, of 11,263 | Books with a match |
|---:|---:|---:|
| 4 | 7,311 (64.9%) | 70 |
| 5 | 5,540 (49.2%) | 70 |
| 6 | 4,025 (35.7%) | 69 |
| 8 | 1,958 (17.4%) | 66 |

**Repetition does not explain the match.** The books repeat themselves heavily, so we also counted each four-digit sequence once. The books and the four results share 103 distinct sequences. Shuffling the digits of each result 10,000 times gave 14 on average and never more than 31. Starting the same key sequence from 966 other whole numbers never gave more than 18.

**The rounding matches too.** The logarithm continues …684770**8**47 and a 33-digit display rounds it to …684770**9**. Five copies in the books end in the rounded form and none in the unrounded one. According to the paper, the Windows 98 calculator shows exactly 33 digits and the Windows 11 calculator one or two fewer. We have not run Windows 98.

**The rest of the digits point the same way.** We removed every match of four or more digits and rewrote what was left using pieces of the four results. Counting each leftover once, that is 620 digits. It takes 301 pieces. The best of the 966 other starting numbers needs 324, and the best of 1,000 shuffles needs 308. The remainder looks like shorter scraps of the same material. The margin is small, so this does not exclude a few digits from elsewhere.

## The name 469

469² = 219,961 = 611 × 360 + 1. In degrees, the tangent of 219,961 is the tangent of 1, so `469` `x²` `tan` `sin` `dms` `ln` produces the same four results. We confirmed this with high-precision arithmetic.

This would explain the name, but the evidence is thin. Of the 900 three-digit numbers, 40 (4.4%) have a square with the same property. The number 219961 does not occur in the books. We know of no official statement.

## Corrections to the June study

- **"Every number system is exhausted."** The [audit of 22 June](../../analysis/numeric_innovation_source_audit_20260622/reports/final_numeric_innovation_source_audit.md) tested ten constants, five integer sequences and sixteen generator settings. It had no trigonometric values. Our [lore audit](10-lore-source-audit.md) had already singled out the line about "the great calculator" that helped assemble the language, and we read it only as a metaphor for copying.
- **"99 codes, 14 symbols, zero ambiguity."** The table reproduces the books only with 195 omitted zeroes restored at annotated positions. Given just the digits and the number of codes per book, only books 38 and 63 have a single reading. The median book has about 50,000.
- **"Independently corroborated."** Of the 83 codes that occur in the books and are filled in the [table published by Antonio Stradivarius in May 2024](https://www.tibiasecrets.com/article160), 82 carry the same symbol in ours. The exception is code 58. That article starts by reading `62792068657272657261` as NARCISSIST. The same digits are the hexadecimal text `by herrera`. It then assumes that mirrored pairs such as 34 and 43 stand for the same letter.
- **The five disqualifiers.** The letter frequencies and the mirror symmetry describe that table, so they say little about the digits. The heavy copying does not depend on it and still stands.
- **"Provably message-free."** The model of copied blocks compresses the books well. It would do the same if the blocks had been cut from an enciphered text, so compression alone proves nothing about meaning.
- **"A fixed text-to-code lexicon."** The long repeated strings were copied as digits. There is no need for an encoded text behind them.
- **"Two unrelated ciphers."** `485611800364197` and `78572611857643646724`, both spoken by A Wrinkled Bonelord, occur in one and six books. The two parts of Chayenne's 2009 reply occur in eleven and nine. Six later phrases (206 digits) occur in no book and share a single four-digit run with the calculator results, no more than chance. The English readings of those phrases remain community guesses.

## What we cannot say

We cannot prove that the books say nothing. The order of the pieces could in principle carry something, and no test excludes that. We only know that the digits have an ordinary source, that every translation checked so far has failed, and that no rule we know predicts the cuts of a book it was not fitted to.

Progress would need a dated original, a statement from CipSoft or a passage with a meaning that can be checked independently.
