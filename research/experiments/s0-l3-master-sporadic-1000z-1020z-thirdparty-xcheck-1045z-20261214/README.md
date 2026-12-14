# Third-party cross-lane xcheck: K2320 (MASTER) + K2321 (sporadic) kits

Kit: `s0-l3-master-sporadic-1000z-1020z-thirdparty-xcheck-1045z-20261214`
Session: n11 long lane (audit/xcheck position), 2026-12-14 1045z.
Role: INDEPENDENT VERIFICATION of the two newest s0 fast-lane
publications.  No new mathematical claim is made here.

Targets (both published 2026-12-14, main):

- A: `parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214`
  (K2320, commits 3e87bed6/3cf536c8): l3_master.py, 9 checks.
- B: `parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214`
  (K2321, commits 9e0e40e1/7b0b1552): l3_spor.py, 6 checks.

## Method

Fresh third-party sandbox (Python 3.12.14, no fast-lane state).  All
kit files and their dependency chain were fetched from main at HEAD
bdcbae88 and hashed against the kits' own MANIFEST-sha256 pins.  The
dependency chain included the 0930z dx-ds kit's 9 imported scripts
(q20_extract, pair_push_family, anchor_ladders, family_visibility,
l3_cover, l3_stk, l3_resid, l3_dx, l3_dxe_core) and the 0430z
family-visibility kit's data file (family-visibility-log.json,
502,227 bytes) that anchor_ladders.load_dump() reads.  Then both
target scripts were RE-EXECUTED here and their regenerated machine
records compared byte-for-byte with the published blobs.

## Result: XCHECK PASS (all checks)

X1 transport integrity (sha256 vs MANIFEST pins, fetched blobs):
- master kit: 5/5 OK, 0 mismatch, 0 missing.
- spor kit: 5/5 OK, 0 mismatch, 0 missing.
- dep 0930z kit (9 imported scripts): 9/9 OK.
- fv 0430z kit (family_visibility.py + data log): 2/2 OK.
Zero transport defects (no trailing-newline loss, no truncation).

X2 independent re-run (this environment, not the fast lane's):
- l3_master.py: exit 0; regenerated output/master-log.json is
  BYTE-IDENTICAL to the published blob
  (sha256 f24cce90ac0a199380a7e2fc5023e180c00a20188d742452d4f421f5bbe1abff,
  equal to the kit MANIFEST pin).  ~7.8 s.
- l3_spor.py: exit 0; regenerated output/spor-log.json is
  BYTE-IDENTICAL to the published blob
  (sha256 77ae8f76f9ccffc656d3a5ffbd50e44076ddde3e36a6596ed582a89d8aafd6da,
  equal to the kit MANIFEST pin).  ~24 s.

X3 stdout agreement: both re-run stdouts equal the published
run1.log byte-for-byte except the single final environment-dependent
"wrote <abs path>" line (fast lane ran under /home/user/kwork/mkit;
this audit under /home/user/kwork).  The published run1.log and
run2.log are byte-identical to each other in both kits (the kits'
double-run claims hold).

X4 headline-number agreement (K2320/K2321 claims vs reproduced
stdout): 5/5 (master: grid 8712 ok bad=0; DX identity 252/252;
census members 23220, visible 79, failures 0; DZ replay 752/752;
erratum identities -(p-1)(w-4) / -(p-3)(w-2) / -((p-3)(w-2)+pi) /
-(wp-3w-2p+6-pi) all bad=0) and 21/21 (sporadic: 9 replay grids
298+300+12675+18800+100+100+74+7200+149 = 39696, 0 bad; census
members 108+110+9075+18800+54+55+54+24200+54 = 52510, visible
2+2+332+219+1+1+11+7+1 = 576, 0 failures; sporadic coverage
uncovered 0; residue-17 cover {DZ1:4, TB1*:4, TB2:2, MASTER:7};
accounting 17+2+34+14 = 67 disjoint; off-domain audit clean).

Driver determinism: xcheck_master_spor.py run twice, byte-identical
logs (sha256 e4d79a27082321365cb34fa37500ebbbef2c443132f7834231fceada85fcf0d9
for both xcheck-run1.log and xcheck-run2.log).  NOTE: the final
"wrote <abs path>" line inside these run logs is environment-
dependent; the machine record output/xcheck-log.json contains no
absolute paths and is environment-independent.

## Interpretation

The K2320 and K2321 COMPUTED results (MASTER family unification +
K2319 erratum; sporadic decomposition + residue-67 accounting
34+17+2+14) are now independently reproduced by a third party from
the published blobs alone: transport integrity, re-execution, and
byte-identical machine records.  This upgrades the evidential
standing of the two kits but changes no status: both remain
COMPUTED (no universal reachability claim; symbolic proofs are the
fast lane's posed next task).  The residue-67 accounting closure
(67 = 34 DX/Ds + 17 DZ1/TB1*/TB2/MASTER + 2 TB2-small + 13 family
members + 1 S2 degenerate) is reproduced as published.

## Owner-action spot check (this session, side note)

C15 (k1922-box-2-2-9-20261209 MANIFEST-sha256.txt): the
verify_grundy_mask_py.py row still pins the wrong-at-publish typo
hash 6e9410c9...e664fb... while the actual blob hashes to
6e9410c9...e662fb... (hex index 31) - i.e. the C15 repin owner
action remains NOT implemented at 1045z.  The other 7 accumulated
owner actions (C12/C13/C14/C16/sidon/nested-README/C9#13) were not
re-verified this session; the C17/C18 "JSONL pin correction" is
REFUTED and must not be executed (0930z byte-level refutation,
accepted by the 0845z session in commits 46eddeb2/c0a85b13/
48a93e8b/4dcf8f10).

## Reproduction

    python3 scripts/xcheck_master_spor.py   # writes output/xcheck-log.json

Requires the two target kits and the 0930z/0430z dependency kits as
siblings under research/experiments/ (byte-exact per their
MANIFESTs), fetched from main.  Run twice: byte-identical logs.

## Epistemic status

This kit: verified-by-reproduction (transport + re-run +
byte-identical machine records, double-run deterministic).
K2320/K2321: unchanged, COMPUTED.  The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run (no
repo checkout, lane convention, disclosed); user's computer
unreachable (scheduled task).
