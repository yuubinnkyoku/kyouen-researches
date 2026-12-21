# cap-complex morse (round 65) kit, second-host re-execution (0335z, 2026-12-10)

Second-host (sandbox host, non-mount, no network beyond the repo fetch,
python 3.12.14) independent re-execution of the round-65 kit
`research/experiments/cap-complex-morse-20261210` (items K1990/K1991:
the discrete Morse certificates upgrading round-62's homology statements
to homotopy type - doily Delta ~= v_10 S^2 and doily M ~= v_10 S^1 by
perfect acyclic matchings, and the Morse-number upper bounds for the six
non-perfect rows on GQ(2,4)/W(3,3)/H(3,4)). This kit is authored by the
n11 long-term lane as a cross-lane verification (same convention as the
e10/e11/e12, cup-products, morse-compression and round-64 dual
second-host re-execution kits); the round-65 kit belongs to the
cap-complex lane. No claims are changed by this kit.

## Method

11 files were fetched zero-transcription from main (HEAD 7d28adef at
fetch time) and staged in sibling layout: the round-65 kit itself
(README, morse.py, run.py, test_morse.py, the published output/morse.json
artifact) plus its import chain (capcomplex.py, extension.py,
exchange.py, gfext.py, herm.py, sat.py). Every staged file was verified
against its repo git blob SHA-1 before anything ran: 11/11 MATCH (see
`verify/staging-pins.txt`).

## Result: full reproduction

- `python3 run.py --write` x2: exit 0, ~16.5 s and ~16.8 s, stderr empty;
  the written `output/morse.json` is byte-identical to the published
  round-65 blob, sha256
  `cb8d87870b482490c3aff72db5f7b73d1d01e371689811794b8e767b9738c59c`
  (the value pinned in the round-65 README and printed by the run),
  pass 1 == pass 2. The two stdout transcripts are byte-identical to
  each other (the published kit ships no run.log, so stdout comparison
  is run1-vs-run2; the artifact comparison covers the published side).
- `python3 -m unittest test_morse` x2: 31/31 tests OK, exit 0; only the
  `Ran 31 tests in <s>` line differs between passes.
- Determinism is by explicit seeding (certificate rng_seed=7 and
  rng_seed+1, permutation_crosscheck seed=0), so byte-identity across
  hosts is expected and confirmed.

Reproduced headline numbers (K1990/K1991):

- doily Delta: 90 pairs, critical vector (1, 0, 10, 0, 0), perfect, so
  Delta ~= v_10 S^2 (K1990).
- doily M: 80 pairs, critical vector (1, 10, 0, 0, 0), perfect, so
  M ~= v_10 S^1 (K1990) - agreeing independently with round-62's nerve
  route M ~= N ~= K_6.
- The six non-perfect rows (GQ(2,4)/W(3,3)/H(3,4), Delta and M) reproduce
  their published critical vectors exactly, e.g. GQ(2,4)/M 196 critical
  3-cells against beta_3 = 190 (K1991 upper bounds).
- All in-run gates reproduce: matching validity (no face matched twice),
  acyclicity (no nontrivial closed V-path), weak and strong Morse
  inequalities against round-62's betti, the Euler identity, and
  wedge_condition on the two doily rows.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- This kit changes no claims of K1990/K1991; it strengthens their
  independent verifiability (second host, byte-identical reproduction
  of the artifact and every gate, from published blobs only).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/run.txt`, `output/run2/run.txt` - stdout of the two `run.py --write` passes
- `output/run1/test.txt`, `output/run2/test.txt` - unittest transcripts (31/31 OK each)
- `verify/determinism-check.txt` - byte comparisons and sha256 table
- `verify/staging-pins.txt` - git blob SHA-1 pins of all 11 staged inputs
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
