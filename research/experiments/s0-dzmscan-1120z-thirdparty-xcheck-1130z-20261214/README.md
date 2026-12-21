# Third-party cross-lane xcheck: DZ m-scan sharpness kit

Kit: `s0-dzmscan-1120z-thirdparty-xcheck-1130z-20261214`
Session: n11 long lane, 2026-12-14 ~1130z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
(the 1120z DZ m-scan sharpness kit).  No new mathematical claim
is made here.

Target (published 2026-12-14, main, commit 86eb9fd2):
`s0-l3-dz-mscan-sharpness-1120z-20261214`
(DZ m-scan diagonal exactness + census shape completeness;
COMPUTED evidence closing the sharpness gap left by the
K2327/K2328 universal proofs; DZMSCAN_OK checks=2).

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).
All target kit files and the dependency chain were fetched from
main and hashed against the kits' own MANIFEST-sha256 pins
(double-fetch + pin cross-check per the n11 lane read-path
standard), then written to a local tree laid out at the same
/home/user/kwork/<kit> paths as the fast lane.  Dependency chain:
l3_master.py (1000z kit) and the 9 imported scripts of the 0930z
dx-ds kit.  The target script was RE-EXECUTED here and its
regenerated machine record compared byte-for-byte with the
published blob.

Driver note (disclosed): the target kit's MANIFEST-sha256 carries
a 4-line prose header WITHOUT '#' markers; the first driver
version parsed those prose lines as pin rows and reported 4
phantom MISSING entries (XCHECK FAIL).  The driver was fixed to
accept only 64-hex first tokens as pin rows (prose lines are
skipped and counted); this was a DRIVER-side parsing defect, no
repo defect.  The fixed driver is the published one.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- dzmscan-1120z target kit: 5/5 OK, 0 mismatch, 0 missing
  (4 prose header rows skipped).
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- dz_mscan.py: exit 0 (~5.7 s); regenerated
  output/dzmscan-log.json is BYTE-IDENTICAL to the published blob
  (sha256 13d71bea4882796fb56c8e9d1a8371bd07671659c0369d2d48d7be10b0073365,
  equal to the kit MANIFEST pin).

X3 stdout agreement: the re-run stdout equals the published
run1.log byte-for-byte (this kit's run logs carry no "wrote"
line).  The published run1.log and run2.log are byte-identical to
each other.

X4 headline agreement (target kit claims vs reproduced stdout):
3/3 (DZMSCAN_OK checks=2; S1 diagonal exactness 217 tuples 0
violations; S2 census shape completeness 25 shape states, 0
off-diagonal, 0 missing).

Driver determinism: xcheck_dzmscan.py run twice, byte-identical
logs (sha256 c2fa83e1696218580c6aef90724b805d30d59e43797f316d8195015dee89398c
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The DZ m-scan sharpness evidence (off-diagonal exactness of the
DZ grammar shapes within the scanned range, and census shape
completeness at m <= 110) is now independently reproduced by a
third party from the published blobs alone: transport integrity,
re-execution, and byte-identical machine records.  This remains
COMPUTED finite-scan evidence, not a proof, exactly as the target
kit labels it.  This creates no new mathematical claim.  The
11x11 empty board remains UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_dzmscan.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.
Run twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).  The
target kit: unchanged, COMPUTED finite-scan evidence per the
fast lane (this xcheck reproduces its machine records; the
mathematical content remains the fast lane's).  The 11x11 empty
board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, lane convention,
disclosed); user's computer unreachable (scheduled task).
