# n11 185th gate-esc battery — third-party xcheck + independent re-measure (1305z, 2026-12-16)

Independent third-party verification of the 185th class-14102 lane
complete-INDEF rows r3310/r3326 gate-cap escalation battery kit
`n11-185th-gateesc-1250z-20261216` (1250z session, claim 2b3068f3
12:57:59Z, kit commits f75db108/aed5bc46/95e9da99, log cbba66a3).
No 1250z verifier logic is trusted on faith: the verifier was
re-fetched, re-hashed, re-run, and mutation-tested; the battery's
headline measurements were additionally re-measured from scratch
with the pinned binary (XR below).

## Result

**XCHECK1305Z_OK**: X0 37/37 staged + 4/4 GitHub-only files match the
published MANIFEST; verifier rerun 3x byte-identical with the
published verify-runs (sha256 b9517193...), `GATEESC1250Z_OK
checks=53 BAD=0`, rc=0, stderr empty; claim-before-measure PASS;
mutation tests 3/3 detected; cold re-measure 5/5 runs EXACT
(fields 1-8,10; wallS excluded).

| layer | coverage | result |
|-------|----------|--------|
| X0 fetch integrity | 37 mount-sourced files (bank output/*, scripts/gateesc_1250z.sh, input/*.input.csv, lane r3310/r3326.done, 1155z-bank indefesc-thirds) re-hashed vs published MANIFEST-sha256; 4 GitHub-only files (README 3459bdd4..., verifier 9e1c0d9a..., verify-run{1,2,3} b9517193...) hash-verified in-sandbox | 41/41 match |
| X1 verifier rerun | `verify_gateesc_1250z.py` (re-fetched, byte-exact 9e1c0d9a...) rerun 3x on the stage incl. mount F-layers | 3 runs byte-identical to published verify-runs (b9517193...), rc=0, stderr empty, `checks=53 BAD=0` (logs `output/my-verify-run{1,2,3}.txt`) |
| X2 stage provenance / non-consumption | stage files were copied from the live 1250z battery bank on the knowledge mount, so X0 doubles as kit==bank byte-identity; lane `r3310.done`/`r3326.done` re-read after the battery | all byte-identical; both .done still `0 30000000 30000000 indef` (verdicts NOT consumed) |
| X3 claim ordering | claim 2b3068f3 committer date 12:57:59Z (get_commit) vs battery START 12:58:48Z (battery.log) | claim-before-measure PASS |
| mutation tests | (1) r3310 pp1 node digit, (2) r3326 done marker, (3) k18cal nodes | 3/3 detected (rc=1: BAD=2/1/1; logs `output/mut{1,2,3}-verify.txt`), clean stage re-run PASS 53/0 |

## XR: independent cold re-measurement (second vantage for the battery headline runs)

Driver `scripts/remeasure_1305z.sh` (scratch dir, bank untouched,
nice 19, REMEASURE1305Z_START 13:22:50Z). Binary re-hashed before
launch (host_bin sha256 36542394eb3f7ab0... matches fleet pin).

| run | published (1250z battery) | this re-measure | verdict |
|-----|---------------------------|-----------------|---------|
| k18cal @15M | 88,0,15000000,2,2794769 | identical (wallS 24) | EXACT |
| r3326 passA @40M | 99,0,40000000,2,30494320 | identical (wallS 215) | EXACT |
| r3326 passB @40M | 99,0,40000000,2,30494320 | identical (wallS 156) | EXACT |
| r3310 passA @40M | 91,0,40000000,1,35015097 | identical (wallS 200) | EXACT |
| r3310 passB @40M | 91,0,40000000,1,35015097 | identical (wallS 218) | EXACT |

The r3310 gate escalation (INDEF@30M -> result=1 @35,015,097 @40M)
and the r3326 gate escalation (INDEF@30M -> result=2 @30,494,320
@40M) are therefore **double-vantage verified** (1250z battery +
this cold re-measure), on top of the 1250z in-battery 4/4
node-exact CROSS_IMPL_AGREE third-side corroboration.

## Process note: transcription near-miss (lesson recorded)

While reconstructing the published MANIFEST locally, a 1-char
transcription error (hex position 33: `b` for `f`) in the
`output/r3310.40000000.pp3.out` entry produced an apparent
MANIFEST-vs-file mismatch. Re-derivation settled it: the GitHub kit
file, the live bank file, and the published MANIFEST all hash to
`43145476aa88c880c8a9e03f3467f160f6b19ba56c127290a3d0e9f73b67f864`.
The published MANIFEST was correct; the error was in the local
eye-transcription. Lesson: never transcribe 64-hex digests through
context; always re-derive them (sha256sum of the fetched/bank file,
or in-sandbox hashing of fetched text). All X0 numbers above are
from re-derived digests only.

## Reproduction

```
# stage the published kit (41 files) from GitHub and/or the live
# bank, then from a copy of this kit:
bash scripts/stage_verify_1305z.sh <path-to-staged-gateesc-kit>   # X0
python3 <staged-kit>/scripts/verify_gateesc_1250z.py <staged-kit> # X1 (3x)
bash scripts/remeasure_1305z.sh                                   # XR (needs host_bin + inputs)
```

## Epistemic status

11x11 empty board: **UNKNOWN** (unchanged). No verdicts consumed;
185th lane r3310/r3326 .done markers still read
`0 30000000 30000000 indef`. `result=1/2` in replay rows is the
per-row df-pn engine result under the stated budget, not a board
verdict. check.py/build.py not run (no repo checkout; n11-lane
convention). Scheduled task; user PC unreachable this session.
