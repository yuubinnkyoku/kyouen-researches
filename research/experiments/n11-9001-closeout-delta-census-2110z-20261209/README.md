# n11 9001 closeout delta census kit (2110z, 2026-12-09)

Second-host, non-mount, row-level delta census of the class-9001
queue-drain stage (stage 2): the transition

- stage-1 1850Z post-state (raw gate 2241 / third 2108 / ledger-only 674
  / union 2915 / measured keys 2720 / row-secured 52 / key-secured 52 /
  closed dup groups 49)
  **to**
- stage-2 post-9001 state: **raw gate 2300 / third 2167 / ledger-only
  674 / union 2974 / measured keys 2775 / row-secured 53 / key-secured
  53 / closed dup groups 53**

from 32 sha-pinned public inputs (the same set as the 1955z kit) plus 7
newly published lane blobs (zero-transcription batch fetch from the
mount lane output directory; every sha256 pin machine-checked).
The census script (`scripts/delta_9001.py`, pure Python 3 stdlib,
deterministic, no network) runs 102 checks in mount-strong mode:
**BAD=0**; the published `drain_check.py` (1810z kit ADDENDUM 2,
pin 5fe0b1c3...) is executed as a subprocess and agrees
(9001 DRAIN_STAGE_COMPLETE). Two consecutive runs are byte-identical
(`verify/determinism-check.txt`). A third run without the mount
worklist (public-only mode) is also BAD=0 (86 checks;
`verify/public-only-run.log`).

## Result vs the pre-registered stage-2 expectations row

`queue-drain-expectations.csv` (1810z queue-drain kit, commit b1818757,
pre-registered BEFORE any stage-2 measurement): **12/12 columns equal**
(rows_total 59, rows_measured_before 0, new_raw_rows 59,
new_measured_keys 55, and the eight after-columns gate 2300 / third
2167 / ledger-only 674 / union 2974 / keys 2775 / row-sec 53 /
key-sec 53 / closed 53).

## Stage-2 key structure (all machine-checked)

- 59/59 rows measured (59 distinct START rows in the lane log; single
  marker per row). LANE9001_DONE 20:03:35Z present in the log.
- 59 distinct keys, intra-class dup 0; results CSV consistent with the
  raw markers 59/59; worklist segment keys == results CSV keys 59/59.
- 4 backward-dup obligations verified NODE-EXACT on both sides
  (gate done AND third done: verdict AND node count equal):
  r7666 = partner r1748 (class 6040), r7667 = r1709 (5535),
  r7673 = r1896 (14338), r7693 = r6407 (8583). Partners measured in the
  1445Z snapshot; their pins reproduce exactly.
  -> exactly these 4 groups close: closed dup groups 49 -> 53
  (each a two-member group, gate+third node-exact).
- 2 forward cross-pairs pinned but NOT consumed: r7679 = r7904
  (class 11779, not launched; queue order) and r7721 = r7788 (class
  11426, IN FLIGHT at kit time, launched 20:32Z by the mount session).
  r7788 must reproduce r7721 node-exactly when measured; obligations
  registered, no closure claimed.
- 53 non-dup keys are worklist singletons (no hidden dup partner
  anywhere in the full 63,758-row worklist; mount-strong check). New 55
  keys (53 + the 2 cross-pair keys) are disjoint from the baseline
  2,720 measured keys.
- r7695: gate `1 25869677 30000000` decisive WIN @30M (escalated);
  third INDEF @30M in-lane (`0 30000001 30000000 indef`, r2182/1016
  precedent form). The external third-60M battery (mount kit 4947f40b +
  third-party verification 51ebcc4d) resolved the third at 60M
  matching the gate verdict (WIN @30,847,534). That resolution is
  ADOPTION-PENDING and is NOT consumed by this census: the in-lane
  INDEF form marker is what counts as the raw third row here.
- k18cal: gate ok; third prefix `third,k18cal,5,88,88,2,3206199,1825665`
  == pinned (fields 1-8).

## Ledger semantics (machine-pinned this session)

