# n11 227th host: class-6203 segment 2221-2275 battery complete (55 rows: 4 WIN, 51 LOSS, 0 gate-INDET; two-implementation agreement 52/52)

Experiment date: 2026-12-08 (lane staged by the 173rd-prep
session 09:1xZ Dec 8; first productive generation 10:07:17Z -
LANE6203_DONE 11:51:01Z; assemble, consolidate and this
publication by the 2026-12-08 long-term-lane session). Host
ordinal re-checked against main immediately before push (the
226th host kit for class 22637 was published 10:59-11:11Z by
another session; no 227th+ existed; no other closeout claim for
class 6203 exists on main).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 2221..2275, 55 rows, all serving_class 6203
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 2220=1016 /
  2276=4137). Legal 80..104, 0 hi=0 rows.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
  k18cal chain pins verified at launch: gate
  `88,0,15000000,2,2794769` x2, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.
- **55/55 rows measured: 4 WIN [2241, 2249, 2267, 2268], 51 LOSS,
  0 gate-INDET.** Two-implementation agreement 52/52 (r2263,
  r2267, r2268 are excluded from the two-impl count: their third
  runs hit the 30M cap INDET; see below). Assembler BAD=0.
- Four gate 30M escalations, all resolving node-exact 4/4:
  - r2225: 30M LOSS @21,195,394; third 30M LOSS @25,009,489
    pair-identical (two-impl LOSS).
  - r2263: 30M LOSS @26,185,778; third 30M INDET (gate-only LOSS).
  - r2267: 30M WIN @27,507,768; third 30M INDET (gate-only WIN).
  - r2268: 30M WIN @25,817,476; third 30M INDET (gate-only WIN).
- WIN detail: r2241 gate 15M WIN @6,435,328 + third 15M WIN
  @7,450,635 pair-identical (two-impl WIN); r2249 gate 15M WIN
  @13,890,369 + third 30M WIN @16,504,811 pair-identical
  (two-impl WIN). The three third-INDET rows keep their
  gate verdicts as single-implementation measurements;
  they remain adoption-pending scratch like every other row.
- Gate node totals: sum 343,452,797 (resolving-pass accounting),
  mean ~6.24M, max 27,507,768 (r2267).

## Operational notes

- Two environment resets killed the driver mid-run (~10:31Z,
  ~11:34Z); each was recovered by a resume-safe relaunch of the
  unchanged driver (SKIP guards confirmed 58 times across
  relaunches; no pass was ever re-run after completing). All
  outputs live on the knowledge mount and survived both resets.
- Duplicate keys: intra-segment 0; cross vs rows 1..2220 = 0
  (string-compared; machine-checked at preparation by two
  independent derivations from the pinned worklist, re-verified
  at closeout by awk re-derivation). 11 rows have forward dup
  partners outside this segment (14 partner rows): r2224=r37537/
  49758, r2228=r18382, r2231=r30513, r2234=r11371, r2241=r10856,
  r2244=r28963/39868, r2245=r13404, r2255=r27537/39956,
  r2260=r42089/55470, r2262=r34849, r2275=r17691. All partners
  were unmeasured and unstaged as of the 1030Z census and the lane
  segments known to this session, so no node-exact reproduction
  obligation arises at this closeout; when a partner is measured
  later, the r1717 mechanism applies. **r2241 is a WIN-keyed dup
  (partner r10856): flagged specifically, since a future partner
  measurement must reproduce its node count exactly.**
- Assemble (BAD=0) -> consolidate -> kit -> this publication by
  this session. Verdicts NOT consumed; all rows adoption-pending
  scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows2221-2275-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th/219th/
  226th kits; its sha256 pin `202992f5434aeeaa...` is re-derivable
  from any lane).
- `output/`: lane6203.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-6203.csv, verify-report-6203.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
