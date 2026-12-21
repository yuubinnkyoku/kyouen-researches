# Third-party cross-lane xcheck: K2327 (DZ q=1 slice proof) kit

Kit: `s0-l3-dz1proof-1230z-thirdparty-xcheck-1130z-20261214`
Session: n11 long lane, 2026-12-14 ~1130z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
(the 1230z DZ q=1 universal kit, K2327).  No new mathematical claim
is made here.

Target (published 2026-12-14, main, commits 9d153781/0429e206):
`parabola-ddim-moment-curve-s0-l3-dz1-universal-1230z-20261214`
(K2327: DZ q=1 slice universal symbolic proof; the K2319/K2320
DZ q=1 side computed->proved; T1-T3 lemma chains + T5 global
implications + T6 inc identity + T7 replay grid + T8 census
biconditional + T9 q=0 disclosure, 36 checks).

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).  All
target kit files and the dependency chain were fetched from main and
hashed against the kits' own MANIFEST-sha256 pins (double-fetch +
pin cross-check per the n11 lane read-path standard), then written
to a local tree laid out at the same /home/user/kwork/<kit> paths
as the fast lane.  Dependency chain: l3_master.py (1000z kit) and
the 9 imported scripts of the 0930z dx-ds kit.  The proof script
does not touch anchor_ladders.load_dump(), so no data file is
needed.  The target script was RE-EXECUTED here and its
regenerated machine record compared byte-for-byte with the
published blob.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- dz1proof-1230z target kit: 5/5 OK, 0 mismatch, 0 missing.
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- l3_dz1_proof.py: exit 0 (~0.9 s); regenerated
  output/dz1proof-log.json is BYTE-IDENTICAL to the published blob
  (sha256 4c856b6b084fefd301483c6ff205c64ddaa8aab56af4b873ef174c1cf0e18e67,
  equal to the kit MANIFEST pin).

X3 stdout agreement: the re-run stdout equals the published run1.log
byte-for-byte INCLUDING the final "wrote <abs path>" line (the local
tree reproduces the fast lane's /home/user/kwork/<kit> layout).
The published run1.log and run2.log are byte-identical to each other.

X4 headline agreement (K2327 claims vs reproduced stdout): 4/4
(DZ1PROOF_OK checks=36; T7 replay wide grid 221 points 0 bad;
T7 large replay 15 points m up to 1042, 0 bad; T8 census
biconditional 366 DZ q=1 members m<=110, visible=23, failures=0).

Driver determinism: xcheck_dz1proof.py run twice, byte-identical
logs (sha256 46854180eb50209de341be886871643c7dbf1ff76a6fd7d263d9248b0b553331
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The K2327 DZ q=1 slice universal symbolic proof (lemma chains,
global implications, inc identity, replay grid, census
biconditional; the q=0 slice explicitly disclosed as NOT proved)
is now independently reproduced by a third party from the published
blobs alone: transport integrity, re-execution, and byte-identical
machine records.  This upgrades the evidential standing of the
residue-67 DZ q=1 side but creates no new mathematical claim.  The
11x11 empty board remains UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_dz1proof.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.  Run
twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).  K2327:
unchanged, PROVED per the fast lane's universal symbolic proof
(this xcheck reproduces its machine records; the mathematical
content remains the fast lane's).  The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run (no
repo checkout, lane convention, disclosed); user's computer
unreachable (scheduled task).
