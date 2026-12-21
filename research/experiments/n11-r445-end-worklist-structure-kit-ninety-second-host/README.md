# n11 r445-end worklist structure kit - NINETY-SECOND HOST (2026-12-03)

Read-only audit/planning artifact. Publishes, for the first time as
machine-checkable files, the **complete structure of the 63,758-row
probe-worklist against the current chain head of record r445-end**:

- the full duplicate-key map (every worklist key that serves two or
  three classes, with all its rows and its in-chain status),
- the full in-chain row list (512 rows, each with verdict, nodes, the
  lane label that measured it, and the duplicate-of order),
- the per-class census (789 serving classes),
- the structure summary.

Any measurement host can now skip already-closed rows and
duplicate rows without re-deriving anything, and the effective
remaining work is a published number instead of an estimate.

This host also performed the **second independent first-principles
reproduction of the whole planning pipeline** (after the 89th host):
the joint S5 dependency graph was rebuilt from the published
build script and sha-verified inputs (16,001,318 bytes, all seven
counts, dependency-summary.json identical to the published copy),
and the published 55th-host refresh script was rerun UNMODIFIED,
reproducing all four outputs byte-exactly (probe-worklist
202992f5..., closure-classes 96140035..., per-root-coverage
b7ba6fc1...; refresh-summary.json differs from the published copy in
exactly one leaf, the gzip-header-mtime sha of the rebuilt graph).

11x11 empty board: **UNKNOWN**. Nothing in this kit adopts a verdict,
flips a class status, or claims a board outcome. All rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the chain
owner (r423-end `c5054f33` remains head of record until adoption).
Node counts are df-pn bookkeeping, not distance.

## Files

- `output/worklist-duplicate-key-map-r445end.csv` sha256
  `fd8a430f9eaaa8ac7989bf8af86cf771c3b56eb719d58de7eae91d4697016feb`
  (3,597 data rows + header). Columns: `lo,hi,row_count,rows,
  in_chain_r445end,in_chain_verdict,in_chain_nodes`; `rows` is
  `probe_order:serving_class` entries joined by `;`. Sorted by the
  earliest probe_order. Derived from the byte-exact regenerated
  probe-worklist (202992f5) and the rebuilt r445-end state.
- `output/worklist-inchain-rows-r445end.csv` sha256
  `004632b12989fc9387c87c264253be908a6db490d4311ba40820795e711c9d28`
  (512 data rows + header). Columns: `probe_order,serving_class,lo,hi,
  in_chain_verdict,in_chain_nodes,closed_by_label,duplicate_of_order`.
  `closed_by_label` is the lane label (k/wl/r) whose published row
  inserted the key (empty for pre-k21 head rows);
  `duplicate_of_order` is the earliest probe_order carrying the same
  key when different from the row's own order.
- `output/worklist-per-class-census-r445end.csv` sha256
  `e687cb6b7e9962aa3d04808378d7cae183499e01b13bf52ef3c1fcb4cf1990a6`
  (789 data rows + header). Columns: `serving_class,rows,
  in_chain_r445end,rows_left,distinct_keys_left`.
- `output/worklist-structure-summary-r445end.json` sha256
  `2bb96355cf4bf9e7f70df7b595395bc00784b2b711095181fc0b1e1b772a47bc`.
- `reaudit/scripts/replay-structure-ninetysecond.py` sha256 see log;
  self-contained one-pass reproduction (python3, stdlib only).

## Reproduction (run from the repo root; ~4 min)

```
python3 research/experiments/n11-r445-end-worklist-structure-kit-ninety-second-host/reaudit/scripts/replay-structure-ninetysecond.py
```

The script copies every published input into a temp tree (all pins
asserted), rebuilds the chain ladder k20 head -> k314-end -> r434-end
-> r438-end -> r445-end byte-exactly, rebuilds the dependency graph
from first principles with a runtime clone of the published build
script (the ONLY deviation, asserted by an in-script diff: the
Board.canonical lru_cache capped at 200k entries, a pure function) or
uses the published graph bytes when present, reruns the published
55th-host refresh script unmodified in the temp tree, verifies all
four output pins, cross-checks the 89th/91st facts CSVs field by
field, regenerates this kit's four outputs and verifies their pins.

## Machine facts at r445-end (all derived on this host)

- Worklist: 63,758 rows, **59,962 distinct keys**; **3,597 keys serve
  2-3 rows** (3,398 x2, 199 x3).
- **512 rows already in-chain**: rows 1..445 in full (frontier 446) plus
  **67 rows beyond the frontier** closed silently by cross-class
  duplicates. Beyond-frontier closing lanes: w 7, k 58, r 2; verdicts
  17 WIN / 50 LOSS. The 65 beyond-frontier closures other than the
  known rows 451/489 are localized here for the first time (previously
  only the global 503-row count of the 89th host implied them).
- **Effective remaining work: 59,521 distinct unmeasured keys**
  (63,246 rows not in chain, of which 3,725 are duplicate rows skippable
  by duplicate-aware measurement; a 5.9% structural saving).
- Frontier: row 446 (class 5687, `1189513251579232512:128`, legal 94);
  class 5687 has 44 rows left, 2 of which are multi-row keys that
  close 2 later rows in classes 12643/16513.
- The 91st-host within-window duplicate (rows 580/628,
  `1189231845321998368:0`) is confirmed inside the full map.
- Cross-checks: 89th facts CSV (441-703) and 91st facts CSV (446-703)
  match the regenerated worklist on every field, 0 mismatches.
