# n11 185th gate-esc battery kit third-party xcheck, second vantage (1330z, 2026-12-16)

Third-party xcheck of the published 1250z gate-esc battery kit
(`research/experiments/n11-185th-gateesc-1250z-20261216`, claim 2b3068f3,
r3310/r3326 GATE-cap escalation). Session: 1330z long-lane. All layers PASS:
**XCHECKGATEESC1330Z_OK PASS=14 BAD=0**, 4 executions byte-identical
(sha256 657a029856ee1d36a9d3e8175fba210293ec6f14fff563aa54176bc0a725f084).

## Overlap disclosure (protocol: 0840z/0855z precedent)

The 1305z session published its own third-party xcheck kit
(`n11-185th-gateesc-xcheck-1305z-20261216`, commits 00bc67fc/8de283ac/
6d389921, 13:39-13:40Z) while this session (started 13:32Z) was already
running the same xcheck independently; that kit published first. Both kits
were produced without knowledge of each other's run. All shared facts agree
(X0 41/41, verifier rerun byte-identical b9517193..., claim-before-measure,
mutation detection, cold re-measure EXACT); zero conflicts. Per the
0840z/0855z double-publication precedent both are kept as independent
vantage/corroboration. Non-duplicate layers of THIS kit: (a) XR uses the
battery's full 4 fresh-cold passes per row (1305z used 2 per row), i.e. a
complete independent replication of the 4/4 node-exact pass structure;
(b) X2 is a direct byte comparison of the GitHub-published kit files against
the live mount (25 files fetched from main and cmp'd with the bank/lane/
indefesc-bank), complementing 1305z's mount-staged X0; (c) different
mutation set (claim-hash mutation in battery.log vs their done-marker
mutation).

## Layers

- **X0** Published-kit MANIFEST re-hash on a fresh GitHub fetch: **41/41
  sha256 match, BAD=0**. The ten 0-byte `.err` files are not fetchable via
  the GitHub API (0453z precedent); they are recreated empty and covered by
  the `e3b0c442...` pin in the published MANIFEST.
- **X1** Published verifier `verify_gateesc_1250z.py` rerun 3x on the fetched
  stage: all three runs rc=0 and **byte-identical to the published
  `output/verify-run{1,2,3}.txt`** (sha256
  `b9517193f4ff964cc9cb5e11adb79ac4e33dbe8c0a86ea4ec5ed56b227039595`,
  GATEESC1250Z_OK checks=53 BAD=0), including the mount layers
  (F-lane-done-untouched, F-bank-bin-pin, F-bank-third-pin).
- **X2** Published evidence vs live knowledge mount: **25/25 byte-identical**
  (15 bank outputs, 2 lane `.done` raws still `0 30000000 30000000 indef`,
  2 bank input pins, 6 indefesc-bank third outputs).
- **X3** Claim-before-measure: claim commit 2b3068f3 author date
  **2026-12-16T12:57:59Z** (github_app.get_commit, recorded in
  `evidence/claim-commit.json`) < battery launch 12:58:48Z
  (battery.log first GATEESC1250Z_START). Claim message states the
  prediction bands (r3310 ~35.0-36.7M, r3326 ~30.1-31.6M); measured
  35,015,097 and 30,494,320 are both in band.
- **XM** Mutation tests on scratch copies (published kit untouched):
  r3326 pp1 node digit, battery.log claim hash, k18cal field -> **3/3
  detected** (rc=1, BAD lines emitted; m1=2, m2=2, m3=1 bads).
- **XR** Cold re-measurement (strongest layer): this turn the upgraded
  execution environment could read and execute `host_bin` (pin
  `36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb`,
  staged copy verified). `scripts/remeasure_gateesc_1330z.sh` ran in a
  scratch dir (mount bank never written): k18cal 2 fresh-cold passes @15M
  (`88,0,15000000,2,2794769` 2/2) + r3326 4 passes @40M + r3310 4 passes
  @40M, 13:40:13Z-13:50:09Z, 2 parallel row workers.
  **All 10 passes node-exact vs the bank outputs** (fields 1-8,10-11
  identical; only wall-time fields differ): r3310 `91,0,40000000,1,35015097`
  4/4, r3326 `99,0,40000000,2,30494320` 4/4, all `.err` empty. This is the
  third independent vantage on the gate side (battery measurement, kit
  publication, this cold re-measurement); the third side already has two
  independent vantages (1155z battery, 1230z cold re-measurement EXACT).

## Environment disclosure

At session start the lightweight environment had `host_bin` dirent-only
(open() ENOENT, all four mount copies probed); the upgraded execution
environment restored full read/exec access, which made both the X1 mount
layers and the XR re-measurement possible. The 1250z publisher session ran
in a binary-readable container; this xcheck ran in a different, independent
container. Re-measured wall times (120-155 s per 40M pass, 2 parallel
workers) are slower than the battery's (61-84 s single-worker); wall fields
are excluded from all node-exact comparisons.

## Reproduction

`scripts/xcheck_gateesc_1330z.sh <fetched-kit-stage>` re-runs X0/X1/X2/X3/XM
and re-checks the recorded XR outputs in `output/remeasure/` against the
live mount bank; it prints `SUMMARY XCHECKGATEESC1330Z_OK PASS=14 BAD=0`
and writes `x1-verifier-rerun*.txt` / `m*.txt` into its `output/` dir.
`scripts/remeasure_gateesc_1330z.sh` is the re-measurement driver as run.

## Epistemic state

Verdicts are NOT consumed; the 185th lane rows remain adoption-pending
scratch; result=1/2 is a per-row df-pn engine result, not a board verdict.
The 11x11 empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout; standing disclosure). Owner PC unreachable (scheduled task run).
