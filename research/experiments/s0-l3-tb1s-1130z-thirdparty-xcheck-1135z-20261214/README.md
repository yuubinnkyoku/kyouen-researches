# Third-party cross-lane xcheck: K2326 (TB1* universal proof) kit

Kit: `s0-l3-tb1s-1130z-thirdparty-xcheck-1135z-20261214`
Session: n11 long lane, 2026-12-14 1135z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
(the 1130z TB1* kit, K2326).  No new mathematical claim is made here.

Target (published 2026-12-14, main, commits f4c357f5/50f17274):
`parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214`
(K2326: TB1* family universal symbolic proof, computed->proved
upgrade; T8 census biconditional over the full natural domain).

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).  All
target kit files and the dependency chain were fetched from main and
hashed against the kits' own MANIFEST-sha256 pins (double-fetch + pin
cross-check per the n11 lane read-path standard), then written to a
local tree laid out at the same /home/user/kwork/<kit> paths as the
fast lane.  Dependency chain: l3_master.py (1000z kit) and the 9
imported scripts of the 0930z dx-ds kit.  The TB1* proof calls
l3_cover.census(m) (BFS, computed on the fly, m <= 110) but does
not touch anchor_ladders.load_dump(), so no data file is needed.
The target script was RE-EXECUTED here and its regenerated machine
record compared byte-for-byte with the published blob.

## Read-path incident during this xcheck (NO repo defect)

A single early fetch of the target MANIFEST-sha256 returned a
corrupted 63-hex pin for output/tb1sproof-log.json (leading 'e'
dropped; chunked-fetch reassembly defect, class C17/C18; third
firsthand instance in this session after the sha256-inc.js and
xcheck-log.json cases).  Five re-fetches (git blob 4c3f8fa1, stable)
all show the correct 64-hex pin eedd7cdcfcc768a919f957b9f0e507fb1731cfd64bb3fc91843c9c1030b92ed0,
which matches the published blob exactly.  The kit manifest on
main is CLEAN; the "malformed pin" was a read-path artifact.  The
n11 lane standard (re-fetch the manifest before recording any
pin-mismatch FINDING) prevented a false FINDING here.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- tb1s-1130z target kit: 5/5 OK, 0 mismatch, 0 missing.
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- l3_tb1s_proof.py: exit 0; regenerated output/tb1sproof-log.json
  is BYTE-IDENTICAL to the published blob (sha256 eedd7cdcfcc768a919f957b9f0e507fb1731cfd64bb3fc91843c9c1030b92ed0,
  equal to the kit MANIFEST pin).  ~0.7 s.

X3 stdout agreement: the re-run stdout equals the published run1.log
byte-for-byte INCLUDING the final "wrote <abs path>" line (the local
tree reproduces the fast lane's /home/user/kwork/<kit> layout).
The published run1.log and run2.log are byte-identical to each other
(the kit's double-run claim holds).

X4 headline agreement (K2326 claims vs reproduced stdout): 2/2
(TB1SPROOF_OK checks=61; T8 census biconditional: 376 TB1* members
m<=110, visible=12, failures=0).

Driver determinism: xcheck_tb1s.py run twice, byte-identical logs
(sha256 6d7ea25bcda47980935c456c3dc709e5cac3853729f1a0e3860cafd4af03b545
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is environment-dependent;
the machine record output/xcheck-log.json contains no absolute paths
and is environment-independent.

## Interpretation

The K2326 TB1* universal symbolic proof (T1-T4 lemma/seam chain,
T8 census biconditional, K2319 erratum cross-check) is now
independently reproduced by a third party from the published blobs
alone: transport integrity, re-execution, and byte-identical
machine records.  This upgrades the evidential standing of the
residue-67 TB1* side but creates no new mathematical claim.  The
11x11 empty board remains UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_tb1s.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.  Run
twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run + byte-identical
machine records, double-run deterministic).  K2326: unchanged, PROVED
per the fast lane's universal symbolic proof (this xcheck reproduces
its machine records; the mathematical content remains the fast lane's).
The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, lane convention,
disclosed); user's computer unreachable (scheduled task).
