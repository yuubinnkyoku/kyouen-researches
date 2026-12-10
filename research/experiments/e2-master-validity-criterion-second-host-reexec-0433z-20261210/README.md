# e2-master-validity-criterion second-host re-exec (0433z, 2026-12-10)

Target kit: `research/experiments/e2-master-validity-criterion-20261209/` (K1973/K1974: the
unified master-validity criterion theorem's machine verification + K1956 erratum machine core).
This is the criterion layer directly on top of the e2 chain root (K1944, re-executed at 0428z
this session) and the K1947 big census (re-executed at 0410z): it consumes the 668-point
census log and the 110-branch table as sha256-pinned inputs and verifies the unified criterion
C | (r+3w) on all 668 rows, the pos(2,1) Pell(10) complete in-grid classification, the K1956
erratum, and the neg(5,4) trichotomy.

## What was re-executed

`node scripts/master_validity_criterion.js` — single deterministic script (no timestamps,
fixed iteration order, BigInt only), twice, on a fresh host (Vibe sandbox, node v22.23.5).
The script internally re-verifies its input sha256 pins at runtime (S0), so a passing run also
re-certifies the fetched inputs (census ef6249ba..., branches e9935149...).

Inputs fetched from repo main, git blob verified 5/5, sha256 pins 5/5 DIRECT match (no +LF
adjustment: this kit's pins equal repo bytes; the +LF law found for the 79ba75b5 kit does not
apply to this differently-authored kit).

## Results

- run1 == run2 == published run1.log/run2.log: BYTE-IDENTICAL, no normalization needed.
  sha256 91c7b1a802c36d3225284c4f7857d822d5823c7c060fc0754a66c8f9be27eca3 (== MANIFEST pin).
- 9211 assertions, RESULT: ALL PASS, reproduced including:
  - S1: 110/110 branch equations, a+c=9b identity, M:N recompute (pos(823021,1537) one-digit
    printed error documented as in the original).
  - S2: 668 rows unique-match, genuine circles D=0, in-grid, span recompute (max 515,376,118).
  - S3: unified criterion C | (r+3w) 668/668, closed-form d2, K1946 L1 conditions.
  - S4: pos(2,1) Pell(10) k=0..5 in-grid exactly, 44-row set equality, independent
    |r|<=44,000,000 sweep finding exactly 22 points, k=6..15 out-of-grid 80 circles D=0
    (no master obstruction at any k).
  - S5: K1956 erratum core (eps^5=(12484830,39480499); printed 12498330 fails r^2-10w^2=1).
  - S6: neg(5,4) trichotomy, |w|<=33,073,696 sweep 58 points, 76-row set equality,
    flip dichotomy 36/76, chain span anchors.
  - S7: 110-branch criterion table + K1946 anchors.

## Files

- `output/run1/run1.log`, `output/run2/run2.log`: raw run outputs.
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (git blob 5/5, pins 5/5 direct).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or consumed;
  WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; no conflicting e2-master-validity-criterion re-exec
  existed at push time.
