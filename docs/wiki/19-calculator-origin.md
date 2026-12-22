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

**Repetition does not explain the match.** The books repeat themselves heavily, so we also counted each four-digit sequence once. The books and the four results share 103 distinct sequences. Shuffling the digits of each result 10,000 times gave 14 on average and never more than 31. We also ran the same keys from 897 other starting numbers, from 0.1 to 89.9 in steps of 0.1. The best shared 27.

**The rounding matches too.** The logarithm continues …684770**8**914… and a 33-digit display rounds it to …684770**9**. Five copies in the books end in the rounded form and none in the unrounded one. The paper ran the Windows 98 calculator in an emulator and it shows exactly 33 digits. The Windows 11 calculator shows one or two fewer. No other old version was tested, and we have not run Windows 98.

**The rest of the digits point the same way, less strongly.** About 35% of the digits fall outside runs of four or more. We counted each leftover fragment once, 757 digits in all, and rewrote them using pieces of the four results. It takes 372 pieces. The best of the 897 other starting numbers needs 390, and the best of 1,000 shuffles needs 388. The remainder looks like shorter scraps of the same material. This does not exclude a few digits from elsewhere.

**`dms` is the weakest of the four.** Alone it covers 4.0% of the digits, and the other three cover 61.2% without it. Its last five digits never appear in the books, while those of the other three do. The paper reports the same weakness.

## How the books were assembled

Twenty of the 70 books sit whole inside another book. The Kharos text has exactly the digits of book 22, the only book for which that is true, and can be written with 14 runs copied from it. Shuffled versions of the same digits need at least 64. The author copied, cut and reordered text that already existed. We know of no rule that predicts where.

## The name 469

469² = 219,961 = 611 × 360 + 1. In degrees, the tangent of 219,961 is the tangent of 1, so `469` `x²` `tan` `sin` `dms` `ln` produces the same four results. We confirmed this with high-precision arithmetic.

This would explain the name, but the evidence is thin. Of the 900 three-digit numbers, 40 (4.4%) have a square with the same property. The number 219961 does not occur in the books. We know of no official statement.

## Corrections to the June study

- **Number systems were called exhausted.** The [audit of 22 June](../../analysis/numeric_innovation_source_audit_20260622/reports/final_numeric_innovation_source_audit.md) tested ten constants, five integer sequences and sixteen generator settings. It had no trigonometric values. Our [lore audit](10-lore-source-audit.md) had already singled out the in-game line "It was me who assisted the great calculator to assemble the bonelords language". We took "assemble" as support for our copying model and never tested the calculator.
- **"99 codes, 14 symbols, zero ambiguity."** The table reproduces the books only with 195 omitted zeroes restored at annotated positions. Given just the digits and the number of codes per book, only books 38 and 63 have a single reading. The median book has about 50,000.
- **"Independently corroborates."** The June report said this about the alphabet and three anchors, and a later audit about 13 codes. Of the 83 codes that occur in the books and are filled in the [table published by Antonio Stradivarius in May 2024](https://www.tibiasecrets.com/article160), 82 carry the same symbol in ours. The exception is code 58. Our workbook lists the article among its references and even gives code 39 the same symbol, although that code never occurs in the books. The article starts by reading `62792068657272657261` as NARCISSIST. The same digits are the hexadecimal text `by herrera`. It then assumes that mirrored pairs such as 34 and 43 stand for the same letter.
- **The five disqualifiers.** The letter frequencies and the mirror symmetry describe that table, so they say little about the digits. The heavy copying does not depend on it and still stands.
- **"Provably message-free."** The model of copied blocks compresses the books well. It would do the same if the blocks had been cut from an enciphered text, so compression alone proves nothing about meaning.
- **"A fixed text-to-code lexicon."** The long repeated strings were copied as digits. There is no need for an encoded text behind them.
- **"Two unrelated ciphers."** This holds only in part. `485611800364197` and `78572611857643646724`, the two long strings spoken by A Wrinkled Bonelord, occur in one and six books. The two parts of Chayenne's 2009 reply occur in eleven and nine, which June had already noted. Six other phrases (206 digits) occur in no book and share a single four-digit run with the calculator results, no more than chance. Their English readings remain community guesses.
- **Kharos.** The June report described it as material from books 2 and 13 plus about 19 new digits. It is a rearrangement of book 22, which is itself contained in book 2.

## What we cannot say

We cannot prove that the books say nothing. The order of the pieces could in principle carry something, and no test excludes that. We only know that the digits have an ordinary source, that every translation checked so far has failed, and that no rule we know predicts the cuts of a book it was not fitted to.

Progress would need an older original than the copies from November 2004 and January 2005 cited in the paper, a statement from CipSoft or a passage with a meaning that can be checked independently.
