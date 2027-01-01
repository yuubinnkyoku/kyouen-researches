# caps-m4row-zerosdiag-20270101

Corollary DIAG-ZEROS (K8449): reading the K8446 DKZ-EXACT structural-zero
block along the frontier-scan diagonal a = k + j gives exact zero
statistics for every deep sweep.

For all integers v >= 1, j >= 6, with q = floor((j-1)/v):

  (i)   d_k(0)|(k+j, v) = 0 for all 0 <= k <= q          [proved, from K8446 (i)]
  (ii)  d_{q+1}(0)|(q+1+j, v) = NumL_a(q+1+j, q+1, v) > 0
        [proved: the cell k = q+1 is exactly the T0+1 cell of its own
        board since T0(q+1+j, v) = q; K8446 (ii) collapse + (iii) W*Q > 0]

Consequences for v=3 sweeps (k_lo = 10): n_zeros >= floor((j-1)/3) - 9 and
zeros_max >= floor((j-1)/3) are theorem-guaranteed lower bounds; the
recorded deep sweeps j in {455, 482, 509} attain equality (no extra zeros),
which is a finite observation (K8446 says nothing about k >= T0+2 on the
same board). Practical integrity check: a sweep whose n_zeros differs from
floor((j-1)/v) - k_lo + 1 has an implementation bug.

Status: **(i)/(ii) proved** (formal consequence of the universal theorem
K8446); "no extra zeros" is finite-observed only.

## Files

- `scripts/engine.py` - gold-standard NumL_a / diff engine, byte-identical
  to the published caps-m4row-dkzexact-20270101 kit engine (sha256 f92c0050...).
- `scripts/probe_zerosdiag.py` - deterministic census generator; writes
  `output/zerosdiag_census.json`.
- `output/zerosdiag_census.json` - census (G1..G5 gates, 9,097 checks).

## Reproduce

    python3 scripts/probe_zerosdiag.py    # violations must all be 0

## Gates

- G1 zeros block (i) on lattice v in {1,2,3}, j in [6,80]: 5,956 checks, 0 violations.
- G2 T0+1 cell (ii) collapse + positivity (lattice minimum 46,080 > 0):
  225 checks, 0 violations.
- G3 no-extra-zeros window [q+2, q+10) (finite observation):
  1,800 checks, 0 violations.
- G4 sparse extension j in {100,200,300}, v in {1,2,3}: 1,110 checks, 0 violations.
- G5 recorded sweep constants (455,142,151)/(482,151,160)/(509,160,169):
  6 checks, 0 violations.

## Claims discipline

- Universal (all v >= 1, j >= 6): (i) and (ii) - proved corollaries of K8446.
- Finite/observed: absence of zeros beyond the block (G3, and the equality
  part of G5), all census numbers.
