# n11 228th host: class-14743 segment 1506-1560 battery complete (55 rows: 5 WIN, 50 LOSS, 0 gate-INDET; two-implementation agreement 53/53)

Experiment date: 2026-12-08 (lane staged by the 169th-prep session;
first productive generation 2026-12-07; LANE14743_DONE 13:45:14Z;
assemble, consolidate and this publication by the 2026-12-08 12:46Z
long-term-lane session). Host ordinal re-checked against main
immediately before push (the 227th host kit for class 6203 was
published 12:00-12:18Z; no 228th+ existed; no other closeout claim
for class 14743 exists on main).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1506..1560, 55 rows, all serving_class 14743
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1505=11490 /
  1561=15453). Legal 78..104.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
  k18cal chain pins verified at every launch: gate
  `88,0,15000000,2,2794769` x2, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.
- **55/55 rows measured: 5 WIN [1509, 1512, 1538, 1544, 1557],
  50 LOSS, 0 gate-INDET.** Two-implementation agreement 53/53
  in-lane (r1538 and r1560 are excluded from the in-lane count:
  their third runs hit the 30M cap INDET; see below); with the
  60M battery, r1538 adds a 54th two-impl-agreed row (WIN @31,141,527
  @60M pair-identical), leaving r1560 as the only row pending a
  third-side budget escalation. Assembler BAD=0.
- Eight gate 30M escalations, all resolving node-exact 4/4:
  r1522 LOSS @20,625,791; r1538 WIN @26,350,731; r1539 LOSS
  @16,990,644; r1544 WIN @24,500,622; r1545 LOSS @15,399,457;
  r1548 LOSS @18,345,110; r1557 WIN @23,544,293; r1560 LOSS
  @26,474,150.
- WIN detail: r1509 gate 15M WIN @6,998,633 + third 15M WIN
  @8,183,734 pair-identical; r1512 gate 15M WIN @9,830,968 +
  third 15M WIN @11,631,366 pair-identical; r1544 gate 30M WIN
  @24,500,622 + third 30M WIN @29,682,952 pair-identical; r1557
  gate 30M WIN @23,544,293 + third 30M WIN @28,285,662
  pair-identical (all two-impl WIN). r1538 keeps its gate verdict
  as a single-implementation measurement pending the 60M third
  battery (below).
- Two third-only 30M escalations: r1506 third 30M LOSS
  @16,949,575; r1554 third 30M LOSS @17,590,668 (both
  pair-identical, two-impl LOSS with their 15M gates).
- **Two third-cap gaps (third-side budget insufficiency at 30M,
  NOT verdict conflicts): r1538 (gate 30M WIN @26,350,731 + third
  runlimit:cap 30,000,001) and r1560 (gate 30M LOSS @26,474,150 +
  third runlimit:cap).** Both are covered by the third-60M
  escalation battery pre-registered and launched by this session
  (commit 841f37fe, 13:49:47Z / 13:49:50Z; r1538+r1560+r1827,
  following the 221st-host r989/r1814/r2026 precedent). **r1538
  resolved within the battery before this publication: third A/B
  pair node-identical result=1 (WIN) @31,141,527 @60M, clean
  (13:52:16Z/13:53:49Z) - with the gate verdict this closes the
  r1538 corroboration gap with full two-implementation agreement
  across budgets.** r1560 was still in flight at publication time;
  the battery's raw transcripts will be published as their own kit
  by a future session. Both rows remain adoption-pending scratch.
- Gate node totals: sum 477,214,621 (resolving-pass accounting),
  max 26,474,150 (r1560).

## Operational notes

- This lane survived multiple driver deaths and environment resets
  across sessions (orphaned 01:48Z, reclaimed by the 07:30Z
  session 18ff78d0, reclaimed again by the 08:47Z session
  72aa5ed2, orphaned ~12:12Z, reclaimed by this session 1b27a46a
  at 12:46Z with pins 4/4 re-verified, relaunched resume-safe
  12:48:20Z; one environment reset of this session's own sandbox
  ~12:54Z killed the driver again mid r1554, relaunched 12:54:57Z,
  9th START generation). SKIP guards verified at every relaunch; no
  completed pass was ever re-run. All outputs live on the
  knowledge mount and survived every reset.
- **r1508 stale-GATE_FAIL incident (repaired by the 07:30Z
  session, disclosed):** a transient facts-read failure at 01:17:44Z
  left a 70-byte corrupt `GATE_FAIL "stone count mismatch:
  bits=0 declared=5"` file as third.A; the then-current driver's
  existence-only guard silently skipped the row. The 07:30Z session
  deleted the corrupt files, re-ran the A/B pair manually with the
  correct facts (lo=1152921504749453312, hi=33554434, legal=89):
  result=2 @2,858,836 pair-identical, third.done written, repair
  logged at 07:31:45Z. Lesson recorded then: future lane scripts
  should validate third.A content, not only existence.
- Duplicate keys: intra-segment 0; cross vs rows 1..1505 = 0
  (string-compared; machine-checked at preparation by two
  independent derivations from the pinned worklist, re-verified at
  this closeout by awk re-derivation). 6 rows have forward dup
  partners outside this segment: r1511=r17382, r1512=r13013,
  r1514=r18015, r1515=r3087, r1519=r47880, r1536=r49025
  (independently re-derived at this closeout). All partners were
  unmeasured as of the 1140Z census (classes 9435/7305/12200/
  10237/12545/13952 all measured_rows=0), so no node-exact
  reproduction obligation arises at this closeout; when a partner
  is measured later, the r1717 mechanism applies. **r1512 is a
  WIN-keyed dup (partner r13013, class 7305): flagged specifically,
  since a future partner measurement must reproduce its node count
  exactly (gate 15M WIN @9,830,968 + third 15M WIN @11,631,366).**
- Assemble (BAD=0) -> consolidate -> kit -> this publication by
  this session. Verdicts NOT consumed; all rows adoption-pending
  scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows1506-1560-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th/219th/
  226th/227th kits; its sha256 pin `202992f5434aeeaa...` is
  re-derivable from any lane).
- `output/`: lane14743.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-14743.csv, verify-report-14743.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
