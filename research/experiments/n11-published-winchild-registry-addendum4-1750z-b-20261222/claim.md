# claim (1750z-b): published-winchild registry addendum-4 - canonical merge of the dual addendum-3

- What: research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222
  publishes the canonical addendum-4 delta merging BOTH valid
  addendum-3 kits (1650z 8 rows + 1720z 2 rows = 10 rows, 0 overlapping
  (kid, kit_class) pairs, 0 duplicates vs the 2,054-row baseline), per
  the 1720z reconciliation numbering guidance.
- Machine-checked this session from the published files: post-state
  2,064 pair-unique rows / 2,019 unique kids / 94 WIN rows / 99 kits
  with a published verdict CSV (100 distinct kit names; 16831
  raws-derived only). build_addendum4.py asserts all of these and is
  2-run deterministic.
- In-flight sweep re-verified this session: 14 legacy kits (done counts
  unchanged vs the 1650z sweep, 0 stop-first-win markers) + 16831
  (4 done, incorporated) + 17180 (0 measured) + 23763 (0 measured).
  0 new raws-derived rows beyond the merged addendum-3 deltas.
- Inputs are byte-exact copies of the published sources (MANIFEST-sha256
  pins; CRLF preserved). Neither published addendum-3 is superseded or
  renumbered.
- Epistemic state: 11x11 empty board UNKNOWN (unchanged). All rows are
  adoption-pending scratch; verdicts NOT consumed; WIN/LOSS adjudication
  is the chain owner's alone. This claim does not adjudicate anything.
