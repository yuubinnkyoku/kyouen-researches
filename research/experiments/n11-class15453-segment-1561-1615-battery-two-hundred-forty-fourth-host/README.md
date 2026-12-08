# n11 244th host: class-15453 segment 1561-1615 battery complete (55 rows: 19 WIN, 36 LOSS, 0 unresolved; two-implementation agreement on every row)

Experiment date: 2026-12-08 (lane 07:38Z - 22:11Z; assemble,
consolidate and this publication by the 2026-12-08 long-term-lane
session). Host ordinal re-checked against main immediately before
push (243rd = class-34912 closeout, this session, 22:08Z; 244th
checked free at push time).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are UNKNOWN
at all times. No verdict is consumed by this experiment; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1561..1615, 55 rows, all serving_class 15453
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1560=14743 /
  1616=16008). Class-planner (2100Z census): class 15453 = exactly
  these 55 rows / 55 keys.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery. Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
- **55/55 rows measured, 0 unresolved: 19 WIN, 36 LOSS.**
  In-lane: 18 WIN / 36 LOSS / 1 INDET (r1572, gate-indef-30m) plus
  one third-INDET row (r1564); both resolved by published external
  two-impl kits (below). In-lane two-impl agreement 53/53 where both
  implementations were decisive in-lane. Assembler BAD=0.
- 11 rows escalated to a 30M gate battery: r1564, r1571, r1572,
  r1585, r1590, r1593, r1594, r1596, r1597, r1604, r1606 (all 30M
  4/4 node-exact; r1572 remained INDET @30M -> external 100M
  battery).
- k18 calibration: gate 2 passes `88,0,15000000,2,2794769` node-exact;
  third prefix `third,k18cal,5,88,88,2,3206199,1825665` (raw-k18cal.txt).

## External resolutions (both published two-impl kits, cited not re-run)

