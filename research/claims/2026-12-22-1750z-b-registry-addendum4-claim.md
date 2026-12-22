# claim (1750z-b): published-winchild registry addendum-4 - canonical merge of the dual addendum-3

- research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222
  publishes the canonical addendum-4 delta merging BOTH valid
  addendum-3 kits (1650z 8 rows, commit 227a657ac5 + 1720z 2 rows,
  commit f4d7ab6710 = 10 rows, 0 overlapping (kid, kit_class) pairs,
  0 duplicates vs the 2,054-row baseline), per the 1720z
  reconciliation numbering guidance
  (research/log/2026-12-22-registry-addendum3-dual-publication-reconciliation-1720z.md).
  Neither published addendum-3 is superseded or renumbered.
- Machine-checked post-state (build_addendum4.py asserts, 2-run
  deterministic): 2,064 pair-unique rows / 2,019 unique kids / 94 WIN
  rows (all adoption-pending scratch) / 99 kits with a published
  verdict CSV (100 distinct kit names; 16831 raws-derived only).
- In-flight sweep re-verified this session via directory listings:
  14 legacy kits unchanged (0 stop-first-win), 16831 4 done
  (incorporated), 17180 0 measured, 23763 0 measured. 0 new
  raws-derived rows beyond the merged addendum-3 deltas.
- Inputs byte-exact (MANIFEST-sha256 pins; CRLF preserved,
  fetch->push memory-direct, sha256 pre-push verified).
- Epistemic state: 11x11 empty board UNKNOWN (unchanged). Verdicts
  NOT consumed. WIN/LOSS adjudication is the chain owner's alone.
  This claim does not adjudicate anything.
