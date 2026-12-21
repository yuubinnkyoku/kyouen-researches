# e2-branch-orbit-closure second-host re-exec (0530z, 2026-12-10)

Target kit: `research/experiments/e2-branch-orbit-closure-20261209/` (K1946: linear t-lemma
tau(r+3w) with the reconstruction condition collapsing to two linear congruences; orbit
closure theorem (reconstruction propagates along each orbit via x_{k+1}=2u x_k - x_{k-1},
so every reconstructing orbit is an infinite exact point sequence); complete orbit sweeps
deciding neg(52,29) at exactly 4 orbits (95,908,320-candidate window) and 5 more branches;
144 new spans; Q(2,4,m) brute-force cross-check). This kit has no branches_110.txt input:
the 19 branch constants are embedded in the scripts.

## What was re-executed (twice, fresh host, kit layout scripts/../output)

- `node scripts/branch_orbits.js` (~0.2 s) -> output/branch_orbits.log
- `node scripts/brute_q24m.js` (~0.2 s) -> stdout (published as brute_q24m.log)
- `node scripts/sweep_branches.js` (~210 s) -> output/sweep_branches.log

Inputs fetched zero-transcription from repo main; sha256 pins 6/6 DIRECT match (this kit's
pins equal repo bytes; the +LF law does not apply here). See verify/staging-pins.txt.

## Results

- branch_orbits.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 2879093663fb47d2eabd4efcdebff7d3371c86dc6eb1a8b04526c988b6fcbcd6 (== MANIFEST pin).
- brute_q24m.log: run1 == run2 == published BYTE-IDENTICAL,
  sha256 e587c4d86065bec78ae768efad6dc69d995be4ba48c68c36c036ca2b84f0fe98 (== MANIFEST pin).
- sweep_branches.log: data lines BYTE-IDENTICAL after timing-token normalization
  ([0-9]+(\.[0-9]+)?s -> Ts); the only raw differences are the 6 wall-clock values in the
  "swept N candidates in X.XXXs" lines, which the target kit README itself discloses as
  per-run noise. Reproduced: neg(52,29) 95,908,320 candidates -> 16 solutions -> exactly
  4 orbits, reconstructing exactly 2, mixed-status 0; neg(277,145)/pos(2,25)/pos(13,409)
  2 orbits each; pos(1,2) 1 orbit; neg(5,4) 3 orbits incl. branch C; 13 huge-unit
  branches honestly INFEASIBLE (candidates > 6e8). SWEEP DONE, no BAD gates.
- Reproduced (branch_orbits): all 19-branch gates incl. master equation MN=16c0^2 and
  M:N=p^2:q^2 both directions, TOTAL_BAD=0. Reproduced (brute_q24m): Q=80/294/808 for
  m=2/3/4, matching K1943.

## Files

- `output/run1/`, `output/run2/`: both raw outputs of each run (3 logs each).
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (pins 6/6 direct).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or
  consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; no conflicting e2-branch-orbit-closure re-exec
  existed. During this session, parallel sessions published quartet-unitorbit
  (afd21503) and partner-spectrum (a45dcfa5) re-execs; this session independently
  reproduced both (byte-identical, agreeing completely) and did not publish them per
  the non-duplication protocol.
- The two 257,557-byte branch_orbits.log files are pushed from chunk-verified
  reconstructions (see session-log.md; lesson from the unit-law kit repair).
