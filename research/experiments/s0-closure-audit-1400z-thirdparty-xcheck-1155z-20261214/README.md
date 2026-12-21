# Third-party cross-lane xcheck: K2329 (residue-67 closure audit) kit

Kit: `s0-closure-audit-1400z-thirdparty-xcheck-1155z-20261214`
Session: n11 long lane, 2026-12-14 ~1155z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
(the 1400z residue-67 closure audit kit, K2329).  No new
mathematical claim is made here.

Target (published 2026-12-14, main, commit 57c1dd21):
`parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214`
(K2329: machine audit of the residue-67 accounting closure; the 67
uncovered leftover census states rebuilt from scratch, 66/67
covered by proved families, the published partition verified as an
exact assignment by max-flow 66/66, the S2 explicit 2-step trace
verified, the DZ q=0 slice disclosed; CLOSURE_OK checks=7).

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).  All
target kit files and the dependency chain were fetched from main and
hashed against the kits' own MANIFEST-sha256 pins (double-fetch +
pin cross-check per the n11 lane read-path standard), then written
to a local tree laid out at the same /home/user/kwork/<kit> paths
as the fast lane.  Dependency chain: the 9 imported scripts of the
0930z dx-ds kit, l3_master.py (1000z kit), l3_spor.py (1020z kit)
and l3_tb1s_proof.py (1130z kit).  The audit script does not touch
anchor_ladders.load_dump(), so no data file is needed.  The target
script was RE-EXECUTED here and its regenerated machine record
compared byte-for-byte with the published blob.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- closure-audit-1400z target kit: 5/5 OK, 0 mismatch, 0 missing.
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
- dep-1020z (l3_spor.py): 1/1 OK.
- dep-1130z (l3_tb1s_proof.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- closure_audit.py: exit 0 (~1.9 s); regenerated
  output/closure-log.json is BYTE-IDENTICAL to the published blob
  (sha256 d805dcd84730cf0c30fc8d49c9d5661d197bb0d93270c5630e61b83f3f4ac62e,
  equal to the kit MANIFEST pin).

X3 stdout agreement: the re-run stdout equals the published run1.log
byte-for-byte INCLUDING the final "wrote <abs path>" line (the local
tree reproduces the fast lane's /home/user/kwork/<kit> layout).
The published run1.log and run2.log are byte-identical to each other.

X4 headline agreement (K2329 claims vs reproduced stdout): 5/5
(CLOSURE_OK checks=7; C1 67 rebuild leftover 173 / uncovered 67 /
m-split 16+51+0; C4 S2 explicit trace incs [10, 4] total 14; C5
published-partition feasibility max-flow 66/66 exact quotas; C7
DZ q=0 disclosure 376 members / 2 visible / 0 in the 67).

Driver determinism: xcheck_closure.py run twice, byte-identical
logs (sha256 779bd2533b7e91a9a61d1861fe5e3c4644b8b00cabafad7627136fe22d7802d3
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The K2329 closure audit (residue-67 rebuild, proved-family
coverage 66/67, published-partition max-flow feasibility, S2
explicit trace, DZ q=0 disclosure) is now independently reproduced
by a third party from the published blobs alone: transport
integrity, re-execution, and byte-identical machine records.
Together with this lane's earlier xchecks of the seven proof kits
(K2322-K2328), the residue-67 closure now rests on: (a) each
family's universal symbolic proof, and (b) the closure accounting
itself -- BOTH independently re-executed outside the fast lane.
This retires the caveat recorded in the n11 session log Addendum 8
(the accounting was previously taken on the chain-owner's word).
It creates no new mathematical claim.  The 11x11 empty board
remains UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_closure.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z/1020z/1130z dependency
kits as siblings (byte-exact per their MANIFESTs), fetched from
main.  Run twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).  K2329:
unchanged, the fast lane's audit result (this xcheck reproduces
its machine records; the audited content remains the fast
lane's).  The 11x11 empty board: UNKNOWN, untouched.  Verdicts:
not consumed.  check.py/build.py not run (no repo checkout, lane
convention, disclosed); user's computer unreachable (scheduled
task).
