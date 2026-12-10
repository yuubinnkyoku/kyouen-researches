# e2-quartet-master second-host re-exec (0444z, 2026-12-10)

Target kit: `research/experiments/e2-quartet-master-20261209/` (K1952: quartet master identity
18·p₁q₁·p₂q₂ − s₁²·s₂² = 9·G₁² + Pell family theorem s²−10t²=4, the root of the quartet
sub-series whose partner-orbits and unitorbit kits build on it). Input: the K1947 110-branch
table (sha256 e9935149..., same original bytes as the validity-criterion kit re-executed at
0433z this session).

## What was re-executed (twice, fresh host, kit layout scripts/../output)

- `node scripts/quartet_master.js` (~0.1s) -> output/quartet_master.log
- `T_MAX=50000000 node scripts/seed_search.js` (~220-250s/run) -> output/seed_search.log
  (T_MAX is read from process.env, default 300000; the published log header records
  T_MAX = 50000000, which this re-exec matches.)

Scripts resolve input/output relative to `__dirname`; the kit directory layout
(scripts/ + ../output/) is required. Inputs fetched from repo main, git blob verified 6/6,
sha256 pins 6/6 DIRECT match (this kit's pins equal repo bytes; the +LF law of the 79ba75b5
kit does not apply here).

## Results

- quartet_master.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 98e604105139670c4167a73776df8dd27ee15db7524236e372339d54b7e4a430 (== MANIFEST pin).
- seed_search.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 dfdf1c6f7ab8c0fd8997487373544ef45808887c6f46aa218c39a4457bee4b23 (== MANIFEST pin).
- Reproduced: S1 tau formula 110/110; S2/S3/S4/S5 identity chains and table agreements;
  S6 exhaustive search of 2352 ordered neg-neg pairs -> exactly 7 master-identity hits
  (known 4 + NEW 3); S6b Pell-type reformulation 7/7; S7 Pell family n=0..6 with the two
  beyond-census predictions on-branch; TOTAL_BAD=0 / QUARTET_MASTER_PASS.
  seed_search: 32 eligible pair-2s brute-forced to t<=50,000,000 -> 8 seeds (known 7 +
  family n=5 rediscovery), no new seeds, TOTAL_BAD=0 / SEED_SEARCH_PASS.

## Files

- `output/run1/`, `output/run2/`: both raw outputs of each run.
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (git blob 6/6, pins 6/6 direct).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or consumed;
  WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; no conflicting e2-quartet-master re-exec existed.
