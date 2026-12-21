# n11 229th host: class-11641 segment 1781-1835 battery complete (55 rows: 20 WIN, 34 LOSS, 1 gate-INDET; two-implementation agreement 55/55 across budgets)

Experiment date: 2026-12-08 (lane staged by the 174th-prep session
Dec 7; first productive generation 2026-12-07 15:13Z; queue complete
13:51:25Z; assemble, consolidate and this publication by the
2026-12-08 12:46Z long-term-lane session). Host ordinal re-checked
against main immediately before push (the 228th host kit for class
14743 was published by this session 13:52-14:00Z; no 229th+
existed; no other closeout claim for class 11641 exists on main).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1781..1835, 55 rows, all serving_class 11641
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1780=6040 /
  1836=14295). Legal 82..100.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
  k18cal chain pins verified at every launch: gate
  `88,0,15000000,2,2794769` x2, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.
- **55/55 rows measured: 20 WIN [1783, 1785, 1787, 1788, 1792,
  1794, 1795, 1802, 1807, 1809, 1812, 1813, 1814, 1818, 1823,
  1825, 1826, 1827, 1828, 1834], 34 LOSS, 1 gate-INDET [1816].
  Assembler BAD=0.**
- **Two-implementation agreement 55/55 across budgets: 52/52
  in-lane, plus r1814 (third @60M, 221st kit 9a700df3), r1816
  (gate+third @100M, 221st kit e28de25b) and r1827 (third @60M,
  this session's battery, below). Zero unresolved rows, zero open
  gaps for this segment.**
- Thirteen gate 30M escalations, all resolving node-exact 4/4:
  r1792 WIN @17,482,321; r1803 LOSS @16,313,267; r1808 LOSS
  @22,595,283; r1813 WIN @20,836,472; r1814 WIN @27,612,566;
  r1816 INDET @30M (see below); r1818 WIN @15,196,130; r1824 LOSS
  @16,163,671; r1825 WIN @23,864,779; r1827 WIN @27,491,322;
  r1828 WIN @19,424,864; r1830 LOSS @17,234,299; r1835 LOSS
  @18,392,002.
- Seven third-only 30M escalations (gate decisive @15M, third
  needed 30M): r1781 LOSS @15,130,918; r1795 WIN @15,340,077;
  r1801 LOSS @15,500,747; r1809 WIN @16,127,765; r1821 LOSS
  @17,307,558; r1823 WIN @17,458,650; r1829 LOSS @17,918,181
  (all pair-identical).
- WIN detail (all two-impl WIN unless noted): r1783 gate 15M
  @2,505,443 + third @2,888,998; r1785 gate 15M @10,347,665 +
  third @12,257,344; r1787 gate 15M @11,598,999 + third
  @13,796,540; r1788 gate 15M @5,835,808 + third @6,831,329;
  r1792 gate 30M @17,482,321 + third @20,473,482; r1794 gate 15M
  @7,581,118 + third @8,965,421; r1795 gate 15M @12,742,000 +
  third 30M @15,340,077; r1802 gate 15M @8,373,900 + third
  @9,812,751; r1807 gate 15M @4,661,922 + third @5,423,291;
  r1809 gate 15M @13,464,242 + third 30M @16,127,765; r1812 gate
  15M @10,389,007 + third @12,194,397; r1813 gate 30M
  @20,836,472 + third @24,805,963; r1814 gate 30M @27,612,566 +
  third 60M @33,084,666 (221st kit); r1818 gate 30M @15,196,130 +
  third @18,007,370; r1823 gate 15M @14,830,711 + third 30M
  @17,458,650; r1825 gate 30M @23,864,779 + third @28,246,473;
  r1826 gate 15M @7,430,584 + third @8,699,111; r1827 gate 30M
  @27,491,322 + third 60M @33,228,144 (this session's battery);
  r1828 gate 30M @19,424,864 + third @23,587,194; r1834 gate 15M
  @4,562,567 + third @5,255,205.
- **r1816 (the segment's only gate-INDET row at 30M) was resolved
  by the 221st 100M kit (e28de25b): gate 4/4 node-exact
  `99,0,100000000,1,33667673` (WIN @33,667,673 @100M) + third A/B
  pair node-identical result=1 @40,052,920, clean.** With the
  published 30M gate record (INDET @30M) and the 100M resolution,
  r1816 carries two-implementation agreement at the 100M budget.
- **r1827 third-cap gap closed by this session's third-60M
  battery** (pre-registered 841f37fe, launched 13:49:50Z, complete
  14:02:15Z; raw transcripts to be published as the 230th host
  kit): third A/B pair node-identical result=1 (WIN) @33,228,144
  @60M, clean - with the gate WIN @27,491,322 this completes
  r1827's two-implementation agreement. The same battery also
  closed the 14743 lane's r1538 (WIN @31,141,527 @60M) and r1560
  (LOSS @31,649,011 @60M) gaps.
- Gate node totals: sum 609,190,851 (resolving-pass accounting;
  the in-lane INDET r1816 counted at its 30M cap), max decisive
  27,491,322 (r1827).

## Operational notes

- **Completion-banner stale token (disclosed, cosmetic):** the
  lane driver's final log line reads `LANE6040_DONE (queue
  complete)` (13:51:25Z) instead of LANE11641_DONE - a leftover
  from the lane6040.sh sed transplant that the staging stale-token
  sweep missed. The queue-complete semantics are what matter; the
  assembler independently confirms 55/55 measured, BAD=0. Future
  grep-based completion checks for this lane must grep for the
  queue-complete line, not LANE11641_DONE. The same stale token
  exists in the published scripts/lane11641.sh (line 128).
- **r1818 GATE_PARSE_FAIL (01:18:58Z, transient):** an environment
  reset killed the gate battery mid-pass, leaving a partial parse;
  a later generation re-ran the remaining passes via the
  replay_done SKIP guard and completed the row decisively (gate
  WIN @15,196,130 @30M + third WIN @18,007,370).
- This lane survived many driver deaths and environment resets
  across sessions (26 START generations before this session;
  orphaned ~12:44Z after r1828's third.A completed with the B side
  never started, reclaimed by this session 4bba3cc2 at 13:00Z with
  pins 4/4 re-verified, relaunched resume-safe 12:59:04Z, 27th
  generation; the B side then ran clean and the remaining rows
  r1829-r1835 completed without further incident). SKIP guards
  verified at every relaunch; no completed pass was ever re-run.
  All outputs live on the knowledge mount and survived every
  reset.
- Duplicate keys: intra-segment 0; cross vs rows 1..1780 = 0
  (string-compared; machine-checked at preparation by two
  independent derivations from the pinned worklist, re-verified at
  this closeout by awk re-derivation). 9 rows have forward dup
  partners outside this segment: r1785=r10896, r1787=r11142,
  r1788=r13336, r1793=r14400, r1796=r63269, r1797=r49556,
  r1807=r11366, r1810=r44499, r1834=r11440 (independently
  re-derived at this closeout). All partners were unmeasured as of
  the 1140Z census (classes 5897/8861/8394/14204/10297/10355/
  11247/11399/13880 all measured_rows=0), so no node-exact
  reproduction obligation arises at this closeout; when a partner
  is measured later, the r1717 mechanism applies. **Five of these
  are WIN-keyed dups (r1785/r1787/r1788/r1807/r1834): flagged
  specifically, since future partner measurements must reproduce
  their node counts exactly.**
- Assemble (BAD=0) -> consolidate -> kit -> this publication by
  this session. Verdicts NOT consumed; all rows adoption-pending
  scratch.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv + 55 per-row input CSVs +
  rows1781-1835-facts.txt (staging facts). The 3.6MB probe worklist
  is NOT included (same convention as the 213th/217th/218th/219th/
  226th/227th/228th kits; its sha256 pin `202992f5434aeeaa...` is
  re-derivable from any lane).
- `output/`: lane11641.log, raw-gate-passes.txt (2 parts, midpoint
  byte split, direct concatenation reconstructs; per the 213th-kit
  64KB-truncation lesson), raw-k18cal.txt, raw-third.txt,
  results-gate-11641.csv, verify-report-11641.txt.
- `scripts/`: lane driver, assembler, consolidator, MANIFEST
  generator (all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts.
