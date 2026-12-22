# claim (1500z): published-winchild registry addendum-2 - 12213 closure verdict CSV incorporated (57 rows, 0 dups), 45072 WIN verdict-CSV-backed, in-flight 14 -> 13, zero new computation

- Trigger: the 1450z addendum's stated re-aggregation condition fired -
  the class-12213 battery published its closure verdict CSV at 15:25Z
  (ckB 0f97bab7aa; 57 rows, 1 WIN 45072, 56 LOSS(2) two-impl, 0 mismatch;
  closure claim 22deafa8dc, session log 5551d7d415).
- This addendum-2 re-aggregates it read-only, zero new engine computation:
  1. 57 new registry rows from the 12213 verdict CSV (kit
     n11-12213-battery-0630z-20261221), 0 duplicates vs the 1,993-row
     union baseline (0900z registry 1,927 + 1450z addendum 66;
     kid+kit_class machine check).
  2. 45072 WIN row upgraded raws-derived -> verdict-CSV-backed. The 1500z
     winchildren xcheck kit (published this session, e35d3354 / b4feb4118e
     / e92719f103) additionally provides the second-host fresh-cold
     node-exact two-impl reproduction (gate 4x 6,085,603; third A/B
     7,042,124 / ttHits 3,900,816 / ttOv 2,850,107 clean). 45072 serves
     12213 only -> no new citation-closable class; 12213 projected
     excluded_now pending chain-owner adjudication.
  3. In-flight sweep re-verified (fetches this session): the 14
     previously-listed in-flight kits have unchanged done-marker counts
     (35/1/46/47/38/17/10/10/43/26/30/17/5/5) and 0 stop-first-win
     markers. In-flight 14 -> 13 with 12213's CSV published.
- Updated totals: verdict rows 1,993 -> **2,050**; WIN rows **88**
  (unchanged count; 45072 now CSV-backed); kits with verdict CSV 94 ->
  **95**; in-flight 14 -> **13**. u61/u62 citation-closable sets
  unchanged (u61: 26782, 7486, 9435 + own-battery closures 8825/6503/
  12213; u62: 31765, 26779, 29201, 12253).
- Determinism: build_addendum2.py rebuilds all outputs from input/ alone,
  byte-exact across 2 runs this session; inputs fetched byte-exact vs
  published pins (12213 CSV git blob 05e0a5dc..., base registry sha256
  dc0be814..., 1450z new-rows sha256 03988159...).
- Read-only planning ledger: verdicts NOT consumed, all rows
  adoption-pending scratch, WIN/LOSS adjudication is the chain owner's.
- **11x11 empty board: UNKNOWN (unchanged).**
- status: CLOSED (addendum-2 complete; next re-aggregation when further
  in-flight kits publish verdict CSVs)
