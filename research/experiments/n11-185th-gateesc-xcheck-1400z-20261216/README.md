# n11 185th gateesc battery kit — third-party xcheck, 4th/5th vantage (1400z, 2026-12-16)

Session instance: started 13:32Z, in parallel with another 1330z instance
(published `n11-185th-gateesc-xcheck-1330z-20261216` at 13:54-13:55Z). To avoid
a directory collision this kit is labelled **1400z** (publication window);
all measurements were taken 13:33-13:55Z. Target:
`research/experiments/n11-185th-gateesc-1250z-20261216` (1250z session,
commits f75db108/aed5bc46/95e9da99, claim 2b3068f3).

**Result: XCHECK1330Z_OK (script summary string as executed) — all layers
PASS.** This session independently reproduced every core layer and adds
non-duplicating layers: two separate full cold re-measurement runs (20
fresh-cold gate passes total), end-to-end execution of the published xcheck
script, the 1250z log-fix verification, and an X5 current snapshot (published
separately as `n11-x5current-1400z-20261216`).

## Overlap disclosure (0840z/0855z precedent)

Two other sessions published xcheck kits of the same target while this session
ran independently, without knowledge of each other:

- **1305z kit** `n11-185th-gateesc-xcheck-1305z-20261216` (00bc67fc/8de283ac/
  6d389921, 13:39-13:40Z): X0 41/41, verifier rerun byte-identical, 5-run
  re-measure (2 passes/row), mutation tests.
- **parallel 1330z kit** `n11-185th-gateesc-xcheck-1330z-20261216`
  (8e13a68b/a80ab3a1/b0aec60e/c122de95, 13:54-13:55Z): X0/X1/X2/X3/XM + full
  4-pass/row cold re-measurement (2 parallel workers).

All shared facts agree across all three kits (X0 41/41, X1 sha256 b9517193…
byte-identical to published verify-runs, claim-before-measure 12:57:59Z <
12:58:48Z, mutation detection 3/3, cold re-measure EXACT); **zero conflicts**.
Per the 0840z/0855z double-publication precedent all are kept as independent
vantages. With this kit the **gate side @40M has five independent measurement
vantages** (1250z battery; 1305z 2-pass/row; parallel-1330z 4-pass/row; this
session's manual driver run and official script run, 4-pass/row each,
sequential single-worker) and the third side has two (1155z battery; 1230z
cold re-measurement, all 9 runs EXACT).

## Layers (this session)

| layer | what | result |
|-------|------|--------|
| X0 | sha256 re-hash of all 41 MANIFEST-listed files, fresh fetch from main @ dc0e22d2 | PASS=41 BAD=0 (10 empty .err recreated 0B, all e3b0c442) |
| X1 | verify_gateesc_1250z.py rerun x3 on the fetched stage | 3x byte-identical, sha256 b9517193… == published verify-run{1,2,3}, GATEESC1250Z_OK checks=53 BAD=0, rc=0; mount layer F ran (lane .done untouched `0 30000000 30000000 indef`, bank bin/third pins OK) |
| X2 | evidence vs live mount byte-comparison (37 pairs) | PASS=37 BAD=0: kit output == gateesc bank output (25 files incl. .err), lane-raws == live 185th lane .done (2), inputs == bank AND lane input (4), indefesc-thirds == 1155z bank (6) |
| X3 | claim ordering (GitHub API; evidence/claim-commit.json) | claim 2b3068f3 committer date 12:57:59Z < battery GATEESC1250Z_START 12:58:48Z; claim file bands r3310 ~35.0-36.7M / r3326 ~30.1-31.6M match verifier PRED_BAND constants |
| XR-1 | cold re-measurement, manual driver (`output/remeasure/`, setsid background, 13:38:48-13:47:59Z, single worker) | 10/10 node-exact: k18cal x2 @15M `88,0,15000000,2,2794769`; r3326 x4 @40M `99,0,40000000,2,30494320`; r3310 x4 @40M `91,0,40000000,1,35015097`; keys echo 1189236174649032704:64 / 1154346471676444704:0; .err all empty |
| XR-2 | cold re-measurement, official script run (`output/xr-official/`, 13:50-13:57Z, single worker) | 10/10 node-exact, identical values to XR-1 |
| MUT | mutation tests x3 on scratch copies | 3/3 detected (r3326 node digit, k18cal node digit, r3310 esc.done cap), verifier rc=1 each |
| SCRIPT | the published `scripts/xcheck_gateesc_1330z.sh` executed end-to-end | `output/official-run.log`: X0 41/0, X1 3x byte-identical, X2 37/0, XR 10/0, MUT 3/3, **SUMMARY XCHECK1330Z_OK** |

