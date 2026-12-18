# n11 next-bracket r6 worklist (1700z, 2026-12-18): the fail-closed measurement
worklist for the r6 head-annex projection's next bracket -- 22 still-unknown
viable classes (u56 band, head 5343@46), 1,201 distinct canonical S5 keys
verified unmeasured in EVERY r6 source (merged cache + update8 receipts +
1015z ledger + 1300z residual-5 + November chain head), with the 1500z 8816
WIN child flagged (it is an r6-unknown key; under r6w it excludes class 8816)
(long-lane)

## Epistemic state (read first)

- **11x11 empty board: UNKNOWN.** Nothing in this kit changes that.
- **Verdicts are NOT consumed.** This is a read-only planning computation:
  the S5 keys whose exact verdicts would shrink the ifadopted_r6 projection's
  next fail-closed bracket. No verdict is asserted or consumed.
- Every statement is a PROJECTION conditional on the chain owner adopting
  the listed sources (ledger + residual-5 + November chain head). The head
  annex decision is the chain owner's.
- check.py / build.py not run (no repo checkout; n11-lane convention).
  PC unreachable (scheduled task).

## What this is

The 1630z r6 head-annex re-projection kit moved the viable head to 5343@46
under ifadopted_r6. This kit extracts the actual measurement targets for
the whole u56 bracket under r6, in the same format as the 1300z r5
worklist addendum (`extract_next_bracket_r5.py`), extended with:

- the November chain head (k20) as a fifth r6 source (a key known in the
  head is NOT a target);
- the 1500z class-8816 WIN cost child as a flagged key
  (`is_1500z_winchild_key`): it is genuinely r6-unknown (absent from every
  r6 source), so it appears in the worklist -- but under r6w (winchild
  adopted) it is a known WIN that excludes class 8816. A battery that
  measures it should expect WIN(1) (the 1500z session measured it WIN at
  gate 6,846,580 / third 7,891,406, pair-identical at cap 15M);
- a per-class r6w projection column verified against the published
  class-delta CSV (A8: 0 mismatches; exactly one bracket class, 8816,
  contains the WIN child key).

## Headline numbers (all PROJECTIONS, adoption-pending)

- **22 bracket classes** (viable, status unknown under ifadopted_r6,
  unknown_now <= 56): 5343@46, 13342@50, 5473@51, 16957@51, 15601@54,
  8816@55, then 16 classes at 56 (3392, 6547, 9211, 11566, 11602, 17061,
  23426, 29046, 7948, 10814, 12914, 13080, 25487, 26776, 1924, 34217).
- **1,201 distinct unknown keys** (1,203 class-key pairs; 2 keys serve 2
  classes each: 1153484729438176257:0 serves 3392+6547,
  1161928703862767616:65536 serves 25487+26776 -- measure these first).
- mean legal 93.9 (max 105) -- the u56 bracket is ~92-legal-class territory,
  consistent with the 1300z r5 bracket reading (mean 91.6).
- **Queue delta vs the 1600z r5-based reading (new fact)**: 34911 and 30131
  are NOT in the r6 bracket -- under head adoption they are no longer
  group-best (their groups are served by cheaper classes), even though both
  remain unknown (34911@53, 30131@54). The r6 fail-closed queue is
  5343 -> 13342 -> 5473/16957 -> 15601 -> (8816 under r6 only; excluded
  under r6w) -> the 56-band.
- The winchild key sits at priority 1127 (serves 8816 only): measuring the
  bracket top (5343's 46 keys) does not touch it.

## Integrity checks (11/11 PASS, `output/audit-log.txt`, deterministic)

- A0: 10 pinned inputs sha-verified (the 7 r5-worklist pins + head cache +
  winchild CSV + the published r6 viable ranking and class-delta CSVs).
- A1/A2/A10: graph counts (34,949 / 962,525), merged cache 5,857 rows,
  head 6,928 rows = 234 WIN + 6,694 LOSS.
- A11: the winchild key is unknown in every r6 source (cache / receipts /
  ledger / head), verdict WIN(1), in-universe at its recorded index.
- A3/A4: the 22 bracket classes re-derived from graph + sources; every
  class's unknown count equals the published viable-r6 claim (22/22).
- A5: all 1,201 keys genuinely unmeasured in the combined r6 source,
  canonical-safe, in-universe at the recorded s5_index, non-quarantined.
- A6: Board child attribution -- every key-class pair (1,203) is a legal
  S5 child of the class it serves (Board regeneration, 0 misses).
- A7: computed legal of the winchild key = 88 = the 1500z published value.
- A8: per-class r6w projection (excluded_now iff the class contains the
  winchild key) matches the published class-delta CSV exactly (only 8816).
- Determinism: two complete runs byte-identical (4/4 output files).

## Files

- `scripts/extract_next_bracket_r6.py` -- the extraction (adapted from the
  published 1300z `extract_next_bracket_r5.py`; additive changes: head
  ingestion, winchild flag + A7/A8 audits, per-class summary).
- `output/next-bracket-children-r6-u56.csv` -- 1,201 ranked keys
  (priority = serves_count desc, then key ascending).
- `output/per-class-summary-r6-u56.csv` -- the 22 bracket classes with r6 /
  r6w projections.
- `output/next-bracket-summary-r6-u56.json` -- headline numbers + pins.
- `output/audit-log.txt` -- 11/11 PASS.

## Reproduce

```sh
# stage the 10 pinned inputs at their repo paths (all on main), then:
python3 scripts/extract_next_bracket_r6.py 56
```

Single run ~2 s after staging (graph load + Board caches dominate).
