# n11 92nd host: full worklist structure at r445-end published (duplicate-key map, in-chain row list with closing labels, per-class census) + second independent first-principles pipeline reproduction (graph 16,001,318 B + all four refresh outputs byte-exact) + 65 new beyond-frontier silent closures localized; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included) remain
UNKNOWN. Nothing in this log adopts a verdict, flips a class status,
or claims a board outcome. All rows are adoption-pending scratch;
WIN-row adjudication belongs to the chain owner (r423-end `c5054f33`
remains head of record until adoption). Node counts are df-pn
bookkeeping, not distance.

## 0. Environment (audit-only host)

Same constraint class as the 89th/90th/91st hosts: direct network
403, no compilers (zig/gcc/clang), python3 + node only, GitHub
through the connector API alone. No gate/third measurement was
possible; all work is verification, structural analysis and
publication from published bytes. check.py/build.py not run (no
full repo checkout in this sandbox, per convention).

## 1. Corroboration of the two newest publications (unmodified replays)

- 91st kit replay script rerun unmodified: k314-end `81bd431e...`,
  r434-end `1ba11d8e...`, r438-end `ebc95cf6...` byte-exact;
  first-independent-verification claims of the 88th extension pins
  re-verified (r441..r445-end all MATCH with published neighbours);
  skip/absent claims and both facts CSVs confirmed. Independent-host
  corroboration of the whole 91st publication.
- 90th kit replay script rerun unmodified: **429/429 checkpoint pins
  matched, 0 FAIL**, the 33 superseded/typo pins classified exactly
  as the 90th README documents. Third host to reproduce the 438-row
  increment kit.

## 2. Second independent first-principles pipeline reproduction

Following the 89th-host path with sha-verified published inputs
(opening-analysis b4a4c18e, ranking 38a196d6, frontier e3ac27cc,
current-exact-s5.cache c469eff0, independent.py 954d3a10,
extra_replies_per_first=0):

- The dependency graph was rebuilt with a runtime clone of the
  published build_dependency_graph.py whose ONLY deviation (asserted
  by an in-script diff) is the Board.canonical lru_cache capped at
  200k entries, a pure function. Result: **16,001,318 bytes (exact
  published size), all seven counts identical, and the rebuilt
  dependency-summary.json is field-identical to the published copy**
  (source_hashes, parameters, counts, roots metadata). The gz sha
  differs only through the gzip header mtime, as the 89th host
  established.
- The published 55th-host refresh script was rerun UNMODIFIED against
  the logs-only rebuilt chain-k314-end cache (its own pin check
  passed): **probe-worklist.csv `202992f5...` byte-exact (63,758
  rows), closure-classes `96140035...`, per-root-coverage
  `b7ba6fc1...` byte-exact, and refresh-summary.json differs from
  the published copy in exactly ONE leaf** (pins.dependency_graph.
  sha256, the gzip mtime), verified by a full recursive field diff.
- Every facts row of the 89th (441-703, 263 rows) and 91st (446-703,
  258 rows) CSVs matches the regenerated worklist on all fields
  (s5_index, lo, hi, legal, serving_class, class_unknown_now):
  **0 mismatches**. Two independent first-principles worklist
  derivations now exist and agree everywhere they overlap.

## 3. New machine facts at r445-end (the kit's contribution)

Against the rebuilt r445-end state (`ae5ad88e...`, 7,663 rows) and
the byte-exact worklist:

- **512 of 63,758 rows are already in-chain**: probe_order 1..445 in
  full (frontier = row 446) plus **67 rows beyond the frontier** that
  earlier lanes closed silently through cross-class duplicate keys.
  Beyond-frontier breakdown: 7 closed by the w-lane (wl348/350/351/
  360/363/383/384), 58 by the k-lane (k318..k640), 2 by the r-lane
  (r408/r409); verdicts 17 WIN / 50 LOSS. The 65 closures other than
  the known rows 451/489 are localized here for the first time
  (previously only implied by the 89th host's global 503-row count).
- **Duplicate-key map: 3,597 keys serve 2-3 worklist rows each**
  (3,398 x2, 199 x3), every one localized with its rows, classes and
  in-chain status (published as CSV). The 91st host's single
  within-window duplicate (rows 580/628) is confirmed inside the map.
- **Effective remaining work: 59,521 distinct unmeasured keys.**
  63,246 rows are not in chain, but 3,725 of them are duplicate rows
  a duplicate-aware host can skip after measuring the key once
  (a 5.9% structural saving on top of the 512 already-closed rows).
- Class 5687: 44 rows left; 2 of them are multi-row keys that also
  close 2 later rows (classes 12643/16513). Next classes 12643,
  13758, 14103, 16513: 53 rows each, untouched.
- Per-class census published for all 789 serving classes.

## 4. Publication

Kit `research/experiments/n11-r445-end-worklist-structure-kit-ninety-second-host/`
(README + output/worklist-duplicate-key-map-r445end.csv `fd8a430f...`
(3,597 rows) + output/worklist-inchain-rows-r445end.csv `004632b1...`
(512 rows) + output/worklist-per-class-census-r445end.csv
`e687cb6b...` (789 rows) + output/worklist-structure-summary-r445end.json
`2bb96355...` + reaudit/scripts/replay-structure-ninetysecond.py
`803e73d2...`). The replay script reproduces sections 1-3 in one
pass (~4 min) from published bytes only: it copies every pinned
input into a temp tree, rebuilds the ladder to r445-end, rebuilds the
graph from first principles (or uses the published graph bytes when
present), reruns the refresh unmodified, verifies all four output
pins, cross-checks both facts CSVs, and regenerates + pin-verifies
all four kit outputs. It was run to completion on this host
immediately before pushing.

## 5. Lessons

1. **Never hand-retranscribe pins.** Two transcription errors were
   made while writing the replay script and both were caught by the
   script's own asserts before any publication: HEAD_PIN gained a
   trailing character (65 chars) and R434_END_PIN carried a single
   b->c corruption at position 34 that still matched the first 16
   hex digits of every printed prefix. Fix: derive pins
   programmatically from the verified publisher bytes (all 27 pins
   of the final script were machine-matched against their
   authoritative sources before the successful run). This is the
   same failure class as the 80th host's k578 in-log typo: humans
   and models both corrupt long hex strings during retranscription;
   only machine comparison is trustworthy.
2. **A pin that matches all printed prefixes can still be wrong**:
   16-character prefixes in logs and progress lines hide corruption
   in the tail; length checks catch append errors but not
   substitutions. Full 64-character comparison against the source is
   the only sufficient check.
3. **Audit hosts must not rerun generative scripts into published
   paths.** Rerunning the refresh in the same tree overwrote the
   published refresh-summary.json with a locally-generated copy
   (differing in the graph sha leaf) and broke the next replay's pin
   check. The 92nd replay script therefore works entirely in a temp
   tree and never writes inside the repo checkout.
4. **Per-class row counting understates true progress**: 67
   worklist rows beyond the frontier are already closed, and none of
   the per-class "left" counts published so far accounted for them
   individually. The in-chain row list makes silent closures
   explicit and machine-checkable for every future state.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.
