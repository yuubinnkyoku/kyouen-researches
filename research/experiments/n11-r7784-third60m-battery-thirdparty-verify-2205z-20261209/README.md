# n11 r7784 third-60M battery third-party verification (2205z, 2026-12-09)

Independent third-party verification of the **r7784 third-60M
escalation battery** (mount session 2140z; pre-registration commit
`71cf1999` pushed BEFORE launch; battery `THIRD60M_ALL_COMPLETE`
21:37:43Z). This kit follows the r2182+r7695 precedent (prereg
`e02d8502`, mount kit `4947f40b`, third-party verify `51ebcc4d`):
a fresh checker written by a parallel session, sharing no code with
the battery script (`third60m.sh`) or any published kit script.

## Result

`THIRD60M_R7784_VERIFY_OK=56 BAD=0`, run1 == run2 byte-identical
(sha256 `23de5d1d9ade1280a93dd366b045cd4c3c3697905c0b2610aefd30806c183ddc`),
both runs exit 0.

## Headline findings (all machine-checked)

- **r7784 third resolved at the 60M cap in the pre-registered
  decisive form**: field6 = 1 == the gate verdict (r7784.done
  `1 26104448 30000000`), nodes **31,079,135 <= 60,000,000**,
  field12 `clean`, A/B pair-identical on fields 1-8,10- (walls
  88.08 / 86.86 differ, as expected for independent runs).
- **Node monotonicity closes the 30M runlimit**: 15,000,001
  (runlimit @15M) < 30,000,001 (runlimit @30M) < 31,079,135
  (decisive @60M); quads constant (95670) across all four runs.
  Same resolution class as r2182/r7695: the third impl needs >30M
  but <60M nodes and then agrees with the gate verdict.
- All **6 pre-registered baseline pins** re-hashed from the 11426
  lane dir and MATCH (third_impl.js `08ea958f...`,
  probe-worklist.csv `202992f5...`, r7784.done `cfb0345c...`,
  r7784.third.done `e77bc591...`, r7784.third.A.15000000
  `eabd9452...`, r7784.third.A.30000000 `2715368b...`).
- Battery engine == lane engine == prereg fleet pin (`08ea958f...`).
- Worklist key `1731774794212376576` occurs exactly once (row 7784,
  serving_class 11426, legal 97, hi=0) — no dupkey partner; the
  lane README cross map (5 backward + 1 forward) excludes r7784.
- Lane-side B skipped per protocol on deterministic runlimit (no
  r7784.third.B.* in the lane dir); battery .err files benign
  (UNDICI experimental-warning only); battery log done lines ==
  raw output fields; lane log r7784 lines consistent (15M INDET ->
  30M escalation -> 30M 4/4 node-exact result=1 nodes=26104448 ->
  third INDET at 30M).

## Consequence (ledger only)

If the chain owner adopts, the 11426 lane's r7784 two-impl-open row
closes at 60M with two-impl agreement (gate WIN(1) @26,104,484 /
third WIN(1) @31,079,135). **Verdicts NOT consumed; r7784 remains
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only.**

## Provenance disclosure

- Primary data = the synced knowledge root battery dir
  `_n11-r7784-third60m-battery-20261209/` and lane dir
  `_n11-187th-class11426-lane/` — the mount session's own outputs,
  NOT repo-published blobs at verification time. The mount battery
  kit, when published, is the cross-read target for the chain owner.
- The pre-registration blob is staged byte-exact at
  `input/prereg-71cf1999.md` (git blob SHA-1
  `dd9668f21eadd2c0eac3c703ca55f2a508b4169e`, == the repo blob at
  `71cf1999`; enforced by checker S0.2).
- The parallel 2150z repo-side session's mid-flight census (`0d38eafc`)
  independently cross-checked 4/4 baseline pins against the same
  prereg; this kit complements it by verifying the battery OUTPUTS
  themselves against the pre-registered forms.
- This session's lane-log snapshot is frozen at 21:31:03Z (r7805
  START); the 11426 closeout verification after LANE11426_DONE
  remains with the mount session / later runs.
- Re-run: `OUTFILE=output/run1.txt python3
  scripts/verify_third60m_r7784.py` (defaults: `KYOUEN_KR` knowledge
  root, prereg at `../input/prereg-71cf1999.md` relative to the
  script). The published transcripts embed the authoring path
  (`/home/user/work/r7784v/...`) on the S0.1 line only.

## Epistemic state

11x11 empty board **UNKNOWN**. 19 roots, two-stone root {60,27},
third move {100,108}, S2, all closure classes unresolved. Verdicts
NOT consumed; all rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only; nodes are df-pn ledger values, not
distances. check.py/build.py not run (no repo checkout, per
convention); computer unreachable (scheduled task).
