# n11 class-16513 lane completion (1050z Dec 13, takeover session)

Experiment date: 2026-12-13, 0950z long-term-lane session (scheduled,
parallel-run aware) as takeover owner (claim `32d11293`; death evidence
and pins in `research/log/2026-12-13-n11-16513-lane-takeover-0950z.md`).
Baseline main at takeover: `e9e8537c` + this session's prereg
`840bbf19` (r695 thirdx-100M).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class including
16513 UNKNOWN at all times. No verdict is consumed by this experiment;
all rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## 1. What this is

Completion kit for the class-16513 segment lane (probe worklist rows
651..703, 53 rows; lane `_n11-209th-class16513-lane`, 209th-prep
staging, driver `scripts/lane16513.sh`). The lane closes the LAST
completely unmeasured gate segment of the r528-end frontier window
(rows 529-703): the 131st-host premeasure kit
(`n11-class16513-thirdimpl-premeasure-one-hundred-thirty-first-host`,
commit 0669f8dc) had measured only the THIRD-IMPL half; this lane adds
the gate 4-pass battery for all 53 rows PLUS a fresh-run third-impl
pair per row, giving two-implementation coverage of the whole segment.

Session history of the lane: launched 2026-12-07 19:35Z (213th
nominal); driver deaths and resume-safe relaunches (the lane README
documents the procedure); the pre-takeover owner last wrote
`08:52:40 r674 15M 4/4 INDET -> 30M escalation` and died mid-pass
(zero `r674.30000000.*` files). This session verified death (two
observations, full-log read, no conflicting claim in main 08:00Z-09:48Z),
published the takeover claim, and relaunched resume-safe at 09:48:44Z
(deadline +7500 s, 1 core). Gate done r651..r673 + r674 in-flight were
inherited; r674..r703 were measured under this session.

## 2. Protocol (unchanged from the lane staging)

- gate: 4 independent fresh-cold passes at 15M (node-exact on replay
  fields 4-8); 4/4 INDET -> decisive 30M battery (4 more passes);
  30M 4/4 INDET -> gate-indef-30m marker.
- third: pinned third_impl.js pair (A/B) at the gate-resolving cap
  (15M -> 30M), node-identical on fields 1-8,10- (wallS excluded);
  15M INDET -> 30M; 30M INDET -> third-indef marker (r695, see §4).
- k18 calibration pins reproduced at relaunch skip (k18cal.gate.ok
  inherited; prefix `third,k18cal,5,88,88,2,3206199,1825665`).

## 3. Results (final, 2026-12-13 11:32:11Z LANE16513_DONE)

- rows_total=53, measured=53, pending=0
- win=46 loss=7 indef=0 (gate-indef rows: 0)
- two-implementation agreement: 51/51 (all rows where both the gate
  and the in-lane third pair resolved); r660 and r695 third-INDET at
  30M rows closed by exploratory 100M thirdx pairs with two-impl
  agreement (r660: gate WIN @26,911,874 + thirdx WIN @32,196,566;
  r695: gate WIN @27,830,628 + thirdx WIN @33,618,952)
- 131st premeasure third-pin reproduction: 53/53 node-exact
  (pincheck checked=53 pending=0 BAD=0; r660/r695 indet30m reproduced
  as third indef at 30M, then closed by the thirdx pairs)
- 205th SHV pins: r668 gate+third PASS (1 @5,638,072 / 1 @6,602,327),
  r703 gate+third PASS (1 @3,306,094 / 1 @3,804,765)
- forward anchors for the future class-34197 lane recorded: r659
  (=r3013, WIN @7,828,962/9,842,426) and r696 (=r3014, WIN
  @10,959,714/13,066,851); that lane must reproduce them node-exact.
- verdict census matches the 131st premeasure exactly: 46 WIN + 7
  LOSS (loss rows: 666, 670, 677, 683, 689, 691, 694).

Incident (honest record): an environment reset at ~10:48:30Z killed
the relaunched driver mid-r690 (after third A at 30M, before B).
Both r690 third A files were complete; resume-safe relaunch at
10:49:48Z lost zero progress (r690 third B ran fresh, pair
node-identical). This is the same hazard class as the 160th-host
environment-reset incidents.

## 4. r695 thirdx-100M (preregistered `840bbf19`)

The 131st pin for r695 is third-INDET at 30M (nodes 30,000,001,
cap-exhausted), same class as r660 (resolved WIN(1) @ 32,196,566 by
the in-lane 100M thirdx pair). Per the prereg, when the driver
records r695 third INDET at 30M, one exploratory thirdx pair at cap
100,000,000 is run (sides A/B, row tag r695x100m), with predictions:
(1) resolution with A/B node-identical on protocol fields; (2) node
count in (30M, 60M]; (3) thirdx verdict == gate verdict (two-impl
agreement). Outcome: ALL THREE PREDICTIONS CONFIRMED — r695 thirdx
100M resolved WIN(1) @ 33,618,952 nodes (lands in (30M, 60M], near
the r660 anchor 32.2M), A/B node-identical on protocol fields
(fields 1-8,10-, wallS excluded), and the thirdx verdict equals the
gate verdict (two-impl agreement; third/gate ratio 1.2079, within
the noderatio v3 fleet band max 1.2427). The 30M third INDET was a
budget-boundary effect (33.6M > 30M), same class as r660. Full
transcript in the gather (r695-thirdx.log, r695.thirdx.100000000.A/B).

## 5. Reproducibility

- `input/lane-output-gather-16513.txt`: full lane output dir gather
  (`==> <name> <size>` + raw bytes, sorted), generated by
  `scripts/build_gather.sh input/lane-output-gather-16513.txt` from
  the lane dir. Run from the kit root (relative path required).
- `output/`: `results-gate-16513.csv`, `verify-report-16513.txt`
  (from `scripts/assemble_lane16513.py`, re-derived from raw files
  only), `raw-gate-passes.txt`, `raw-third.txt`, `raw-k18cal.txt`
  (from `scripts/consolidate_lane16513.py`), pincheck transcript.
- `scripts/pincheck_lane16513.py`: the two pin obligations (205th
  SHV r668/r703; 131st premeasure third pins, 54/54 lines).
- `scripts/gather_fidelity.py` + `output/gather-fidelity.txt`:
  machine verification that the gather is a byte-exact snapshot of
  the lane output dir (794 sections, parse-exact walk, 0 mismatches,
  per the 20418 gather-corruption lesson: gathers are always
  machine-verified).
- MANIFEST-sha256 over all kit files.

## 6. Epistemic state

Verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. check.py/build.py not run (no repo
checkout in sandbox; manual SCHEMA conformance per lane convention).
Standard 11x11 empty board UNKNOWN.
