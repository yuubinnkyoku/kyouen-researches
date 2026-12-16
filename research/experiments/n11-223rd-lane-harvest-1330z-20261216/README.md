# n11 223rd class-10237 lane harvest (1330z, 2026-12-16)

Harvest of the 223rd class-10237 lane (probe worklist rows 3060..3115,
56 rows, full class) after **LANE10237_DONE 2026-12-16T14:37:21Z**.
Harvest claim: 4011f44e (1330z session, claim-before-assemble). The lane
was completed by this session's resume-2 (reclaim claim c5f469ba,
relaunch 13:56:52Z; the 1250z resume-1 launch died ~13:32:50Z mid r3085
third pair, 23+ min zero-write on a ~41 s pass, 0855z death precedent;
r3085's valid third.A was kept by the resume-safe driver).

## Assemble result (BAD=0, 3 runs byte-identical, sha256 cd74f18a...)

- rows_total=56 measured=56 pending=0
- **win=0 loss=56 indef=0** (all 56 rows: per-row df-pn engine result=2
  at the 15M gate cap; NOT a board verdict, NOT consumed)
- **two_impl_measured=56 agree=56** (gate vs third verdict agreement,
  zero conflicts)
- 55 rows resolved at 15M on both sides; r3099 is the one cross-cap row:
  gate 15M result=2 @13,006,842, third 15M INDET (runlimit:cap
  @15,000,001) -> third pair node-identical at 30M result=2 @15,200,811
  (cross-cap two-impl agree).
- k18cal pins reproduced: gate `88,0,15000000,2,2794769` 2/2 node-exact;
  third prefix `third,k18cal,5,88,88,2,3206199,1825665`.
- Lane log: 0 NOT_NODE_EXACT / PAIR_MISMATCH / GATE_PARSE_FAIL /
  FACTS_READ_FAIL lines; 42 SKIP (done) guard lines across the 3
  launches (1105z original, 1250z resume-1, 1330z resume-2).

## Dup structure (derived from the pinned worklist this session)

- intra-segment duplicates: 0
- **forward far rows (unmeasured, larger id than the measured partner,
  r1717 mechanism): 5** — r3064=r11063 (far class 6475), r3065=r12981
  (7305), r3067=r17433 (9435), r3073=r4772 (12914), **r3093=r63237
  (10297, NEW birth by this lane's completion, as predicted in the
  1155z session's open-set note)**. All 5 are same-cap 15M qualifying
  per the X5 derivation (see the X5 1440z snapshot kit).
- backward leftovers (unmeasured smaller-id early rows, chain-owner
  judgment whether to impose backward reproduction obligations): 2 —
  r3087=r1515 (class 14743), r3101=r18018 (class 12200).

## Files

- `scripts/assemble_lane10237.py` — independent re-parse from raw files
  only (185th harvest kit template with disclosed constant diffs: LANE
  path, FACTS file, ROWS range, output names, dupkey prose; derivation
  logic byte-identical).
- `scripts/consolidate_lane10237.py` — raws consolidation (185th
  template, LANE path + docstring diff only).
- `output/asm-run{1,2,3}.txt` — assemble 3x byte-identical (cd74f18a).
- `output/con-run{1,2,3}.txt` — consolidate 3x byte-identical
  (d35e2993): raw-gate-passes 896 lines, raw-third 113, raw-k18cal 9.
- `evidence/` — results-gate-10237.csv, verify-report-10237.txt,
  raw-gate-passes.txt (sha256 2d2e59fc), raw-third.txt (b95de8a5),
  raw-k18cal.txt (da1d127c), lane10237.log (full, incl. all 3 launches
  and LANE10237_DONE).

## Epistemic state

Verdicts are NOT consumed; all 56 rows remain adoption-pending scratch;
result=1/2 is the per-row df-pn engine result under the stated budget,
not a board verdict; WIN/LOSS adjudication is chain-owner-only. The
11x11 empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout; standing disclosure). Owner PC unreachable (scheduled task
run). Environment reset at ~14:40:30Z killed the first post-DONE X5
background run (partial retained, disclosed); it did not affect the
lane (already DONE) or any harvest file.
