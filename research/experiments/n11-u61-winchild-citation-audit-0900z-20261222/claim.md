# claim (0900z): u61 cross-band winchild-citation audit -- 4 published WIN children serve 3 new@61 classes (26782 double-WIN, 7486, 9435); proposal: citation-closure, u61 projected open count 29 -> 26 with zero new computation

- The u61 band scan (0900z kit) lists 29 new@61 classes as viable battery
  targets; its winchild column tracks 1500z-era WIN children only (1 key,
  serving 8816 -> excluded_now precedent). This audit cross-references all
  **76 cross-band dual keys** against published measurement evidence on
  main (raw code-search path lists + exact fetched verdict rows published
  in the audit kit; aggregation deterministic via
  scripts/aggregate_crossband.py).
- Classification: **27 RAW_PUBLISHED** (24 exact verdict rows from closed
  kits + 3 raws-read from in-flight kits 6475/3717), **1
  SESSION_RECORD_ONLY** (313367; the 8825 battery ck1 re-measurement is
  node-exact vs the 1500z session record, LOSS(2)), **48 UNMEASURED**.
  One substring false positive caught and excluded (287045).
- **4 WIN(1) keys, all two-impl fresh-cold node-exact pair-identical @15M,
  published in closed kits:**
  - 826480 (26516 + **26782**): gate 10,217,969, third 12,108,319/6,309,465
    (n11-26516-battery-0750z-20261222; its closure records the double-WIN
    terminal).
  - 831029 (26776 + **26782**): gate 6,363,805, third 7,487,661/3,973,418
    (n11-25487-26776-battery-2010z-20261218).
  - 162791 (4364 + **7486**): gate 6,706,708, third 7,857,520/4,138,042
    (n11-4364-battery-0345z-20261221).
  - 323727 (9435 + 12914): gate 11,773,183, third 13,974,726/7,735,886
    (n11-12914-battery-0300z-20261219).
- **Proposal (adoption-pending scratch; adjudication is the chain owner's):**
  under the lane's STOP_AT_WIN convention a published WIN child closes
  every class it serves, so **26782** (two independent WIN children,
  cross-battery), **7486**, and **9435** are closable by citation; under
  the bandscan's own r6w projection semantics (8816 excluded_now
  precedent) the u61 projected open class count drops 29 -> 26 with zero
  new computation. The in-flight 8825 battery is unaffected (0 winchild
  key among its 61).
- **23 LOSS(2) verdicts banked** as pre-measured coverage for future
  batteries (12-50 min per key saved; per-class lists in the kit README).
- **Structural recommendation:** build a published-winchild registry from
  all costchild-verdict CSV rows with verdict=1 on main (~40-kit sweep) and
  have the extraction consume it, so citation-closable classes are excluded
  from viable ranking before batteries are staged.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: OPEN (proposal pending chain-owner adjudication; the 3
  citation-closures are not adjudicated verdicts)
