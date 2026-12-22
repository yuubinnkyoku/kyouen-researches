# n11 published-winchild registry (0900z, 2026-12-22): full sweep of 108
battery kits -- 1,927 verdict rows, 86 WIN children; u61/u62 cross-reference:
8 citation-closable classes (4@61 incl. 8825 closed by its own battery, 4@62)
and 77 pre-measured key-slots banked

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** All registry rows are adoption-pending
  scratch; WIN/LOSS adjudication is the chain owner's alone. Citation
  closures proposed here follow the same ifadopted_r6 projection
  semantics as the bandscan's 8816 excluded_now precedent.
- check.py / build.py not run (no repo checkout; n11-lane convention).

## What this is

The 0900z winchild-citation audit covered only the 76 cross-band dual
keys of the u61 band. This kit extends the sweep to ALL published
battery verdict rows on main: 108 kit paths (107 derived from the
battery-claims listing + this session's 8825 kit), of which 92 have a
published costchild-verdict CSV (16 are in-flight/takeover batteries
with raws but no verdict CSV yet: 3717, 5947, 6397, 6419, 6475, 11605,
11941, 29231, 30208, 32595, 33301, 34106, 34700, 34885, 11735, 12213).

## Method

- input/kit-registry-fetch-list.json: the 107 derived kit paths
  (class, kit, verdict-CSV path), machine-derived from the claims
  listing names. 7 path derivations were corrected against the actual
  kit names (5343, 3392, 7948, 34217, 12549, 13397, 22886); the
  corrected paths are visible in the row sources of
  output/published-verdict-rows.csv.
- Every verdict CSV was fetched from main at HEAD 03bab2def
  (2026-12-22 ~10:55-11:15Z); all rows are transcribed verbatim into
  output/published-verdict-rows.csv (1,927 rows: kid, kit_class, kit,
  verdict, row_raw) and the WIN subset into
  output/published-winchild-registry.csv (86 rows).
- scripts/build_registry_outputs.py cross-references the registry
  against the published band-scan children CSVs (u61: 7,855 keys; u62:
  12,082 keys -- cited paths below; NOT republished here, fetch them
  into input/ to reproduce; the published files are CRLF, the
  cross-reference is line-ending agnostic) and produces the
  citation-closable and coverage outputs deterministically.

## Results

- **1,927 published verdict rows** across 92 closed kits; **86 WIN
  rows** (85 + 309954 from this session's 8825 battery).
- **u61 band (29 new@61 classes): 4 citation-closable**
  (output/citation-closable-u61.csv):
  - 26782: double WIN children 826480 (26516 kit) + 831029
    (25487-26776 kit), cross-battery.
  - 7486: 162791 (4364 kit).
  - 9435: 323727 (12914 kit).
  - 8825: 309954 (this session's own battery, STOP_AT_WIN terminal
    7/61, closed by measurement).
  - Pre-measured coverage: 32/1,769 key-slots (output/coverage-u61.csv).
- **u62 band (73 new@62 classes): 4 citation-closable**
  (output/citation-closable-u62.csv):
  - 31765: double WIN children 901588 (30409 kit) + 923944 (31542
    kit), cross-battery.
  - 26779: 816226 (26060 kit).
  - 29201: 547154 (17061 kit).
  - 12253: 414415 (12549 kit).
  - Pre-measured coverage: 45/4,526 key-slots (output/coverage-u62.csv).
  - NOTE: the 4,227 u62-extension keys (serving only u62-band classes)
    have ZERO published verdict rows today; the 45 pre-measured slots
    all come from dual-service keys already in the u61 band.
- **Completeness statement for the u61 band:** the full 86-key WIN
  registry was cross-referenced against all 7,855 u61 children; the only
  new@61 classes with a published WIN child are the 4 listed above. The
  0900z winchild-citation audit's 3-class proposal is thereby confirmed
  complete (plus 8825 closed by its own battery).
- **Structural recommendation (reiterated, now with data):** the
  extraction should consume this registry (or rebuild it from the
  costchild-verdict CSVs) so that citation-closable classes are
  excluded from viable ranking before batteries are staged. With the
  registry in hand, the u61 band's effective battery queue is 29 - 4 =
  25 classes, and the u62 extension's is 73 - 4 = 69.

## Files

- input/kit-registry-fetch-list.json -- 107 derived kit paths.
- output/published-verdict-rows.csv -- 1,927 rows, verbatim.
- output/published-winchild-registry.csv -- 86 WIN rows, verbatim.
- output/citation-closable-u61.csv / -u62.csv -- machine-built.
- output/coverage-u61.csv / -u62.csv -- machine-built.
- scripts/build_registry_outputs.py -- deterministic cross-reference.

## Published children CSVs (cited, not republished)

- u61: research/experiments/n11-next-bracket-r6-u61-bandscan-0900z-20261222/output/band-scan-u61/next-bracket-children-r6-u61.csv
- u62: research/experiments/n11-next-bracket-r6-u61-bandscan-0900z-20261222/output/band-scan-u62/next-bracket-children-r6-u62.csv

## Session log

research/log/2026-12-22-published-winchild-registry-0900z.md (closure-time
updates).
Claim: research/claims/2026-12-22-0900z-published-winchild-registry-claim.md.
