# Third-party cross-lane xcheck: K2324 (sporadic J+N proofs) kit

Kit: `s0-l3-sporadic-jn-1100z-thirdparty-xcheck-1110z-20261214`
Session: n11 long lane, 2026-12-14 1110z.
Role: INDEPENDENT VERIFICATION of the newest s0 fast-lane publication
(the 1100z J+N kit, K2324).  No new mathematical claim is made here.

Target (published 2026-12-14, main, commits 0bbaa6a7/ec373bba/1c68afd7):
`parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214`
(K2324: J phase-decomposition + N parity-pair universal symbolic proofs;
with K2322 this closes the ALL NINE K2321 sporadic families PROVED
headline; the kit README/MANIFEST were repinned by the K2323->K2324
collision fixup 1c68afd7, so this xcheck verifies the post-fixup state).

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).  All
target kit files and the dependency chain were fetched from main and
hashed against the kits' own MANIFEST-sha256 pins (double-fetch + pin
cross-check per the n11 lane read-path standard), then written to a
local tree laid out at the same /home/user/kwork/<kit> paths as the
fast lane.  Dependency chain: l3_spor.py (1020z kit), l3_master.py
(1000z kit), and the 9 imported scripts of the 0930z dx-ds kit
(q20_extract, pair_push_family, anchor_ladders, family_visibility,
l3_cover, l3_stk, l3_resid, l3_dx, l3_dxe_core).  The J/N proof paths
do not touch anchor_ladders.load_dump() (verified by grep before
running), so the 0430z family-visibility data file (502,227 bytes) is
NOT in the import closure of this re-run; the 1045z xcheck needed it
only for the full l3_spor.py census run.  Both target scripts were
RE-EXECUTED here and their regenerated machine records compared
byte-for-byte with the published blobs.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- jn-1100z target kit: 9/9 OK, 0 mismatch, 0 missing.
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1020z (l3_spor.py): 1/1 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects (no trailing-newline loss, no truncation).

X2 independent re-run (this environment, not the fast lane's):
- l3_spor_j.py: exit 0; regenerated output/j-log.json is BYTE-IDENTICAL
  to the published blob (sha256 a5f4c7f105e55d8e2a15b8c9c1e28e0c61cbd81c3e94ab52d675cffe51fa4aaa,
  equal to the kit MANIFEST pin).  ~0.3 s.
- l3_spor_n.py: exit 0; regenerated output/n-log.json is BYTE-IDENTICAL
  to the published blob (sha256 9ddb50187b1edebca5f100630d4d28a3047ca3f3816144079a99d0cb246e5ef4,
  equal to the kit MANIFEST pin).  ~0.1 s.

X3 stdout agreement: both re-run stdouts equal the published run1.log
byte-for-byte INCLUDING the final "wrote <abs path>" line (the local
tree reproduces the fast lane's /home/user/kwork/<kit> layout, so
even the environment-dependent line matches).  The published run1.log
and run2.log are byte-identical to each other (the kit's double-run
claims hold).

X4 headline agreement (K2324 claims vs reproduced stdout): 4/4
(SPOR_J_OK checks=24, J: grid=320 bad=0, SPOR_N_OK checks=22,
N: grid=39 bad=0).

Driver determinism: xcheck_jn.py run twice, byte-identical logs
(sha256 fd5dc63c4b71da2a4505e420aa975c4102f62f6ac44007570d6c3c69a014f8c7
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is environment-dependent;
the machine record output/xcheck-log.json contains no absolute paths
and is environment-independent.

## Interpretation

The K2324 universal symbolic proofs for the last two sporadic
families (J phase decomposition of the (1,2)^(ac) tail; N parity-pair
with the m=4 degenerate slice) are now independently reproduced by a
third party from the published blobs alone: transport integrity,
re-execution, and byte-identical machine records.  Together with the
1045z xcheck of K2320/K2321 (transport + computed reproduction) and
the fast lane's K2322 (7 families), this upgrades the evidential
standing of the ALL NINE sporadic families PROVED headline; this kit
itself creates no new mathematical claim.  The 11x11 empty board
remains UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_jn.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1020z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.  Run
twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run + byte-identical
machine records, double-run deterministic).  K2324: unchanged, PROVED
per the fast lane's universal symbolic proof (this xcheck reproduces
its machine records; the mathematical content remains the fast lane's).
The 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
check.py/build.py not run (no repo checkout, lane convention,
disclosed); user's computer unreachable (scheduled task).
