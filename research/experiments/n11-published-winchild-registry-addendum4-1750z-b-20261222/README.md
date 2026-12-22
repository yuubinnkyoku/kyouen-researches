# n11 published-winchild registry addendum-4 (canonical merge of the dual addendum-3)

- Session: 1750z-b long-term lane, 2026-12-22 (self-label 1750z-b: the
  parallel 1750z instance staked the 23763 battery at 17:47:50Z).
- Purpose: two parallel sessions each derived "next addendum number = 3"
  from the same published state and published different addendum-3 kits
  five minutes apart (1650z: 8 rows, commit 227a657ac5, 17:39:12Z;
  1720z: 2 rows, commit f4d7ab6710, 17:44:16Z). Per the 1720z
  reconciliation
  (research/log/2026-12-22-registry-addendum3-dual-publication-reconciliation-1720z.md),
  the next addendum must be numbered **addendum-4** and must merge BOTH
  addendum-3 kits. This kit is that canonical merge. Neither published
  addendum-3 is superseded or renumbered (AGENTS.md: published items are
  first-source records).
- Baseline: 2,054 pair-unique rows (0900z registry 1,927 + 1450z addendum
  66 + addendum2 57 + 16246 closure 4).
- New rows (output/new-verdict-rows-addendum4.csv): **10 rows** =
  1650z addendum-3 8 rows (14568 closure 2: WIN 392668 / LOSS 474840;
  17004 closure 2: WIN 561903 / LOSS 561868; 16831 in-flight
  raws-derived 4: 559751/495097/533570/507216 all LOSS(2))
  + 1720z addendum-3 2 rows (17044 closure 2: WIN 556350 / LOSS 495295).
  0 overlapping (kid, kit_class) pairs between the two deltas;
  0 duplicates vs the baseline (machine-checked).
- Post-state: **2,064 pair-unique rows / 2,019 unique kids / 94 WIN
  rows** (all adoption-pending scratch, verdicts NOT consumed)
  / 100 distinct kit names of which **99 with a published verdict CSV**
  (16831 is raws-derived only). All four reconciliation numbers
  reproduced machine-checked this session from the published files.
- In-flight at build time: 16831 (4 done keys, incorporated via the
  1650z addendum-3), 17180 (staked 17:43:26Z, 0 measured keys),
  23763 (staked 17:47:50Z, 0 measured keys). The 14 legacy in-flight
  kits were re-verified this session via directory listings: done
  counts unchanged vs the 1650z addendum-3 sweep, 0 stop-first-win
  markers (output/inflight-kit-sweep-addendum4.csv).
- Reproduce: `python3 scripts/build_addendum4.py` (stdlib only,
  2-run deterministic, asserts baseline 2,054 / delta 10 / union
  2,064 / kids 2,019 / WIN 94 / CSV kits 99; exits non-zero on any
  mismatch). Inputs are byte-exact copies of the published sources
  (see MANIFEST-sha256).
- Epistemic state: **11x11 empty board UNKNOWN (unchanged). Verdicts
  NOT consumed.** WIN/LOSS adjudication is the chain owner's alone.
