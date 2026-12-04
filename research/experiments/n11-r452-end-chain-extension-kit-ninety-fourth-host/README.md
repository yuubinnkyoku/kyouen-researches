# n11 r452-end chain extension kit - NINETY-FOURTH HOST (2026-12-03)

Measurement artifact. Extends the ninety-first-host extension kit
(r441..r445) with the six class-5687 rows **r446..r450 and r452**
measured and published in the ninety-fourth-host log, so that the
logs-only ladder now reaches **r452-end** (7,669 rows) from
published bytes alone. Also publishes the frontier facts for
worklist rows 453..703 against the rebuilt r452-end state, with
in-chain flags, for the next measurement hosts.

11x11 empty board: **UNKNOWN**. Nothing in this kit adopts a
verdict, flips a class status, or claims a board outcome. All rows
are adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner (r423-end `c5054f33` remains head of record until
adoption). Node counts are df-pn bookkeeping, not distance.

## Files

- `scen/chain-r452-end-extension-rows.json` sha256
  `b285df636e464f7113246284128b1056c4e142b3df9c29ef9fcb6ef6bdc748fd`
  (264 bytes, trailing newline included). Format: array of
  `[label, [lo, hi, result, nodes]]` in ladder order; labels
  r446..r450, r452 (r451 skipped: in-chain WIN 6,047,572); result:
  1 = WIN, 2 = LOSS (chain encoding). Source: ninety-fourth-host log
  section 1 (chain-row lines), one row each.
- `scen/extension-pins.json` sha256
  `1b53300c29be7ebb3c300ef7412b8cd3208b5e6bdaf020ae4e57fb29326f26e0`
  (1,073 bytes, trailing newline included). Format:
  `{"<label>-end": [["<sha256>", "<source log filename>"], ...]}`.
  Carries the r445-end base pin plus the six extension pins
  r446-end..r452-end, first published in the ninety-fourth-host log
  section 2.
- `output/worklist-facts-453-703-r452end.csv` sha256
  `67282a8a63ecfe82f4bb4c2addfc1633f298a5dd5ae29ee33b780cebddda4a38`
  (12,961 bytes, 251 data rows + header). Columns:
  `probe_order,s5_index,lo,hi,legal,serving_class,class_unknown_now,
  in_chain_r452end,in_chain_verdict_r452end,in_chain_nodes_r452end`.
  Derived from the 91st-host facts CSV (worklist rows 446..703 at
  r445-end, itself derived byte-exact from the first-principles
  probe-worklist `202992f5`); the in-chain columns are recomputed
  against the rebuilt r452-end state on this host.
- `reaudit/scripts/replay-r452-end-ninetyfourth.py` sha256
  `8daa718fdad276483829dfe6a8f600ce6c1592f5e76e784d077a0e4a4a9ed75e`
  (12,532 bytes). Self-contained replay (python3, stdlib
  only).

## Reproduction (run from the repo root)

```
python3 research/experiments/n11-r452-end-chain-extension-kit-ninety-fourth-host/reaudit/scripts/replay-r452-end-ninetyfourth.py
```

Inputs (all published repo files):

1. k20 head cache (sha256 `a6dfdd15...`, 6,928 rows),
2. the 55th-kit increment (294 rows, k21..k314),
3. the 90th-kit increment (438 rows, k315..r438),
4. the 89th-host facts CSV `worklist-facts-441-703.csv`,
5. the 91st-kit extension rows and pins (r441..r445),
6. this kit's rows, pins and output CSV.

## Verified on this host (all from published bytes, one pass)

- k314-end `81bd431e...` (7,222 rows), r434-end `1ba11d8e...`
  (7,654 rows), r438-end `ebc95cf6...` (7,658 rows), r445-end
  `ae5ad88e...` (7,663 rows) byte-exact; the 91st extension pins
  r441-end..r445-end re-verified with every insert neighbour pair
  matching.
- **This kit's six pins r446-end `740f4172...`, r447-end
  `65195c4d...`, r448-end `057be90d...`, r449-end `2a864ef3...`,
  r450-end `6b40e34c...`, r452-end `fb84de4d...` (7,664..7,669
  rows) all reproduced byte-exact from the published rows alone.**
- Skip/absent claims confirmed against the rebuilt states: 439/440
  in-chain LOSS (1,633,710 / 4,387,291) at r438-end; 451 in-chain
  WIN 6,047,572 at r445-end; 446/447/448/449/450/452 absent at
  r445-end.
- 89th-host facts CSV corroborated at r434-end (263 rows, 2
  in-chain); this kit's facts CSV verified at r452-end (251 rows,
  1 in-chain: 489 WIN 2,715,037).
- Legal values for rows 446..452 (94/94/96/95/96/87) match the
  89th-host facts CSV on every row.

## Machine facts for the next hosts (derived from the rebuilt r452-end state)

- **Frontier: worklist row 453** (class 5687, key
  `1189513251581329408:128`, legal 91). Rows 453..458 are the next
  measurement batch.
- Window 453..703 = 251 rows; in-chain at r452-end: 1 (489,
  cross-class duplicate already measured in the 5830 lane).
- Class 5687 in the window: 38 rows left to measure. Then class
  12643 (492..544), 13758 (545..597), 14103 (598..650), 16513
  (651..703), 53 rows each, all untouched (unknown_now 53 each).
- Within-window duplicate key (from the 91st kit, still ahead of
  the frontier): `1189231845321998368:0` at rows 580 (class 13758)
  and 628 (class 14103) - one measurement of row 580 closes row 628
  as well.
- class 5687 lane rows measured so far: 441..452 = 11 LOSS / 0 WIN
  (adoption-pending; rows 439/440/451 skipped as already present).