- **r1572** (key 1153202979583557896:16777216, legal 94): the
  segment's only gate-INDET row @30M. Resolved **WIN(1)** by the
  242nd host kit 4fdaf7cf (r1572 indef-100M battery: gate 4/4
  node-exact WIN(1) @32,567,492 @100M + third A/B pair
  node-identical WIN(1) @38,920,541 @100M; verify V1-V7 ALL PASS).
  Verbatim raw copies in `output/r1572-100m-battery/` (14 files,
  sha-pinned in MANIFEST, byte-identical to the 242nd kit's pins).
- **r1564** (key 5764888998010945792:16777216, legal 93):
  gate-decisive WIN(1) @26,023,001 @30M (4/4 node-exact) but the
  pinned third_impl.js exhausted its 30M cap (runlimit:cap,
  30,000,001 nodes A-side; B skipped per lane protocol on
  deterministic runlimit). Resolved by the **234th host kit**
  50e457ef (r1564 third-60M battery: A/B pair node-identical
  **WIN(1) @31,268,647** @60M, clean; cap-asymmetry pair vs the
  30M gate, verdict-only comparison per the ledger-v2 pair rule;
  independently re-parsed by the second-host commit 5787b680 ALL
  PASS). Verbatim raw copies in `output/r1564-60m-battery/`
  (5 files, sha-pinned).

Counting both external resolutions: **19 WIN / 36 LOSS / 0
unresolved across all 55 rows.**

## Cross-segment duplicate keys: 0 closed, 11 forward predictions

Intra-segment 0; cross vs rows 1..1560 = 0 (string-compared;
machine-checked at preparation 2026-12-07 by two independent
derivations and re-derived here from the pinned worklist). Forward
vs later rows: 11 groups, ALL partners unmeasured at publication
time (none of their serving classes has a measured segment):

- r1568 = r9147 (class-34767), r1578 = r22674 (34812),
  r1584 = r17006 (34138), r1591 = r19965 (30026),
  r1592 = r35229 (15402), r1600 = r48688 (15446),
  r1608 = r22801 (34849), r1611 = r22737 (34848),
  r1613 = r9030 (34306), r1614 = r20217 (30541),
  r1615 = r15030 (16609).

Each is a FORWARD PREDICTION from this segment's first
measurement; cross-check when those classes' rows are measured.
No closed dup group involves this segment (2100Z census
closed-groups re-check: 0 members).

## Class-15453 closeout status

With this kit, all 55 rows / 55 keys of class 15453 are measured
(19 WIN / 36 LOSS / 0 unresolved, two-impl on every row incl. the
two external kits). Class 15453 therefore becomes a **row-secured
class candidate** (after 25835, 16008 at the 2100Z census and 34912
at the 243rd kit tonight); machine confirmation belongs to the
next coverage census. Verdicts NOT consumed; every row remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.

## Lane operational history (honest record)

- Staged by the 170th-prep session; first driver generation
  07:38:55Z Dec 8.
- 19 driver generations (07:38:55, 08:44:35, 09:52:50, 10:11:57,
  11:31:40, 12:54:50, 13:34:44, 14:07:58, 16:27:07, 16:35:54,
  16:39:31, 18:11:56, 18:15:58, 19:13:43, 19:48:45, 21:00:13,
  21:05:36, 21:13:09, 21:24:50), all deaths caused by inter-session
  environment-reset waves; every relaunch was resume-safe (SKIP
  guard on .done/.third.done; 668 SKIP lines total). No
  duplicate-driver incident. Pins re-verified at each relaunch:
  bin 36542394eb3f7ab0..., third 08ea958ff59c3234....
- r1604's 30M gate battery was interrupted twice by driver deaths
  (escalation log lines 17:29:03, 18:12:05, 18:16:07) and re-run
  fresh-cold; the final 4 passes are node-exact
  `96,0,30000000,2,25294641` - determinism across the restarts.
- Claim lineage tonight: 18:11Z reclaim a05a0d40 (rank-3 orphan),
  20:59Z reclaim x4 11a6e947 (this session, pre-check published
  BEFORE relaunch). The final generation (21:24:50Z) completed the
  queue: LANE15453_DONE 22:11:40Z. Assemble (BAD=0, 55/55 measured)
  -> consolidate -> gather -> kit -> publish performed by this
  session immediately after.
- Audit note: this session also pushed an r1564 third-60M battery
  pre-registration (7f2633bc, 22:17Z) without knowing the 234th
  kit already existed (context-compaction loss); the relaunch
  SKIPped both sides (resume-safe, no re-run, outputs untouched).
  The prereg stands as a redundant record; the 234th kit remains
  the resolution of record.

## Kit contents

- `README.md`, `queue.txt` (55 rows), `MANIFEST-sha256` (all kit
  files pinned; the manifest itself excluded).
- `input/`: k18.input.csv (fleet pin 40a6aa78...) + 55 per-row input
  CSVs + rows1561-1615-facts.txt (facts-vs-input 55/55 field-exact
  re-verified at kit assembly). The 3.6MB probe worklist is NOT
  included (same convention as prior lane kits).
- `output/`: lane15453.log, raw-gate-passes.txt (3 parts,
  LINE-ALIGNED split: part1of3 = lines 1-352, part2of3 = 353-704,
  part3of3 = 705-1056; direct concatenation reconstructs the
  original byte-exact, cmp-verified at assembly), raw-k18cal.txt,
  raw-third.txt, results-gate-15453.csv, verify-report-15453.txt,
  r1572-100m-battery/ (verbatim 242nd-kit raws), r1564-60m-battery/
  (verbatim 234th-kit raws).
- `scripts/`: lane driver (lane15453.sh), assembler
  (assemble_lane15453.py), consolidator (consolidate_lane15453.py),
  raw gatherer (gather_raw_15453.py), MANIFEST generator
  (gen_manifest.py; all sha-pinned in MANIFEST-sha256).

check.py / build.py were not run in this session (the repo was not
fully fetched; convention disclosure as in prior lane kits). No
knowledge item was created or changed by the kit itself; the
session log records the operational facts. User's computer
unreachable (scheduled task run).
