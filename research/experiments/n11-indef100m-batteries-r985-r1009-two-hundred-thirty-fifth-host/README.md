# n11 r985 + r1009 indef-100M pinned batteries - RESULT (class-25835, both gate-indef-30m rows) - 235th host kit

The class-25835 lane (`_n11-156th-class25835-lane/`, probe-worklist rows
969-1021, 53 rows, closeout-queue rank 1) had exactly two gate-INDET-30m
rows: r985 (key 1152921504606983168:8, legal=91) and r1009
(key 1161928703861723136:8, legal=92). Both rows are resolved by this
kit: **INDET -> WIN(1) at cap 100M, by two independent
implementations, on both rows.**

## Results (BATTERY100M_ALL_COMPLETE 16:39:08Z / 16:37:15Z, 2026-12-08)

### r985 (first gate-indef-30m row)

- Gate (primary impl, host_bin 36542394eb3f7ab0...): 4/4 fresh-cold
  passes at budget 100,000,000, node-exact on replay fields 4-8:
  `91,0,100000000,1,33210132` (legal=91, is_or=0, budget=1e8,
  result=1, nodes=33,210,132).
- Third impl (third_impl.js, sha256 08ea958ff59c3234...): A/B pair
  node-identical on fields 1-8,10- (wallS excluded): result=1,
  nodes=39,762,602, second=20,271,822, cap=100M, key
  1152921504606983168:8, legal=91, quads=95670,
  ttOverwrites=35,568,298, memoPower=22, clean.
- Cross-implementation: same verdict result=1 (lane-corpus semantics
  1=WIN, 2=LOSS, the same code the k18 pin carries).
- **Node-exact cross-run reproduction**: the lane's EXPLORATORY 100M
  run (2026-12-07 05:21-05:50Z, run by a session generation that never
  published it; gate pp1-4 + `r985.thirdx.100000000.A/B` in the lane
  output) gives the identical gate signature
  `91,0,100000000,1,33210132` and the identical third triple
  (result=1, nodes=39,762,602, second=20,271,822). Two independent
  runs, different hosts and sessions, agree at node granularity.
  This cleanly resolves the preverify bc65310c "r985 BAD" disclosure
  (lane `.done` protocol marker `indef` vs exploratory transcript
  result=1): the pinned battery confirms WIN(1) node-exact, no
  conflict. The lane `.done` markers are protocol state and are NOT
  modified by this kit.

### r1009 (second gate-indef-30m row)

- Gate: 4/4 fresh-cold passes at 100M, node-exact on fields 4-8:
  `92,0,100000000,1,31555497` (legal=92, result=1, nodes=31,555,497).
- Third impl: A/B pair node-identical on fields 1-8,10-: result=1,
  nodes=37,256,800, second=19,307,762, cap=100M, key
  1161928703861723136:8, legal=92, quads=95670,
  ttOverwrites=33,062,496, memoPower=22, clean.
- Cross-implementation: same verdict result=1. This is the FIRST
  100M resolution for r1009 (no exploratory run existed; the lane
  shows gate 15M/30M INDET and third INDET at 30M, runlimit:cap).

### k18 calibration (both batteries, before the row)

Gate 2/2 node-exact `88,0,15000000,2,2794769` + third prefix
`third,k18cal,5,88,88,2,3206199,1825655` (k18cal.gate.ok) - the
fleet pins, byte-identical expectations to the 232nd kit (r3005).

## Provenance and honest disclosures

