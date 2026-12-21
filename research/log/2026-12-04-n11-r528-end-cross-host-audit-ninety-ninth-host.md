# n11 99th host (audit-only): r528-end kit unchanged cross-host replay PASS (first outside the publishing host) + raw-level/cross-host corroboration audits of class-12643 rows 520..528 + coverage map updated to r528end + next-battery inputs 529..544 published (2026-12-04)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a
class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner. Node counts are df-pn bookkeeping, not distance or
depth claims.

Audit-only host: no compiler, no direct network (curl CONNECT
403); GitHub reachable only through the connector API. All
inputs were fetched as published bytes via `get_file_contents`
(k20 head cache 290,436 B included; its sha256 `a6dfdd15...` was
verified against the published pin before use). Start HEAD
`75b15db0` (w136 envelope repair); the newest n11-lane commit at
start was `870f1702` (97th host third log, r528-end kit), which
is the audit target. No parallel n11 pushes appeared during this
session.

## 1. Unchanged cross-host replay of the r528-end kit (first replay outside the 97th host)

Assembled the replay inputs (k20 head cache, 55th/90th/91st/
94th/95th/97th increment+extension row json files, both 94th-host
logs) plus all 95 files of the r528-end kit, then ran the
published `reaudit/scripts/replay-r528-end-ninetyseventh.py`
unchanged. **ALL PINS MATCH**:

- k20 head -> k314-end `81bd431e` -> r434-end `1ba11d8e` ->
  r438-end `ebc95cf6` -> r445-end `ae5ad88e` -> r452-end
  `fb84de4d` -> r464-end `62788b97` -> r519-end `a68681dc`
  (7,735 rows) all byte-exact
- r520-end `d7199b26` (7,736) -> ... -> r528-end `cc44c7c6`
  (7,744) all byte-exact, verdict 2, gate nodes 9,046,833 (max,
  row 520) down to 2,262,770 (row 524), all inside 15M
- facts CSV (492-703): 212 rows, in-chain 37 MATCH (28 recovered
  95th-segment rows + the 9 new rows)
- frontier 529 = `1188967893811856384:4` legal 88 (class 12643)
- remaining census 12643:16 / 13758:53 / 14103:53 / 16513:53

## 2. Raw-level consistency audit (new script `verify-r528-raws-ninetyninth.py`, 0 failures)

- input manifest: 9/9 sha256 OK
- gate battery: 36 raws, 4/4 node-exact per row on (legal, is_or,
  budget, result, nodes); row keys verified; wall ranges match
- third impl: 18 raws, pair node-identical per row on every
  field except wall; all clean
- consolidated raw files are exact multisets of the individual
  raws (36 gate / 18 third)
- results CSV: all fields MATCH the raws (legal, budget, verdict,
  gate nodes 4/4, wall range, third nodes pair, third ttOv pair)
- scen extension rows json: 9/9 MATCH gate raws and results CSV

## 3. Cross-host corroboration audit (new script `verify-r528-vs-premeasure-ninetyninth.py`, 0 failures)

The 97th kit's claim that its fresh third pairs are
node-identical to the recovered dead-session premeasure pairs
(published in the r519-end kit) was verified field by field:

- premeasure A/B pairs 520..528: node-identical, clean
- r528 third pairs vs premeasure pairs: 9 rows x 10 fields
  node-identical (incl. ttOverwrites in the tail)
- recovered premeasure CSV rows 520..528: all fields MATCH

Rows 520..528 are therefore **two-host, two-implementation
confirmed LOSS(2)** (root gate 4/4 + third impl, two sessions),
in-chain and pinned through r528-end. The incident notes in the
97th kit (two foreground re-runs for 521/523 after a file-cleanup
race) are consistent with the published raws: both re-run passes
are node-identical to their partners and to the premeasure pairs.

## 4. Coverage map r528end + next-battery inputs (new script `build-coverage-r528end-ninetyninth.py`)

- cross-kit consistency: 184 rows (520..703) agree on all static
  fields between the r528end facts CSV and the 98th host's
  r519end coverage map
- facts CSV transition: r528end = r519end + exactly the 520..528
  in-chain flag flips; all 212 rows otherwise unchanged
- rows 520..528 moved `premeasure_pair` ->
  `gate_confirmed_loss_in_chain`; everything else carried over
- per-status at r528end: 9 gate_confirmed_loss_in_chain,
  3 gate_confirmed_win_unpinned (574/582/585), 101
  premeasure_pair, 1 premeasure_single_pass (529), 70 none
- unpinned measured verdicts: 91 LOSS + 14 WIN (11 premeasure
  14103 + 3 gate-confirmed 13758; all adoption-pending)
- published `next-battery-inputs-529-544/` (16 exact-replay
  input CSVs + sha256 manifest, format identical to the 97th
  kit's input/) and `frontier-inputs-529-703.csv` (all 175
  remaining rows, one target line per row)

## 5. Next worklist for measurement hosts (frontier order)

1. rows 529..544 (class 12643): 529 re-pair (single-pass
   premeasure LOSS only) + 530..544 fresh (no evidence) - closes
   the class-12643 worklist segment (16 rows)
2. class 13758: gate battery for the 50 premeasure-LOSS rows;
   574/582/585 gate-confirmed WIN (pins deferred); 597 promotion
   candidate (30M clean 15,109,428, gate confirmation pending)
3. class 14103: 11 WIN candidates first (608@30M largest third);
   648/650 no premeasure
4. class 16513: 651..703 untouched

## 6. Lessons

- run_typescript 60 s program budget: bulk-fetching ~95 kit files
  needs chunking (~15-20 files per run); fetch+write pairs are
  ~3.5 s each. Writes persist across killed runs, but the last
  fetched-but-unwritten file must be re-fetched.
- tuple `in` checks tuple membership, not tuple equality:
  `(a,b) in (a,b)` is False; use `==` when comparing a key pair
  against a stored pair (caused a false key-mismatch report
  during script bring-up, caught before publication).
- counting regex capture groups by eye is unreliable; a parse
  failure on a known-good raw line means the group count is off
  by one, not that the raw is malformed.

Publication: `research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/`
(README, reaudit scripts 3, output: audit-logs.txt,
coverage-map-520-703-r528end.csv, coverage-summary-r528end.json,
frontier-inputs-529-703.csv, next-battery-inputs-529-544/ x17).

check.py/build.py not run (no knowledge items changed; no
repo-wide checkout on this host; n11-lane convention). 11x11
UNKNOWN.
