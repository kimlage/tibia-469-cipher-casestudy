# AGENTS.md — working notes for agents & contributors

**Status: archival, corrected on 22 December 2026.** The 70 books are pieces of a
calculator's output, copied, cut and shuffled. The current account is
[docs/wiki/19-calculator-origin.md](docs/wiki/19-calculator-origin.md). The June 2026 report and
wiki pages 1 to 18 are kept as written and carry a notice; do not cite their
claims about a solved two-digit cipher, exhausted number systems or proof that
the books carry no message. No translation has been verified. This file orients
anyone (human or agent) who works in the repository.

## Documentation mode: "frozen artifact" wiki-viva

This repo follows the documentation conventions of the **wiki-viva kit** (an
external Markdown/Git living-wiki toolkit) in **frozen-artifact mode**: pages
carry lightweight frontmatter and a declared page type, the wiki has a
map-of-contents and diagrams, and the public/private boundary is respected
(see `private/` in `.gitignore`). The kit's *live-operational* machinery —
ingestion pipeline, LLM context pass, daily cockpit, freshness/staleness gates,
karma — is intentionally **NOT** run here, because the project is finished.
Do not try to "re-enliven" a closed case study; that is precisely the
activity-over-outcome failure mode the project itself diagnosed. The repo's
conventions are declared in [`wiki.config.yaml`](wiki.config.yaml) and
[`wiki.page-types.yaml`](wiki.page-types.yaml).

## Data & reproduction

- The numbers on the current page come from
  [`analysis/calculator_origin_20261222/`](analysis/calculator_origin_20261222/README.md)
  (standard library only).
- The evidence for every number in the June report is committed under
  [`analysis/audit_20260609/`](analysis/audit_20260609/) (scripts + raw outputs).
- The operational SQLite DB (`data/bonelord_operational.sqlite`) is **not
  committed** (large, regenerable). Regenerate it from the committed `.xlsx`
  workbooks with `scripts/export_workbook_to_sqlite.py` (see
  [`scripts/README.md`](scripts/README.md)). Open the DB read-only
  (`file:...?mode=ro`).
- `row0` is the June code→symbol table. It rebuilds all 70 books only with the
  annotated omitted zeroes, and its symbols largely coincide with a fan-published
  table. Treat its letters as labels, not as evidence. Treat any external
  German/MHG-style "readings" as audit-only candidates, **never** as truth.
- Known pitfall: SQL queries in some terminals can silently return 0 rows —
  always print row counts.

## The Outcome Ledger (the reusable discipline — keep it)

Activity is **not** progress. Session count, iteration number, and number of
scripts/tables created must never be reported as progress. A round counts as
semantic progress ONLY if, under an honest, reproducible check, at least one of
these strictly increases:

1. **CRIBS_REPRODUCED_UNDER_HOLDOUT** — plaintexts reproduced by a method that
   did not see that item's answer. *(0 books.)*
2. **CODES_CONFIRMED_EXTERNALLY** — digit→word codes attested by a CipSoft /
   in-game source — not the project's own decoder, not a fan guess.
   *(0 at word level; 13 internally-consistent codebook entries, validation-only.)*
3. **BOOKS_NO_PROSE_TO_ACCEPTED** — books crossing PROMOTED_NO_PROSE → an
   accepted, non-pareidolic reading. *(0/70.)*
4. **GT_PHRASES_PASSING_EXTERNALLY** — phrases passing against attested external
   text, not round-trip against the project's own decoder. *(0.)*

Decoder self-output and fan guesses are inadmissible for these metrics. A round
that moves no metric is logged "NEGATIVE / plateau confirmed" — a valid,
acceptable outcome, not a failure to paper over. Structural fixes (e.g. the
70/70 reconstruction fix) are logged separately as `STRUCTURAL_FIX` and do not
count as semantic progress.

## If you extend the analysis

- Keep changes analysis-only; the decode core is frozen.
- Promotion gates remain strict: assign no plaintext meaning to a `row0`
  template until it survives contrastive slot checks, contig/overlap validation,
  and a contradiction audit.
- Before calling a search space exhausted, list what was tested and what was not.
  The June study declared every number system closed without trying a tangent.
- What could change the current account: a statement from CipSoft, an original
  older than the 2004 and 2005 copies, or a fixed rule that predicts an independently checkable passage.
