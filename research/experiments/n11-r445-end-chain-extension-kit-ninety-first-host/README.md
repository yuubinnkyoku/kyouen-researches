# n11 r445-end chain extension kit - NINETY-FIRST HOST (2026-12-03)

Read-only audit artifact. Extends the ninetieth-host increment kit
(k315..k651, wl338..wl385, r386..r438) with the five class-5687 rows
**r441..r445** published in the 88th-host second log, so that the
logs-only ladder now reaches the current chain head of record
**r445-end** (7,663 rows) from published bytes alone. Also publishes
the frontier facts for worklist rows 446..703 against the rebuilt
r445-end state, with in-chain flags, for the next measurement hosts.

11x11 empty board: **UNKNOWN**. Nothing in this kit adopts a verdict,
flips a class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner (r423-end `c5054f33` remains head of record until adoption).
Node counts are df-pn bookkeeping, not distance.

## Files

- `scen/chain-r445-end-extension-rows.json` sha256
  `aca83ada6bc890dc6a7e94f36efb79156a654a31e433a631470e7c88e72e61bd`
  (222 bytes, trailing newline included). Format: array of
  `[label, [lo, hi, result, nodes]]` in ladder order; labels
  r441..r445; result: 1 = WIN, 2 = LOSS (chain encoding). Source:
  88th-host second log section 1 (chain-row lines), one row each.
- `scen/extension-pins.json` sha256
  `5837734b78e744c722c3ef7b00b53cfbb48dbca2ea12332f0f8dfb5ae5310163`
  (1,051 bytes, trailing newline included). Format:
  `{"<label>-end": [["<sha256>", "<source log filename>"], ...]}`.
  Carries the r438-end base pin plus the five extension pins
  r441-end..r445-end, all first published in the 88th-host second
  log section 2.
- `output/worklist-facts-446-703-r445end.csv` sha256
  `42bc86fcaf25270ffaebbe74a3e80468d23dba508c7137d4144f954cb09500ee`
  (13,293 bytes, 258 data rows + header). Columns:
  `probe_order,s5_index,lo,hi,legal,serving_class,class_unknown_now,
  in_chain_r445end,in_chain_verdict,in_chain_nodes`. Derived from the
  89th-host facts CSV (worklist rows 441-703, itself derived
  byte-exact from the first-principles probe-worklist
  `202992f5`); the in-chain columns are recomputed against the
  rebuilt r445-end state on this host.
- `reaudit/scripts/replay-r445-end-ninetyfirst.py` sha256
  `9b6b9ad1113f20e83110d3b55d2ccbe6dc96122eb169d5402c8d7b434d7b4d1a`
  (10,842 bytes). Self-contained replay (python3, stdlib only).

## Reproduction (run from the repo root)

```
python3 research/experiments/n11-r445-end-chain-extension-kit-ninety-first-host/reaudit/scripts/replay-r445-end-ninetyfirst.py
```

Inputs (all published repo files; the 90th-kit per-label checkpoint
pins are verified by that kit's own replay script, this one
re-verifies the k314-end / r434-end / r438-end state pins):

1. k20 head cache (sha256 `a6dfdd15...`, 6,928 rows),
2. the 55th-kit increment (294 rows, k21..k314),
3. the 90th-kit increment (438 rows, k315..r438),
4. the 89th-host facts CSV `worklist-facts-441-703.csv`,
5. this kit's rows, pins and output CSV.

## Verified on this host (all from published bytes, one pass)

- k314-end `81bd431e...` (7,222 rows), r434-end `1ba11d8e...`
  (7,654 rows), r438-end `ebc95cf6...` (7,658 rows) byte-exact; the
  90th kit's own replay script was also re-run on this host first:
  429/429 checkpoint pins matched, 0 FAIL, 33 superseded/typo pins
  classified exactly as the 90th-host README documents.
- **First independent verification of the 88th-host extension pins:
  r441-end `19f094fc...`, r442-end `80a845c1...`, r443-end
  `8b467e9e...`, r444-end `10464374...`, r445-end `ae5ad88e...`
  all byte-exact** (7,659..7,663 rows), with every published insert
  neighbour pair matching.
- 88th-host skip/absent claims confirmed against the rebuilt states:
  worklist 439/440 in-chain LOSS (1,633,710 / 4,387,291) at
  r438-end; 451 in-chain WIN 6,047,572 at r445-end;
  446/447/448/449/450/452 absent at r445-end.
- 88th-host legal values for rows 441..445 (90/92/89/94/93) match
  the 89th-host facts CSV on every row.
- 89th-host facts CSV corroborated: all 263 rows' in_chain_r434end
  flags, verdicts and node counts match the rebuilt r434-end state
  (2 in-chain: 451 WIN 6,047,572, 489 WIN 2,715,037).
- Lane tallies from the 90th-kit rows (machine-derived on this
  host): r386..r438 = 26W/27L, wl338..wl385 = 48W/0L, matching the
  88th/90th publications.

## Machine facts for the next hosts (derived from the rebuilt r445-end state)

- **Frontier: worklist row 446** (class 5687, key
  `1189513251579232512:128`, legal 94). Rows 446..450 and 452 are
  the next measurement batch; 451 is a skip (in-chain WIN).
- Window 446..703 = 258 rows; in-chain at r445-end: 2 (451, 489,
  both cross-class duplicates already measured in the 5830 lane).
- Class 5687 in the window: 46 rows (446..491), 2 in-chain, **44 to
  measure**. Then class 12643 (492..544), 13758 (545..597), 14103
  (598..650), 16513 (651..703), 53 rows each, all untouched
  (unknown_now 53 each).
- **Within-window duplicate key (new): `1189231845321998368:0`
  appears at rows 580 (class 13758) and 628 (class 14103)** - one
  measurement of row 580 closes row 628 as well.
- class 5687 lane rows measured so far: 441..445 = 5 LOSS / 0 WIN
  (adoption-pending; rows 439/440 skipped as already present).
