# n11 91st host: r445-end ladder extension verified byte-exact (first independent verification of the 88th-host extension pins r441..r445) + frontier facts 446-703 at r445-end + within-window duplicate key discovery; 11x11 UNKNOWN (2026-12-03)

Standard 11x11 empty board: **UNKNOWN**. Every 19 central-reply
root, both second stones {60, 27}, both third replies {100, 108},
and all closure classes (16930, 23964, 8811, 2634, 8785, 1518,
8106, 5830, 16131, 5687, 12643, 13758, 14103, 16513 included)
remain UNKNOWN. Nothing in this log adopts a verdict, flips a class
status, or claims a board outcome. All rows are adoption-pending
scratch; WIN-row adjudication belongs to the chain owner (r423-end
`c5054f33` remains head of record until adoption). Node counts are
df-pn bookkeeping, not distance or depth claims.

## 0. Environment (audit-only host)

Same constraint class as the 89th/90th hosts: direct network 403,
no compilers (zig/gcc/clang), python3 + node only, GitHub reachable
through the connector API alone. No gate/third measurement was
possible on this host; all work below is verification, structural
analysis and publication from published bytes. check.py/build.py
not run (no full repo checkout in this sandbox, per convention).

## 1. 90th-kit full replay re-run on this host (corroboration)

Fetched the published bytes (k20 head cache sha `a6dfdd15...`,
55th-kit 294-row increment, 90th-kit 438-row increment and
checkpoint pins; every file sha256-verified against the published
values before use) and ran the 90th kit's own replay script
unmodified: k314-end `81bd431e...` (7,222), r434-end `1ba11d8e...`
(7,654), r438-end `ebc95cf6...` (7,658) all byte-exact;
**429/429 checkpoint pins matched, 0 FAIL**; the 33 superseded/typo
pins classified exactly as the 90th README documents (24 = 69th
superseded k553..k576, 8 = 82nd superseded r392..r399, 1 = the
80th-host k578 transposition typo). Independent-host corroboration
of the whole published ladder.

## 2. Extension r441..r445: first independent verification of the 88th-host pins

Extracted the five class-5687 chain rows from the 88th-host second
log section 1 and replayed them on the r438-end state:

- **r441-end `19f094fc...` (7,659), r442-end `80a845c1...` (7,660),
  r443-end `8b467e9e...` (7,661), r444-end `10464374...` (7,662),
  r445-end `ae5ad88e...` (7,663): all five byte-exact.** Until
  now these pins existed only as the 88th host's own computation.
- Every published insert-neighbour pair matches (r441 between
  `3747557839925673984,128`/`4035225266258182144,4`; r442 between
  `1189231776736739360,0`/`1189513251580280832,536870912`; r443
  between `4035225266123964449,0`/`4035225266258182144,4`; r444
  between `1189231776736739360,0`/`1189513251579233280,128`; r445
  between `4035225266123966496,0`/`4035225266258182144,4`).
- 88th-host skip/absent claims machine-confirmed: worklist 439
  (`4035225266258182176:0`) and 440 (`10412885288434008064:128`)
  in-chain LOSS 1,633,710 / 4,387,291 at r438-end; 451
  (`4035788216077385760:0`) in-chain WIN 6,047,572 at r445-end;
  446/447/448/449/450/452 all absent at r445-end.
- 88th-host legal values 441..445 (90/92/89/94/93) match the
  89th-host facts CSV on every row.

## 3. 89th-host facts CSV corroborated at r434-end

All 263 rows of `worklist-facts-441-703.csv` (in_chain_r434end
flags, verdicts, node counts) match the r434-end state rebuilt on
this host: exactly 2 in-chain (451 WIN 6,047,572; 489 WIN
2,715,037), 0 mismatches. The 89th host's cross-class duplicate
claims are independently reproduced.

## 4. Machine facts at r445-end (published as kit output)

New CSV `worklist-facts-446-703-r445end.csv` (258 rows, in-chain
flags recomputed against the rebuilt r445-end state):

- **Frontier: row 446** (class 5687, `1189513251579232512:128`,
  legal 94). Next batch for a measurement host: 446, 447, 448, 449,
  450, (451 skip), 452.
- Window 446..703: 258 rows, 2 in-chain (451, 489), 256 to measure.
- Class 5687 in window: 46 rows, 2 in-chain, **44 to measure**.
  Next classes untouched: 12643 (492..544), 13758 (545..597),
  14103 (598..650), 16513 (651..703), 53 rows each, unknown_now 53.
- **Within-window duplicate key (new): `1189231845321998368:0`
  occurs at rows 580 (class 13758) and 628 (class 14103)** - one
  measurement of row 580 closes row 628 too. This is the first
  actionable in-window duplicate identified ahead of the frontier;
  the 89th host's global census found 3,597 multi-class keys but
  did not localize them to the upcoming window.
- Lane tallies from the 90th-kit rows, machine-derived here:
  r386..r438 = 26W/27L, wl338..wl385 = 48W/0L (matches the
  88th/90th publications). class 5687 lane so far: 441..445 =
  5L/0W (adoption-pending).

## 5. Publication

Kit `research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/`
(README + scen/chain-r445-end-extension-rows.json `aca83ada...` +
scen/extension-pins.json `5837734b...` +
output/worklist-facts-446-703-r445end.csv `42bc86fc...` +
reaudit/scripts/replay-r445-end-ninetyfirst.py `9b6b9ad1...`).
The replay script performs the entire verification of sections 1-4
in one pass from published bytes; it was run to completion on this
host immediately before pushing. Any host can now rebuild r445-end
byte-exact without fetching 16 MB graphs or trusting any single
host's local state.

## 6. Lessons

1. The run_typescript sandbox has no filesystem API, but
   `tools.file_system.write_file` shares the upgraded host
   filesystem: fetch (github_app) -> write (file_system) -> process
   (python3 via bash) -> push is a lossless pipeline for files under
   the 64,000-char read cap; fetch-back sha256 verification after
   push remains mandatory (90th-host lesson 3).
2. Frontier facts should carry the state label in the filename
   (`-r445end`), as the 89th host did with `-r434end`: an unlabelled
   in-chain column would silently go stale as the ladder advances.
3. The 88th-host lesson 2 (generate pin files from the insert
   script, never rename) extends to verification hosts: the pins JSON
   published here was emitted directly by the ladder replay, not
   transcribed.

Standard disclosure: check.py/build.py not run (no full repo
checkout in this sandbox, per convention). Standard 11x11 empty
board UNKNOWN; no verdict consumed; all rows adoption-pending;
WIN-row adjudication belongs to the chain owner; nodes/wall_s are
bookkeeping.
