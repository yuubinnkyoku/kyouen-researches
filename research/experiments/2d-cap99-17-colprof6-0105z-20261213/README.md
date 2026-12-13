# 2d-cap99-17-colprof6-0105z-20261213

2D capacity: **cap(9,9) >= 17** — (9,9)@17 SAT witness (colprof6, 431 nodes,
96 ms, dual-predicate verified) — and the **colprof6** engine: colprof5 +
checkpoint/resume + progress log, with node-exact resume verification.

Lane: 長期レーン 0105z (2026-12-13), session of the hourly kyouen long-term
lane. Kit built while the sibling run (8,9)@18 (colprof5, pinned engine) was
in progress on the other core; this kit does not touch that run.

## Headline claims

1. **cap(9,9) >= 17** (was: >= 16 via the K2160 diagonal chain witness).
   Explicit 17-point witness on the 9x9 grid, no forbidden (collinear-4 or
   concyclic-4) quad:
   ```
   [[0,0],[0,1],[0,2],[1,0],[1,4],[1,6],[2,1],[2,8],[3,7],[4,6],
    [5,3],[6,2],[6,3],[7,4],[8,3],[8,5],[8,8]]
   ```
   - Engine run: `output/cp6_9x9_17.json` — SAT, nodes=431, sumPruned=34799,
     checks=4912521, ms=96, witnessVerified=true (engine-internal verify3d
     over all C(17,4)=2380 quads, ablib Ptolemy + rational predicates).
   - Independent verification: `output/verify_9x9_17_indep.txt` —
     `verify_witness.py` (determinant family det[[x^2+y^2,x,y,1]]=0,
     byte-exact published pin 9c1346e3... from kit 2d-a8-row-1415z-20261212):
     `{"a":9,"b":9,"T":17,"nPoints":17,"forbiddenQuads":0,"verdict":"WITNESS-OK"}`.
   - Consequence: cap(9,9) in **[17,20]** (upper bound 20 unchanged, locus
     kill). The diagonal series a=1..9 is now 1,3,5,7,9,11,14,15,**>=17**:
     the a+7 chain lower bound (K2160, valid) is **not tight at a=9** —
     the "cap(a,a)=a+7" exactness expectation stated as the next-step
     motivation in K2201 fails at a=9 (it was tight at a=7,8 only).
2. **colprof6 engine** (scripts/colprof6.js): search logic identical to the
   published colprof5 (node-exact), plus:
   - periodic ATOMIC checkpoint (tmp+rename) at dfs entries, before nodes++,
     recording the choice path {x,s,c} per level + counters;
   - resume by replaying the path as a startChoice chain: each ancestor
     frame re-applies its recorded choice without counting, then continues
     its own loop from just after that choice WITH counting, so exhausting
     the deepest frame unwinds into the parents' remaining loops exactly
     like the original run;
   - progress prints (wall/nodes/rate/depth) at each checkpoint.
   Operational motivation: host reset waves (~1-1.5h interval) killed
   un-checkpointed long runs repeatedly (colprof5 (8,9)@18 attempts 1-2,
   parallel n=34, v3 direct-scan with 10 resumes). colprof6 makes capacity
   searches reset-resilient like the satcheck family.

## Node-exact verification suite (all PASS)

- Fresh calibrations vs published colprof5 values (byte-exact engine pins):
  - (7,7)@14 SAT: nodes=28074 (published 28074) — `output/cal_77_14.json`
  - (7,7)@15 UNSAT: nodes=686004, sumPruned=21663467, checks=3115332176
    (published identical) — `output/cal_77_15_fresh.json`
- Resume exactness, (7,7)@15 UNSAT: 3 TIMEOUT interruptions + resumes
  (CKPT_MS=500), final all-fields identical to the uninterrupted run —
  `output/resume_77_15/` (t_r1..t_r4, ckpt, compare).
- Resume exactness, (8,9)@17 SAT: 2 TIMEOUT kills + 1 SIGKILL (host bash
  300s cap) across three processes, final nodes=3036866, sumPruned=231770054,
  checks=35096081793 and witness array IDENTICAL to the published colprof5
  calibration — `output/resume_89_17/` (t89_r1..r3, ckpt, log, compare).
- Development bug caught by this suite (disclosed): the first resume
  implementation re-entered only the deepest dfs frame, so exhausting it
  ended the search prematurely (declared UNSAT after 1 node) — unsound.
  The second implementation replayed the full ancestor chain but counted
  the ancestor re-entries, giving 686011 vs 686004 nodes. Both were fixed
  (startChoice chain + no nodes++/no ckpt during chain replay) and the
  suite passes exactly. The suite is the reason this engine is trusted:
  resume path is exercised at every level depth in both tests.

## Reproduce

```sh
cd scripts
node colprof6.js 9 9 17 600 ../output/cp6_9x9_17_repro.json   # SAT 431 nodes
node colprof6.js 7 7 15 600 /tmp/cal.json                      # UNSAT 686004
CKPT_MS=500 node colprof6.js 7 7 15 8 /tmp/r1.json /tmp/ck.json  # TIMEOUT+ckpt
CKPT_MS=500 node colprof6.js 7 7 15 600 /tmp/r2.json /tmp/ck.json # resume, exact
python3 verify_witness.py 9 9 17 --file ../output/cp6_9x9_17.json
```

## In progress at publication time (NOT claims)

- (9,9)@18 colprof6: launched 02:11Z, ckpt-protected in the session topic
  (`ckpt_cp6_9x9_18.json`), resumable by later sessions. SAT would give
  cap(9,9) >= 18; UNSAT would give cap(9,9) = 17.
- (8,9)@18 colprof5 (pinned engine, no ckpt): attempt 3 running since
  01:37Z on the other core (owned by this lane, kit 1415z addendum when
  complete). UNSAT => cap(8,9)=17 fully determined.

## Epistemic status

- 11x11 empty board: **UNKNOWN**. No verdicts consumed. No WIN/LOSS claims.
- cap(9,9) >= 17 is a finite-computation lower bound with an explicit,
  dual-predicate-verified witness; it does not upgrade any unbounded claim.
- (9,9)@17 SAT is a single engine run; the witness itself is the claim and
  is independently verified (the search is only the discovery mechanism).
- check.py / build.py / unittests not run (no repo checkout in this
  environment; customary disclosure). No generated files touched.
- Engines ablib.js / twod_capacity3.js / verify_witness.py are byte-exact
  published pins (see MANIFEST-sha256); colprof6.js is new in this kit.

## Addendum (0105z, same session): published-pin colprof5 reproduction

The (9,9)@17 SAT result was re-derived with the PUBLISHED pinned engine
colprof5 (byte-exact kit 2d-a8-row-1415z-20261212 pin, sha256 894cb0ff...)
independently of colprof6: `output/cp5_9x9_17_recheck.json` —
SAT, nodes=431, sumPruned=34799, checks=4912521, witnessVerified=true,
witness array IDENTICAL to the colprof6 run. The cap(9,9) >= 17 claim
therefore does not depend on the new engine: two engines (colprof5 pin,
colprof6) + two predicate families (ablib Ptolemy/rational in-engine,
determinant verify_witness.py) all agree.