- **Staging**: the r985 battery was staged by the 13:45Z session
  (script header; no dedicated in-repo pre-registration commit). The
  r1009 skeleton (bin/input/third, identical pins) was pre-staged at
  15:01Z; the 15:15Z session completed
  `scripts/battery100m_r1009.sh` and disclosed the staging in its
  session log (5740b779, 15:47Z, "to be launched after the 25835 lane
  completes").
- **Launch and the missing pre-registration**: both batteries were
  launched 15:48:44/45Z (pids 1289/1288), killed by an environment
  reset, and relaunched 15:52:10Z (pids 196/195; both START banners
  are preserved in the published logs). The launches were disclosed
  in-repo only post-hoc, inside the 25835 reclaim claim 9cb2f16e
  (16:04Z, "both with pinned 100M batteries now running"). **No
  dedicated pre-registration commit BEFORE launch exists** - a
  protocol deviation from the r3005 precedent (58cb5a62), disclosed
  here rather than hidden. The batteries' input keys/caps/legals are
  pinned by the staging scripts and match the worklist rows
  (verified by the kit verifier V4/V5), so the deviation does not
  weaken the evidence.
- **Generation split inside each battery**: the FIRST generation
  (pids 1289/1288) completed the k18cal chain (15:50:36/43Z) and
  died before any row output; the SECOND generation (pids 196/195)
  skipped k18cal (gate.ok present) and produced all row outputs
  (gate 15:52-16:17/16:14, third pair to 16:39/16:37). The k18cal
  published files are therefore first-generation, the row outputs
  second-generation; both generations used the same pinned bin/third
  (sha recorded in each START banner line, identical).
- **Recovery publication**: the execution host (the 15:15Z session
  sandbox) died after BOTH `BATTERY100M_ALL_COMPLETE` banners without
  publishing a kit. This session (~17:15Z, a different sandbox)
  recovered the completed outputs from the persistent knowledge
  mount, verified them with a from-scratch verifier
  (`scripts/verify-indef100m-235th.py`, 44/44 PASS, published here),
  and publishes them. **This session re-ran NO search pass**; every
  published byte was produced by the recovered batteries. 194th-kit
  recovery precedent.
- **Load environment**: the batteries ran in the same sandbox as the
  16008 + 34912 lane drivers and (from 16:06Z) the 25835 relaunch - 5
  CPU-bound processes, all nice -n 19 (disclosed in the 16:06Z
  claim). Wall times are load-inflated and excluded from all
  exactness checks.
- **stderr captures**: all 12 `.err` files (k18cal pp1/pp2 + row
  pp1-4, both batteries) are 0 bytes; not published as files.
- **Byte-identical pass pair**: `k18cal-r1009.pp1.out` and
  `k18cal-r1009.pp2.out` are byte-identical (sha256 1231d890...),
  including the integer wall_s=25 field. They were separate
  sequential invocations inside the logged window 15:48:45 ->
  15:50:36Z; node-exactness is checked on fields 4-8, which exclude
  wall_s. Identical integer wall time is a load coincidence at the
  25-second granularity, disclosed here rather than hidden (r3005
  kit precedent for the same phenomenon).
- **File naming**: the two batteries staged separate dirs with
  colliding names (`battery100m.log`, `k18cal.*`). In this kit the
  logs and k18cal files are published with `-r985`/`-r1009` suffixes
  (byte-identical copies; the MANIFEST pins the published bytes).
  Row-prefixed files keep their original names.
  `scripts/battery100m.sh` is the r985 script under its original
  name (its header identifies it); `scripts/battery100m_r1009.sh`
  is the r1009 script.
- **input/k18.input.csv** is published once; the byte-identical
  staging-dir copies (sha256
  40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629,
  the fleet pin, verified in both battery dirs and the 25835 lane)
  are not duplicated.
- **Not published (pinned only)**: bin/host_bin (14,559,624 bytes,
  sha256
  36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
  the fleet binary); third_impl.js (sha256
  08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998,
  byte-identical to the already-published copy at
  research/experiments/n11-k07-958080-thirdimpl-20261129/scripts/third_impl.js).

## Verdict consumption

NOT consumed. The r985 and r1009 rows of the class-25835 segment
remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. This kit resolves both rows' indef-30m flags (both
implementations give result=1 within 100M), subject to the owner's
adoption pass. The lane protocol `.done` markers are untouched.

## Reproduction

Restore bin/host_bin per the pin above into the staging dir, then:

    bash scripts/battery100m.sh <deadline-epoch>        # r985
    bash scripts/battery100m_r1009.sh <deadline-epoch>  # r1009

Resume-safe (per-pass .out with a replay_done marker is skipped;
.done skipped). Reset-safe: outputs on a persistent mount. Wall time
per row: ~45-85 min on 1 shared core at nice 19 (gate 4 passes +
third pair; r985 666.70/658.01s third-pair wallS as load-inflated
examples).

## Epistemic state

Standard 11x11 empty board: UNKNOWN. All 19 roots / closure classes
UNKNOWN at all times. Verdicts not consumed; all rows
adoption-pending scratch. check.py / build.py not run (no repo
checkout in the sandbox; n11-lane convention).
