# Sporadic family symbolic proofs: G1/G2/H/JP/KT/L/M proved (J, N remain computed)

Kit: `parabola-ddim-moment-curve-s0-l3-sporadic-proofs-1040z-20261214`
Session: s0 fast lane, 2026-12-14 1020z continuation (1040z).
Status: PROVED for G1/G2/H/JP/KT/L/M (universal, symbolic,
oracle-complete; no sampling in the proofs).  J and N remain
COMPUTED (K2321 replay + census biconditional).
K item: K2322.  Extends: K2321 (the 9 sporadic residue families),
K2318 (pair-push lemma machinery, reused verbatim), K2315
(MP/Dom/Oracle corner-substitution sign oracle).

## Result

Universal reachability proofs for 7 of the 9 grammar families of
K2321: for every member of G1, G2, H, JP, KT, L, M (on the exact
published parameter domains), the grammar walk from the initial
state W is valid (every intermediate state valid, every step inc
>= 4, so Theorem VIS K2310 applies), reaches exactly the
published family state, and the cumulative inc equals the closed
form.  This upgrades the K2321 status of these 7 families from
COMPUTED (replay + census biconditional) to PROVED (symbolic,
all-parameter).

inc closed forms (proved polynomial identities,
norm_state(final) - norm(W)):

    H   inc = 6ma - 2a^2 + 2a                     (a >= 1, 2a <= 3m-1)
    JP  inc = H(a := (3m-1)/2) + (5m+3)/2           (2a = 3m-1)
    KT  inc = H(a := (3m-2)/2) + (5m+4)/2 + (5m+6)/2  (2a = 3m-2)
    L   inc = 8m+2 + (a-1)(2m+2-2a) + 4  (m = 2a+1; = 2a^2+18a+10 in a)
    G1  inc = 2m + k(8m+4) - 2k^2 - 2k  (m = k+2; = 6k^2+20k+4 in k)
    G2  inc = 8m+2 + k(8m+2) - 2k^2 - 2k  (m = k+1; = 6k^2+18k+10 in k)
    M   inc = 8m+2 + (m-1)(2m+2) + 10m(p-m)  (m <= p <= 5m-3; = -8m^2+8m+10mp)

## Lemma chains (t/s = loop counter, r = family parameter; m symbolic)

- H(a,m): W ->(1,1)-> S_1 ->(1,1)^(a-1)-> S_a with
  S_t = [0,m+t-1] | [m+t+1,4m-t] | [4m-t+2,4m+1]; the middle
  block of S_t is nonempty exactly when 2t <= 3m-1, which is the
  natural domain condition at t = a.
- JP(a,m): the H chain to S_a, then one (1,2) step; on the
  diagonal 2a = 3m-1 the middle block of S_a is the single point
  (5m+1)/2 and the (1,2) step drops it.
- KT(a,m): the H chain to S_a, then (1,2) (middle block shrinks
  to the single point (5m+2)/2), then (1,3) (drops it).
- L(a): W ->(0,1)-> Lseed ->(1,1)-> L_1 ->(1,1)^(a-2)-> L_{a-1}
  ->(1,1)-> final, m = 2a+1; a = 1 is the single degenerate
  slice (seed -> final directly, m = 3).
- G1(k): W ->(0,0)-> Aseed ->(1,2)-> A_1 ->(1,2)^(k-2)-> A_{k-1}
  ->(1,2)-> final, m = k+2; k = 1 degenerate (m = 3).
- G2(k): W ->(0,1)-> Bseed ->(1,2)-> B_1 ->(1,2)^(k-2)-> B_{k-1}
  ->(1,2)-> final, m = k+1; k = 1 degenerate (m = 2).
- M(p,m): two-phase chain W ->(0,1)-> A_1 ->(0,1)^(m-2)-> A_{m-1}
  ->(0,1)-> T_0 ->(0,1)^(p-m)-> T_{p-m} (the A-phase consumes the
  left block start, the transition step empties [1,1], the T-phase
  slides the right blocks; T_{p-m} is exactly the published M
  state with u = p-m); m = 1 (p in {1,2}) is a finite case,
  verified concretely.

J(a,c,m) and N(m) remain COMPUTED: their intermediate state
structure is multi-phase (J mixes an (1,1)^a prefix with a
(1,2)^(ac) tail whose block arithmetic depends on the product ac;
N has a parity-alternating tail) and is posed as the next proof
task.

## Checks (l3_spor_prove.py, two runs byte-identical, ~30 s)

    P1  lemma chains: every step valid (pre and post states),
        sym_apply exact on polynomials, inc >= 4, on explicit
        oracle-decided domains.
    P2  seams: the proved final polynomial states are IDENTICAL
        to the published family state functions (as polynomial
        tuples after the diagonal substitutions).
    P3  inc identities: norm_state(final) - norm(W) == the closed
        form inc (exact polynomial identity), for every family.
    P4  concrete replay grid (replay == state, cumulative inc ==
        closed form == inc_of(state)):
        G1 40, G2 41, H 667, JP 29, KT 30, L 30, M 762;
        1599 cases, 0 bad.
    P5  diagonal-domain implications for JP/KT/L/G1/G2 (the
        natural domains imply the per-step loop domains).
    SPOR_PROVE_OK checks=82.

## Reproduction

    python3 scripts/l3_spor_prove.py   # writes output/prove-log.json

Run twice: byte-identical logs.  Requires the sibling kits
`parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
(pair_push_family: MP/Dom/Oracle/sym_apply_poly; q20_extract:
sym_apply/W_blocks), `parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214`
(l3_master) and `parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214`
(l3_spor: replay/inc_of/published family functions), two levels up.

## Epistemic status

G1/G2/H/JP/KT/L/M reachability + state forms + inc closed forms:
PROVED (universal, symbolic, oracle-complete; the only concrete
sampling is the P4 tie-in grid, which is a check, not part of the
proof).  J and N: COMPUTED (K2321).  The 11x11 empty board:
UNKNOWN, untouched.  Verdicts: not consumed.  check.py/build.py
not run (no repo checkout, fast-lane convention, disclosed);
user's computer unreachable (scheduled task).
