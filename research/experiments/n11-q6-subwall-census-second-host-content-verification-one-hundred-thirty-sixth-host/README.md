# n11 136th host kit 6: second-host content verification of four-row-q6-subwall-census-20261205

Experiment date: 2026-12-05. Long-term lane, 136th host execution,
sixth kit of the session. Audit-only profile (no compiler toolchain,
no git binary, direct network 403, node + python3 only, GitHub via
the connector API; cgroup 1-core CPU quota and ~1 GB memory limit).
This kit re-runs the experiment's own published deterministic
counters on this host; no new measurement is claimed beyond that.

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed, all rows are adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## Target

The parallel fast lane's experiment four-row-q6-subwall-census-
20261205 (commits 88b8e478 + cb5395ff, K1711), whose 65 window
blobs this session's kit 5 already fetched, git-blob-sha1-verified
(65/65) and audited structurally. Kit 6 verifies the experiment's
CONTENT on a second host, three independent ways.

## Work and findings

- [0] checksums.txt is itself pinned (sha256 + git blob sha1, the
  latter identical to kit 5's pin); its 57 sha256 entries are all
  exact and cover the 57 experiment files exactly; the 4 dump
  lines are well-formed. Observation: the '# non-published
  full-solution dumps' comment line appears twice in the
  published bytes (cosmetic, sha-pinned).
- [1] Every published number matches the embedded expectations:
  12 single census cells (m=6: 11,856/5,230/748/10/0; m=7:
  47,420/67,652/32,550/4,112; m=8: 204,524/615,678/538,512), 4
  perm-split sums (N(9,19)=5,109,138, N(10,19)=9,077,776,
  N(12,19)=711,196, N(13,19)=51,996), 21 calibration cells
  (previously published K1662/K1698/K1699 values), 15
  independent-census cells (N and S), 13 pairverify entries (all
  set_equal true, both directional differences 0), the S(11,19)
  composition (2x14,302,754,261 + 2x13,930,636,470 =
  56,466,781,462), and the shadow-identity arithmetic (prediction
  285,863,802,290; avg addable 5.062448 ~ 5.063; maximal ratio
  6.44e-5 ~ 6.4e-5). Internal consistency holds everywhere
  (arrangement sums, unknown==0, pairs accounting). K1711's title
  numbers and all 9 artifact paths verified on disk.
- [2] Engine re-execution on this host: `node
  scripts/search_mu6_census.js calib` PASS (circle catalog
  17,24,35,46,61,76,95,114,137,162,191 at m=6..16) and census
  reruns of (6,19),(6,15),(7,19),(6,18), each ms-excluded
  deep-equal with the published JSON (rc=3 for the zero-solution
  cell is the engine's documented exit convention).
- [3] Independent-verifier re-execution: indep_census_q6.py full
  reruns of (6,15),(6,18),(6,19),(7,19) from a temp copy (the
  pinned tree is never touched), N/S exactly matching the
  published indep_full_results entries (e.g. N=11,856 S=115,576
  at (6,15); N=4,112 S=5,264 at (7,19)).
- [4] Negative controls: tampered file bytes (sha256), tampered
  expected value, tampered parsed census, no-op replace guard.

Kit script run twice: both rc=0, FAILURES: 0, stdout byte-identical
(md5 `18f15947202ee2267ec072169edce76e`, 24 lines, ~5 s per run).

## Honest disclosures

- During assembly, an early manual indep run from inside the
  mirrored scripts/ directory created a `__pycache__/` directory
  in the mirror (untracked pollution, no pinned byte affected). It
  was removed and the checksums re-verified 57/57 exact; the final
  kit script runs the verifier from a temp copy precisely to avoid
  this, and its coverage check excludes `__pycache__`/*.pyc.
- The indep script appends to `../output/indep_full_results.jsonl`
  relative to its CWD; run from any directory without a sibling
  output/ it prints the census line and then exits 1 on the append.
  The kit script uses the scripts/+output/ temp layout so the
  rerun exits 0 cleanly.
- Engine census exit code 3 means "zero solutions" and 4 would
  mean "unknown > 0"; only rc=3 for (6,19) was observed, as
  expected.
- The m=10 s19 pairverify gap disclosed by the lane (OOM on the
  2.55M-solution dump) remains open; this kit does not close it.
- The re-executed cells are the small ones (m=6,7); the large
  perm-split cells (m=9..13) are verified at data level and via
  the lane's own pairverify/dump evidence, not by full re-run here.

## Reproduce

```
python3 research/experiments/n11-q6-subwall-census-second-host-content-verification-one-hundred-thirty-sixth-host/scripts/verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py <repo-root>
```

Requires node and python3 in PATH. Expected: rc=0, `FAILURES: 0`,
stdout byte-identical to `output/content-verification.txt` (md5
`18f15947202ee2267ec072169edce76e`, 24 lines; the engine ms fields
are excluded from all comparisons and the stdout carries no timing).
