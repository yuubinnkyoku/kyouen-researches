# e2-master-equation-branches second-host re-exec (0428z, 2026-12-10)

Target kit: `research/experiments/e2-master-equation-branches-20261209/` (K1944, commit 79ba75b5,
2026-12-09). This is the ROOT of the whole e2 chain: the E2 master equation + Pell branch
classification that every later e2-* kit (wcensus span16m, quartet, partner spectrum, ...) builds on.
A second-host byte-level reproduction of this kit closes the root of the chain's independent
verification, complementing the already-closed e2-wcensus-span16m downstream re-exec (0410z).

## What was re-executed (full pipeline, twice, on a fresh host)

Scripts fetched from repo main @71bcc91b, git blob sha1 verified against fetch metadata (6/6 OK).
Published outputs fetched from the same commit, git blob verified (6/6 OK).

| stage | invocation | published output |
|---|---|---|
| census | `node scripts/e2_census_big2.js 60000` | output/e2_census_60000.log (208 pts, ~120s) |
| verify | `cp census.log /tmp/census60.log; node scripts/e2_master_verify.js` | output/e2_master_verify.log (T1-T5 all PASS, 106 (w,r) classes) |
| w-census | `node scripts/e2_w_census.js 1000000 2000000` | output/e2_w_census_1m.log (420 pts, 1333608 divisor-square tests) |
| branch table | `node scripts/e2_branch_table.js e2_w_census_1m.log` | output/e2_branch_table_1m.log (212 classes from 420 points) |
| sporadic x | `node scripts/e2_sporadic_scan.js 1000000 <37 roots>` | output/e2_sporadic_scan_x.log (~21s) |
| sporadic y | `node scripts/e2_sporadic_scan_y.js 1000000 <37 roots>` | output/e2_sporadic_scan_y.log (~22s) |

The 37 sporadic roots are read from the published log headers:
204,240,294,462,648,834,1134,1254,2835,3684,4085,6319,8556,8829,9114,9882,10920,11346,11395,
12228,12738,13392,17544,19614,23268,19,721,1039681,2958984,18,36,72,108,684,1368,8658,17316.

Host: Vibe upgraded sandbox, fresh environment, node v22.23.5. The sandbox was reset by an
infrastructure error mid-session; all staging was rebuilt from blob-verified fetch artifacts and
both runs were executed entirely after the reset (the pre-reset partial run was discarded).

## Structural finding: the MANIFEST "+LF" law

The original kit's `MANIFEST-sha256.txt` pins do NOT equal sha256 of the repo file bytes.
For all 12 files of the original kit (6 scripts + 6 outputs), empirically:

```
MANIFEST pin = sha256( repo bytes + final LF )
```

That is: the repo copies lack the final trailing newline that the scripts actually emit, and the
original MANIFEST pins record the TRUE pre-push script stdout. This session's re-exec confirms the
law from the producing side: the three timing-free outputs reproduced byte-exactly to
`published + LF`, and their raw sha256 EQUAL the original MANIFEST pins exactly:

- e2_master_verify.log  c3ee11cf558bf93b1eb2993acbae44db5067ff41b0d4ba2f3d2402010d589426
- e2_w_census_1m.log   6e0094933b62c644622d6d1f51408ca99d6eb5d564ffd982e79f9bb8aff6a688
- e2_branch_table_1m.log 3a64309fbaf901cc03674c08971dcbc0dbf38eeac370b7968359ae984e53e65d

Consequence for auditors: when pin-checking the ORIGINAL kit files against its MANIFEST, append a
single LF to the fetched bytes before hashing (see verify/staging-pins.txt, 12/12 OK under the law).
This law is expected to apply to other kits published by the same authoring session; it is a
push-pipeline artifact, not a content corruption (repo bytes are a strict prefix of the pinned bytes).

## Results

- run1 == run2: byte-identical for the 3 timing-free outputs; timing-token-only diffs for the
  3 outputs that embed wall-clock timings (census pass1/elapsed, per-root [N.Ns], total).
- run1 == published+LF: byte-exact for the 3 timing-free outputs; timing-normalized identical
  for the 3 timing outputs (normalization: `[0-9]+\.[0-9]s` -> `Ts`).
- All semantic content reproduced: 208 census points, span table, 78 root-pair lines,
  T1-T5 all PASS (involution, master disc identity+square, MN factorization, companion closure,
  branch-C Pell-9 chains S1/S2 x 5 steps), 106 (w,r) classes, 420 w-census points,
  1333608 divisor-square tests, 212 branch classes, sporadic scans 0 NEW beyond span<=30000
  on all 37 roots in both d3 and d2 directions.

## Files

- `output/run1/`, `output/run2/`: the six outputs of each run, raw bytes as produced.
- `verify/determinism-check.txt`: full comparison protocol and raw sha256 table.
- `verify/staging-pins.txt`: input fetch integrity (git blob 12/12) and the +LF pin law check.
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. This kit advances proof infrastructure only; no verdict is claimed
  or consumed. WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; work done via GitHub API fetch/push only).
- The user's computer (mount) was unreachable this session (scheduled task without desktop app).
- Parallel-session protocol: latest main re-fetched before this push (HEAD moved 71bcc91b ->
  e81466d4, an unrelated e13 kit); no conflicting e2-master re-exec existed at push time.