'ledger-only 674' is a ROW count matched by row id / probe_order (the
ledger csv's first column), not by key: ledger rows whose probe_order
has no raw measurement at the baseline. 1445Z: 677; the 5746 closeout
measured exactly three ledger rows (r5442/r5443/r5445 anchors) ->
674. No 9001 row intersects any ledger row id or ledger key, so
ledger-only stays 674 (machine-checked; S3).

## Positioning vs the neighboring kits

- 1810z queue-drain kit (b1818757): pre-registered the stage-2
  expectations row and drain_check.py; consumed here, never re-derived.
  (Its stage-3/4 measured_keys_after columns carry an ERRATUM, coverage
  census 2100z b3666a6a: 2829/2882, not 2830/2885. The stage-2 row
  checked here is unaffected: 12/12.)
- 1850z / 1955z kits: stage-1 baseline chain (1955z re-derived the
  full stage-1 census from the same 32 public inputs; BAD=0).
- 2100z coverage census (b3666a6a, mount-side, 9th edition): the same
  post-9001 state machine-confirmed 8/8 and the same 4 backward-dup
  closures node-exact. This kit independently agrees on every headline
  (2300/2167/674/2974/2775/53/53/53) from public blobs only, with the
  public-only run needing no worklist at all.
- 2030z third-party kit (8ea185a6): pinned script-first verifier
  `verify_closeout_ranks35.sh` over the completed lane directory
  (588 PASS / 0 FAIL). This kit does not re-run that verifier; it
  census-checks the same lane from the published blob level.
- 2055z external battery kit (4947f40b + 51ebcc4d): r7695 third @60M.
  Disclosed, adoption-pending, not consumed.

## Inputs

The 32 public census inputs are the identical pin set of the 1955z kit
(pin table: `research/experiments/n11-1016-stage1-census-rederive-1955z-20261209/README.md`).
S0 re-verifies all 25 of them that the census parses (plus
`stage1_rederive.py`, whose published report is the stage-1 anchor).

Newly published lane blobs (this kit, `input/`; zero-transcription
batch fetch, sha256 machine-checked at S0):

| file | sha256 |
|---|---|
| `input/raw-done-9001.txt` | `021edbebf32e80ec4060727037e3a62326139de97b1feedf84916e548681069d` |
| `input/results-gate-9001.csv` | `4fc97acb0a730eb87ba73fc3433df4f87fdd745921f7f0aaac684b2a1d397614` |
| `input/worklist-9001-segment.csv` | `ca41f5cbc02affbc4cdcb901137e6a92e044319767ec0d8e37870363ff90b089` |
| `input/k18cal.gate.ok` | `dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22` |
| `input/k18cal.third.txt` | `5f845b7238e46d9888f65ed3c1240dcfce13711cb231152e32c54a3debc6b928` |
| `input/lane9001.log` | `fd5a1e832c6b333a076d85221291b259973b52881220b1e83de9395adda3443d` |
| `input/dup-partner-predictions-9001.txt` | `af4c51de5826ea9cd6a3ee3c88e6715f61bde540d044ec9d78924dd66ac1f4e7` |

Disclosed mount-only dependency: the full 63,758-row probe worklist
(pin `202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa`,
mount lane input, not a repo blob) enables the mount-strong checks
(worklist singletons 53/53, dup groups 3597, baseline measured keys
2720, ledger-only 674 row-id recomputation). Without it the script
still runs and is BAD=0, resting those claims on the pinned
predictions map completeness (preanalysis kit dec6716e + 1715z pins),
the same disclosure class as the 1955z kit.

## Reproduce

Assemble the 32 public inputs (1955z pin table) into an input
directory, plus the 7 lane blobs above into a lane directory, then:

    python3 scripts/delta_9001.py \
      --input <inputdir> --lane9001 <lanedir> \
      [--worklist <probe-worklist.csv>] \
      [--draincheck scripts/drain_check.py] \
      --output <outdir>

Expect exit 0 and a last line `DELTA9001_OK=102 DELTA9001_BAD=0`
(mount-strong; 86 without the worklist). Runtime seconds; no network.
`drain_check.py` additionally needs
`output/constructed-post9001-planner.csv` (written by the same run)
plus `queue-drain-expectations.csv` and the 1445Z planner in the
input dir. The published verify logs are the mount-strong runs
(run1 == run2 byte-identical) and the public-only run.

## Epistemic status

11x11 empty board: UNKNOWN. 19 roots, the two-stone root {60,27}, and
all closure classes: unresolved. No verdict is consumed anywhere in
this kit; WIN/LOSS adjudication is chain-owner only; every row remains
adoption-pending scratch; nodes are df-pn bookkeeping, not
game-theoretic depth. check.py / build.py not run (no repo checkout;
standing convention disclosure).
