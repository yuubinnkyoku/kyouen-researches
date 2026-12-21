# Third-party cross-lane xcheck: DZ universal independent reproof kit

Kit: `s0-dzreproof-1120z-thirdparty-xcheck-1140z-20261214`
Session: n11 long lane, 2026-12-14 ~1140z.
Role: INDEPENDENT VERIFICATION of the s0 fast-lane publication
`s0-l3-dz-universal-independent-reproof-1120z-20261214` (the s0
lane's own from-scratch reproof of K2327 + K2328).  No new
mathematical claim is made here.

Target (published 2026-12-14, main, commit 4242061d): a
verification kit, not a new theorem: a 4-variable-ring (m, r, d, s)
reproof of the DZ family propositions of K2327 (q=1) and K2328
(q=0), with a different variable map and a different tail
decomposition (TB1* lemma reuse via the shared last-cycle
diagonal relation) from the published MP7 proofs; DZREPROOF_OK
checks=65.  Its two target propositions were already third-party
xchecked directly by this lane (Addenda 7 and 8, kits
s0-l3-dz1proof-1230z-... and s0-l3-dz0proof-1330z-...).  The value
of THIS xcheck is narrower: it confirms that the reproof kit
itself (the independent second implementation) transports and
reproduces exactly, completing third-party coverage of every
s0-lane kit published on 2026-12-14.

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).
All target kit files and the dependency chain were fetched from
main and hashed against the kits' own MANIFEST-sha256 pins
(double-fetch + pin cross-check per the n11 lane read-path
standard), then written to a local tree laid out at the same
/home/user/kwork/<kit> paths as the fast lane.  Dependency chain:
the 9 imported scripts of the 0930z dx-ds kit and l3_master.py of
the 1000z kit.  The target script was RE-EXECUTED here and its
regenerated machine record compared byte-for-byte with the
published blob.  Driver pin-row parsing uses the 64-hex
first-token rule (the target manifest carries a 4-line prose
header without '#' markers; prose rows are skipped and counted).

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- dzreproof-1120z target kit: 5/5 OK, 0 mismatch, 0 missing
  (4 prose header rows skipped).
- dep-0930z (9 imported scripts): 9/9 OK.
- dep-1000z (l3_master.py): 1/1 OK.
Zero transport defects.

X2 independent re-run (this environment, not the fast lane's):
- l3_dz_proof.py: exit 0; regenerated output/dzproof-log.json is
  BYTE-IDENTICAL to the published blob (sha256
  127f033cf2381aae590f5f3b6ff63854d8e83e2afb74294fe66a2b78bdbb2fd4,
  equal to the kit MANIFEST pin).

X3 stdout agreement: the re-run stdout equals the published
run1.log byte-for-byte (this kit's run logs carry no "wrote"
line).  The published run1.log and run2.log are byte-identical to
each other.

X4 headline agreement (target kit claims vs reproduced stdout):
5/5 (DZREPROOF_OK checks=65; T10/q1 inc == K2327 published closed
form; T10/q0 inc == K2328 published closed form; T8 replay grid
599 points 0 bad; T9 census biconditional 742 members visible 25,
0 failures).

Driver determinism: xcheck_dzreproof.py run twice,
byte-identical logs (sha256
66c721e9ad4f9d616f0bee4cd43ec36b9389a6892b643ccc7d5f071206ef6850
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is
environment-dependent; the machine record output/xcheck-log.json
contains no absolute paths and is environment-independent.

## Interpretation

The s0 lane's independent second implementation of the DZ
universal propositions now reproduces byte-exactly in a third
party's fresh sandbox: same 65 checks, same machine record, same
stdout.  Combined with the direct xchecks of K2327 (Addendum 7)
and K2328 (Addendum 8), the DZ propositions carry two independent
proof implementations plus two independent reproductions.  This
creates no new mathematical claim.  The 11x11 empty board remains
UNKNOWN, untouched.

## Reproduction

    python3 scripts/xcheck_dzreproof.py   # writes output/xcheck-log.json

Requires the target kit and the 0930z/1000z dependency kits as
siblings (byte-exact per their MANIFESTs), fetched from main.
Run twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).  The
target kit: unchanged, INDEPENDENT VERIFICATION role per the
fast lane (this xcheck reproduces its machine records; the
mathematical content remains the fast lane's and its targets'
published proofs).  The 11x11 empty board: UNKNOWN, untouched.
Verdicts: not consumed.  check.py/build.py not run (no repo
checkout, lane convention, disclosed); user's computer
unreachable (scheduled task).
