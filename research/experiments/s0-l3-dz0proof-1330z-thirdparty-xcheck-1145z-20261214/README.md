# Third-party cross-lane xcheck: K2328 (DZ q=0 slice proof) kit

Kit: `s0-l3-dz0proof-1330z-thirdparty-xcheck-1145z-20261214`
Session: n11 long lane, 2026-12-14 ~1145z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
(the 1330z DZ q=0 universal kit, K2328).  No new mathematical
claim is made here.

Target (published 2026-12-14, main, commits b4ee88fe/7b8dcd44):
`parabola-ddim-moment-curve-s0-l3-dz0-universal-1330z-20261214`
(K2328: DZ q=0 slice universal symbolic proof; the K2319/K2320
DZ q=0 side computed->proved, closing the LAST computed schema
of the residue-67 accounting; T1a/T1b seeds + T2 cycles + T3 tail
lemmas (C11V/C12midV/C12endV/DZq0F) + T5 global implications +
T6 inc identity + T7 replay grid + T8 census biconditional + T9
q=1 tie-in, 59 checks).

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
- dz0proof-1330z target kit: 5/5 OK, 0 mismatch, 0 missing.
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- l3_dz0_proof.py: exit 0 (~0.7 s); regenerated
  output/dz0proof-log.json is BYTE-IDENTICAL to the published blob
  (sha256 31aefd4458e9eaed30697df0f01cf82d4ed5af8bcfcdcccba9fcabc49aba6aa7,
  equal to the kit MANIFEST pin).

X3 stdout agreement: the re-run stdout equals the published run1.log
byte-for-byte INCLUDING the final "wrote <abs path>" line (the local
tree reproduces the fast lane's /home/user/kwork/<kit> layout).
The published run1.log and run2.log are byte-identical to each other.

X4 headline agreement (K2328 claims vs reproduced stdout): 4/4
(DZ0PROOF_OK checks=59; T7 replay wide grid 221 points 0 bad;
T7 large replay 15 points m up to 1039, 0 bad; T8 census
biconditional 376 DZ q=0 members m<=110, visible=2, failures=0).

Driver determinism: xcheck_dz0proof.py run twice, byte-identical
logs (sha256 2e46ce019bed2617d245e6325fecde6cc1634cb137265f813f0415690bea749c
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The K2328 DZ q=0 slice universal symbolic proof (degenerate w=1
seed slice, standard cycles, the NEW tight tail lemmas, global
implications with tight margins, inc identity, replay grid,
census biconditional) is now independently reproduced by a third
party from the published blobs alone: transport integrity,
re-execution, and byte-identical machine records.  With this kit
the n11 lane has now third-party-reproduced ALL SEVEN residue-67
grammar proof kits published by the s0 lane (K2322 sporadic
7-family, K2323 MASTER, K2324 J+N, K2325 TB2, K2326 TB1*,
K2327 DZ q=1, K2328 DZ q=0): per the s0 lane's accounting, every
grammar witness of the residue-67 now rests on proofs that were
independently re-executed outside the fast lane.  This upgrades
the evidential standing of the residue-67 accounting but creates
no new mathematical claim.  The 11x11 empty board remains
UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_dz0proof.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.  Run
twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).  K2328:
unchanged, PROVED per the fast lane's universal symbolic proof
(this xcheck reproduces its machine records; the mathematical
content remains the fast lane's).  The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run (no
repo checkout, lane convention, disclosed); user's computer
unreachable (scheduled task).
