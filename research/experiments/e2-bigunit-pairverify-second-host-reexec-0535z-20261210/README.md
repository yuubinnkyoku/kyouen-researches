# e2-bigunit-pairverify second-host re-exec (0535z, 2026-12-10)

Target kit: `research/experiments/e2-bigunit-pairverify-20261209/` (K1950: necessity of
D_lo≡1 (mod 3) for same-field pairs proved universally + machine-verified; Phi parameter
action theorem; explicit mod 3/9/27 death certificates for all 101,429 D_lo≡0 branches;
the K1948 14 pairs 14/14). The kit has no MANIFEST (author-side environment resets; see
its README history), so the re-exec covers the re-executable subset that exists in the
repo: `necessity_scan.js` v3 (the heavy probe_periods.js / bigunit.js / pair2_mod.js and
their outputs were lost in the author's OOM resets and are not in the repo; their
recorded values survive only in the target README).

## What was re-executed (twice, fresh host)

- `node scripts/necessity_scan.js 1000` (~3.5-4.5 s) -> stdout + stderr capture

Inputs fetched zero-transcription from repo main; git blob gate applied;
branches_110.txt / common.js byte-identical to the copies gate-verified in tonight's
e2-unit-law-span-lucas re-exec (e9935149... / 926350c4...). See verify/staging-pins.txt.

## Results

- necessity_scan_n1000.log: run1 == run2 == published with only the final
  "done in <X>ms" wall-clock line differing; all 21 data lines RAW-IDENTICAL.
  Reproduced: 456,286 branches / 152,095 distinct neg all Phi-pairs; 101,429
  D_lo≡0 (mod 3) branches all point-dead by explicit modular certificate, 0
  failures; g'=9 with D_lo≡2: 0; Phi identity 152,095 + 304,191 ok, 0 FAIL;
  12 DEAD-CERT samples identical; S5 14/14 pairs; S1 114,288 pos-neg ratio-9 pairs;
  Phi always flips type.
- progress log: data line raw-identical (456,286 distinct / 292,714 param-dupes /
  2,000 square-D / 250,000 invalid); ms value and node PID are environment noise
  (the published copy contains the author's own PID - same capture convention).
- Both runs exit 0.

## Files

- `output/run1/`, `output/run2/`: raw stdout+stderr of each run.
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity + scope disclosure.
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or
  consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; no conflicting e2-bigunit-pairverify re-exec
  existed.
- SCOPE: pair1 exact-unit (675,973-digit u agreement) and pair2 8-prime modular
  verifications remain single-host records (scripts lost in the author-side resets,
  not in the repo); they are NOT covered by this re-exec.