The script file keeps its as-executed name and summary string (`1330z`): it
was written and run before the parallel-instance collision was discovered;
publishing it byte-as-executed preserves exact reproducibility of
`official-run.log`.

## Headline (unchanged by this kit, now multiply verified)

r3326: gate result=2 nodes=30,494,320 vs third result=2 nodes=36,263,631 —
CROSS_IMPL_AGREE. r3310: gate result=1 nodes=35,015,097 vs third result=1
nodes=42,089,949 — CROSS_IMPL_AGREE. 185th lane 56/56 rows two-impl.
**Adoption of the lane verdicts remains chain-owner-only.** Verdicts are NOT
consumed; rows remain adoption-pending scratch; result=1/2 is a per-row
engine result, not a board verdict. **The 11x11 empty board is UNKNOWN.**

## Side verifications (same session)

- **Log-fix verification (LOGFIX_OK, unique layer)**: the 1250z session log
  `research/log/2026-12-16-n11-185th-gateesc-1250z.md` was accidentally
  REPLACED by the addendum push 908c25f9 (5,166-char body lost, only the
  2,175-char addendum remained); the fix commit 7115f5a0 restored the original
  body byte-identically (fixed.startswith(orig) == True) and appended the
  addendum as `"\n---\n\n" + broken-push content verbatim`. Restoration
  complete and lossless. Evidence: `evidence/logfix-*` (sha256: orig
  c21b3c45…, broken bbf689c1…, fixed c6357d9a…).
- **Fleet observation (read-only)**: all five resumed lanes progressed during
  the xcheck: 8247 (222nd) r2604 gate @15M 13:38-13:40Z, 8816 (184th) r2636
  third done 13:39Z, 10237 (223rd) r3085 done 13:32Z (lane silent after
  13:32:50Z; resume-2 claimed by another session as c5f469ba 13:56:48Z — not
  this session), 4725 (175th) r2378 gate 13:37Z, 6239 (221st) r2483 third
  13:38Z.
- **X5 current snapshot** published separately as
  `n11-x5current-1400z-20261216` (walk 13:52Z, 6,882 markers, +97 since
  12:33Z all attributed, 0 gone, forward-side open set unchanged at 4
  qualifying groups, 0 exclusions).

## Reproduction

```sh
scripts/xcheck_gateesc_1330z.sh <fetched-kit-stage> <scratch-dir>
```

Fetches expected: the 42 published kit files from main (0-byte .err files must
be recreated empty; GitHub API cannot return empty content — 0453z precedent).
The script re-runs X0/X1/X2/XR/MUT and prints `SUMMARY XCHECK1330Z_OK` on
success (XR takes ~9 min single-worker). X3 is recorded in
`evidence/claim-commit.json`.

## Epistemic state

11x11 empty board UNKNOWN (unchanged). Verdicts not consumed. 40M caps are
outside the pinned 15M/30M protocol (indef100m ladder precedent extension);
the chain-owner may reject them as two-impl evidence; the lane's own raws are
immutable. check.py/build.py not run (no repo checkout; convention disclosed).
PC unreachable (scheduled task run; mount used read-only; bank/lane untouched
— all re-measurement in scratch).
