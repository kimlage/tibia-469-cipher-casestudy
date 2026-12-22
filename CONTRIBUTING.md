# Contributing

**This is an archival study, corrected in December 2026.** The 70 books are pieces
of a calculator's output ([current account](docs/wiki/19-calculator-origin.md)). The
June 2026 conclusion that they were a solved two-digit cipher was wrong. The
repository is not an actively developed tool, but corrections are welcome.

## What is welcome

- **Corrections.** If a number, citation, or claim is wrong or unsupported by
  the committed evidence in
  [`analysis/calculator_origin_20261222/`](analysis/calculator_origin_20261222/README.md)
  or [`analysis/audit_20260609/`](analysis/audit_20260609/),
  open an issue or PR with the specific file/line and the corrected value. The
  project keeps an explicit corrections ledger (final report §7) — accuracy
  matters more than tidiness.
- **Reproduction reports.** If you re-run the audit pipeline and get different
  numbers, that is a first-class contribution. Say what you ran and what you got.
- **New primary evidence.** A statement from CipSoft, a version of the books
  older than the 2004 and 2005 copies, a recording from the game, or a rule fixed in advance that predicts where a book
  was cut. If you have a primary, citable source (not a fan decode, not an LLM
  output), open an issue.

## What is out of scope

- New speculative "solutions" of the books produced by substitution search,
  an LLM, or pattern-matching. The project's whole discipline is to **refuse**
  plausible-looking decodes that cannot beat a self-anagram / null control.
  A proposed reading must come with the control it beats; otherwise it is
  pareidolia (final report §4.6, case study).

## Ground rules

- Be honest about uncertainty; cite a reproducible source for any quantitative
  claim (a DB query rerun or a primary web page actually read).
- Respect the IP boundary: this repo studies a CipSoft game nominatively and is
  not affiliated with CipSoft (see [NOTICE](NOTICE)). Do not add ripped game
  assets or original book prose.
- By contributing you agree your contribution is licensed under the repository's
  [MIT License](LICENSE).
