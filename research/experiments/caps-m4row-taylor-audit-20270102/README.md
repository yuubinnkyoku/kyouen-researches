# caps-m4row-taylor-audit (2027-01-02, 0545z fast lane)

Audit finding + correction check, triggered while building the
row k-2 theorem kit (caps-m4row-rowkminus2-theorem-20270102):
the published `newton_to_taylor` in the T35 kit
(caps-m4row-t35exact-20270102) is BUGGY, but every claim it was
used for SURVIVES the correction.

## The bug

`newton_to_taylor(nc)` in
`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py`
(line 300) converts comb-basis Newton coefficients to Taylor
coefficients using Stirling numbers of the SECOND kind
(recurrence `S[r][c] = c*S[r-1][c] + S[r-1][c-1]`), where the
SIGNED FIRST kind is required:
`comb(w, j) = (1/j!) sum_i s1(j, i) w^i`.  The result does NOT
represent the interpolated polynomial: e.g. values
`[5, 13, 27, 49]` give published Taylor `[5, 34/3, 4, 1/3]`,
which evaluates to `62/3` at `w = 1` instead of `13`
(demonstrated and asserted in the kit, P0a).

Where it was used: the T35 kit's redundant "Taylor certificate"
positivity gates only:
- G3: 35 rows C35_i at base 37 + the (36,35) exception slice,
- G4: 35 S34_i rows and 35 E123_i rows at a = 123,
- G6: 87 shift slices (a = 36..122, off = shift_off(a)).

No theorem statement, exit law, band law or zero set in the T35
kit (or anywhere else) is derived from these Taylor certificates;
the Newton certificates (which are computed by the correct
`newton_from_values`) and the direct exact evaluations carry the
proofs.  `newton_eval` is also documented there: it silently
returns 0 for `a < x0` (the `comb(w, j) if w >= j else 0`
convention); all published kits only evaluated at `a >= x0`, so
no published number is affected by either defect.

## The audit

`scripts/audit_taylor.py` (blob-SHA-pinned import of the
published T35 engine, same provenance convention as the sibling
kits) recomputes the CORRECT Taylor certificates for the exact
same value lists used by the T35 G3/G4/G6 Taylor gates, using
the correct conversion `comb_to_taylor` (`comb(w, j+1) =
comb(w, j)(w-j)/(j+1)`, self-tested against `newton_eval`).

## Result: ALL PASS

All 193 correct Taylor certificates are nonneg (the exception
and all 87 G6 slices strictly positive):

- G3 rows: 35/35 nonneg; exception slice all-positive.
- G4 S34_i: 35/35 nonneg; E123_i: 35/35 nonneg.
- G6 shift slices: 87/87 nonneg.

So every "all-nonneg Newton AND Taylor" claim in the published
T35 kit README is TRUE as stated; only the gate that tested it
was testing the wrong polynomial.  No revision of any published
result is needed.  The row k-2 kit
(caps-m4row-rowkminus2-theorem-20270102) uses its own correct
`comb_to_taylor` and evaluates families everywhere exactly.

Report: `output/audit_taylor_report.json` (byte-identical across
two consecutive runs; 10 fail-closed checks + 193 certificates).

## Files

- `scripts/audit_taylor.py` - the audit (P0 provenance + P0a bug
  demonstration + G3/G4/G6 recomputation).
- `output/audit_taylor_report.json` - PASS report.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
