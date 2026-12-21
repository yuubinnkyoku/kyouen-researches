# Sporadic families J and N proved: ALL NINE K2321 families now PROVED

Kit: `parabola-ddim-moment-curve-s0-l3-sporadic-jn-proofs-1100z-20261214`
Session: s0 fast lane, 2026-12-14 1040z continuation (1100z).
Status: PROVED (universal, symbolic, oracle-complete; no sampling
inside the proofs).  With K2322 (G1/G2/H/JP/KT/L/M) this closes
ALL NINE sporadic residue grammar families of K2321: the residue-67
accounting now rests entirely on PROVED grammar witnesses.
K item: K2324 (renumbered from K2323: the parallel MASTER-universal session took K2323 first, commit 4a249cca; this item was renumbered in the same session).  Extends: K2322 (7-family proofs, machinery reused),
K2321 (the 9 families), K2318/K2315 (pair-push MP/Oracle).

## Result

Universal reachability proofs for the last two families:

- J(a,c,m) = (1,1)^a,(1,2)^(ac), a,c >= 1, 3m >= ac+2a+1:
  reaches [0,m+ac+a-1] | [m+ac+a+1,4m-a] | [4m+2+c-a,4m+1+c] with
  inc = (6ma-2a^2+2a) + c(6ma-4a^2+4a) + (a-a^2)(c^2-c)
  = 6ma(1+c) + 2a - 2a^2 - 3a^2 c - a^2 c^2 + 3ac + ac^2
  (proved polynomial identity; the H-chain inc plus the exact
  Faulhaber sum of the per-step incs).
- N(m) = (0,0),(0,1),(1,2)^(m-2), m even >= 4:
  reaches (-2,m/2-3) | [m/2+1,7m/2] | [7m/2+2,4m+1] with
  inc = 4m^2 + 4m = 4m(m+1) (proved polynomial identity; the m=4
  degenerate slice reaches the same total via its 2-step tail).

## Structure discovered (the two multi-phase tails)

J: phase decomposition of the (1,2)^(ac) tail.  Write t = ka+rho
(k = phase, 0 <= rho <= a-1).  The tail state is 3-block at rho=0
(B0=[0,m+a+ka-1], B1=[m+a+ka+1,4m-a], R=[4m-a+2+k,4m+k+1]) and
4-block at rho >= 1 (plus the dying R=[4m-a+2+k,4m+k+1-rho] and
the growing G=[4m+k+3-rho,4m+k+2]).  Each phase lasts exactly a
steps: R shrinks from the top by 1 per step and dies exactly at
rho=a; the {y+1} singleton of that last step merges into G, which
becomes the R of the next phase.  After c phases (t=ac) the state
is the published J state.  Lemma chain: seed seam (S_a of the H
chain == the k=0 state), L1a (rho 0->1), L1b (rho->rho+1), L2b
(phase end, a>=2), L2a (the a=1 spine, all phases length 1), final
seam, inc identity, worst-case domain implications
(k=c-1, rho=a-2; monotone bounds).

N: parity-pair decomposition of the (1,2)^(m-2) tail (n=m/2,
j = pair index).  The tail alternates O_full(j) (5 blocks, odd
t=2j-1) and E_full(j) (4 blocks, even t=2j); the B block
[j+1,m-3-j] shrinks by one from each side per round trip and dies
exactly at j=n-1, where the boundary step E_full(n-2) ->
O_tail(n-1) -> E_tail(n-1) = the published N state.  All
inter-block gaps are exactly 2.  m=4 is a degenerate 2-step slice
(seed -> O_tail(1) -> E_tail(1)), proved concretely; m >= 6 uses
the generic chain.

## Checks (two scripts, each run twice byte-identical, ~30 s total)

l3_spor_j.py (SPOR_J_OK checks=24):
    Q1 lemma chains L1a/L1b/L2b/L2a (valid pre/post, sym_apply
       exact, inc >= 4, oracle-decided domains).
    Q2 seams: S_a == state3(0); state3(c) == j_state(m,a,c).
    Q3 inc identity (exact polynomial identity).
    Q4 domain implications (worst case k=c-1, rho=a-2; nonneg
       coefficient monotonicity).
    Q5 concrete replay grid: 320 cases, 0 bad.
l3_spor_n.py (SPOR_N_OK checks=22):
    R1 lemma chains seed00/seed01/first/first-m4/OfEf/EfOf/
       EfOt/OtEt (valid pre/post, sym_apply exact, inc >= 4).
    R2 seams: E_tail(m/2-1) == n_state(m).
    R3 inc identity 4m^2+4m (exact polynomial identity).
    R4 domain implications (loop ranges == lemma domains;
       polynomial identities in m).
    R5 concrete replay grid: 39 cases (all even m in 4..80),
       0 bad.

## Reproduction

    python3 scripts/l3_spor_j.py   # writes output/j-log.json
    python3 scripts/l3_spor_n.py   # writes output/n-log.json

Run each twice: byte-identical logs.  Requires the sibling kits
`parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214`
(pair_push_family: MP/Dom/Oracle/sym_apply_poly; q20_extract) and
`parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214`
(l3_spor: replay/inc_of/published family functions), two levels up.

## Epistemic status

J and N reachability + state forms + inc closed forms: PROVED
(universal, symbolic, oracle-complete; the concrete replay grids
are tie-in checks, not part of the proofs).  ALL NINE K2321
families (G1/G2/H/J/JP/KT/L/M/N) are now PROVED; the residue-67
accounting of K2321 (67 = 34 DX/Ds + 17 + 2 TB2 small-m + 14
genuine) rests on proved witnesses throughout (DX/Ds K2318,
MASTER/TB1*/TB2/DZ1 K2319/K2320 at their published symbolic
level, the 9 families K2322+K2323).  The 11x11 empty board:
UNKNOWN, untouched.  Verdicts: not consumed.  check.py/build.py
not run (no repo checkout, fast-lane convention, disclosed);
user's computer unreachable (scheduled task).
