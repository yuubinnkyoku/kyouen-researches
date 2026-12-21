# n11 block pin registry third-party xcheck (0950z, 2026-12-12)

Independent third-party verification of the 0920z block pin registry
cross-check kit
(`research/experiments/n11-block-pin-registry-xcheck-0920z-20261212/`,
commits 57d84419 / a1f940f7 / ef14fb00 / f723740c / 8a4ab125).

Result: **XCHECK0950Z_OK=156 XCHECK0950Z_BAD=0, exit 0, two runs
byte-identical** (`output/run1.txt` == `output/run2.txt`). The 0920z
registry, its 98-check transcript, and the 22-pair pin surface of the
18683 / 19299 / 20417 / 20423 block reproduce exactly, and an
independently authored second implementation re-derives every value
from the primary raws and the nine published prose sources with zero
conflicts.

Session profile: repo-side long-term lane, **repo-only container** (no
lane dirs, no fleet binary, no knowledge mount beyond the personal
knowledge base). All evidence is repo-published bytes.

## Axes (all in `scripts/verify_registry_xcheck_0950z.py`, stdlib only)

- **X1 kit copy integrity**: the 52-file 0920z kit is transported whole
  under `input/kit0920z/`; all 51 MANIFEST-sha256 entries rehash OK.
- **X2 published-verifier rerun**: `build_pin_registry.py` executed
  twice from the copy; both transcripts byte-identical to the published
  `output/run1.txt` / `run2.txt`; the rewritten `registry.csv` is
  byte-identical; exits 0; final line `REGISTRY0920Z_OK=98
  REGISTRY0920Z_BAD=0`.
- **X3 independent raw extraction**: own parsers (field-split, not the
  published per-source regexes) for the 7 value-pin rows' `.done`,
  pp1 replay, third.A/B, third.done raws; C1-style internal
  consistency; own T1 table.
- **X4 independent gather extraction**: `partners-gather-18683.txt`
  split on `==> ` headers; for r1964 / r860 / r888 all 4 gate pp
  replays must agree on (result, nodes, budget, key, legal), third
  A==B; the obligations CSV OB1/OB2/OB3 expectations must equal the
  gather values (own CSV column parse; the CSV's partner_row is column
  5, partner_class column 6 -- an initial column misread here was
  caught by this verifier's own X4 partner check and fixed before
  publication, disclosed below).
- **X5 T1 vs registry**: all 10 raw-grounded rows match the published
  `registry.csv` field by field (gate result/nodes/budget, third
  result/nodes), tier=raw.
- **X6 independent prose extraction**: own segment/window extraction
  over the 9 source documents (bullet heads with pair-bullet
  exclusion, `==`-window attribution to the partner row, the two table
  formats). Every extracted mention equals T1 for raw-grounded rows
  and the registry value for prose rows; every multi-source row is
  unique across sources. All 9 prose rows and 8 of the 10 raw rows
  are covered (r1964/r860 are gather-only, covered by X4; NOTEd, not
  BAD).
- **X7 independent pair extraction**: `==` scan + spaced ` = ` form +
  obligations CSV + both table formats; exactly 22 unordered pairs, no
  row in two pairs, and the set equals the pair list published in the
  0920z transcript byte-for-byte.
- **X8 provenance**: git blob SHA-1 of each of the 46 kit0920z input
  files == the pinned origin blob SHA on `main` at HEAD `78521a10`
  (2026-12-12 09:41Z), listed in `input/origin-blob-shas-0950z.txt`.
  This re-verifies the 0920z kit's own 46/46 provenance claim at a
  later HEAD and confirms the 8a4ab125 [3/4 fix] (the claim-0850z
  source copy is byte-identical to the repo log file again).

## Authoring disclosure

The first draft of this verifier had two defects, both caught by its
own checks before publication (the failed drafts were not published):

1. obligations CSV partner column misread (partner_class used instead
   of partner_row) -- surfaced as 3 X4 BADs + 5 X7 false pairs;
2. bullet-segment windows did not stop at paragraph/table boundaries,
   so a prereg-19299 bullet's window bled into the OB table and
   misattributed r862's values to r1973 -- surfaced as 2 X6 BADs.

Both were parser defects of the xcheck verifier, not data conflicts;
after the fix, all 156 checks pass. This is the same failure mode the
0920z session disclosed for its own first draft (3 regex parse
defects), and it re-confirms the repo lesson: parse defects surface as
BADs and must be fixed before publication, never suppressed.

## Reproduce

```
python3 scripts/verify_registry_xcheck_0950z.py
```

from the kit root. Deterministic (stdlib only, no clock, no network);
exit 0 iff BAD == 0; writes `output/transcript.txt` (== run2).

## What this buys the lane program

- The block's consolidated pin registry (19 rows, 22 pairs) is now
  verified by two independent implementations: the published
  per-source-regex verifier (0920z) and this segment/window verifier
  (0950z). Any future lane output can be checked against
  `input/kit0920z/output/registry.csv` mechanically.
- The erratum axis (r6715, commit 4b4f780c) is re-confirmed from the
  raws: gate `2 9845678 15000000` / third `2 11644822 15000000
  pair-identical` in both the 0700z prose and the raws.
- The remaining reproduction obligations are unchanged and enumerable
  from the registry: 19299-side r1973/r862/r894 already discharged
  lane-side (0810z kit); 20417/20423-side r1994/r1995/r912/r914 plus
  the mutual r6896==r6951 pending the in-flight lanes; 20418-side
  r8248/r8252/r8232 unmeasured (lane not staged).

## Epistemic status

- **11x11 empty board: UNKNOWN.** Nothing in this kit is a verdict.
  r860's WIN(1) is a pinned class-row df-pn ledger value, not the
  empty-board result and not a distance.
- Verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's
  exclusive call. Nodes are df-pn ledger counts.
- check.py / build.py not executed (no repo checkout; standing
  disclosure).
- User's computer unreachable (scheduled task execution).
