# L3 F1: universal proof of the seed-less family T''(e) = (0,1),(1,2)^e

Kit: `parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214`
Verifier: `scripts/l3_f1.py` — prints `checks: 79` and `F1PROOF_OK`;
two runs byte-identical on stdout; runtime < 2 s.

## What is proved (universal grade)

Quasi ray #1 (`groups[1]`, canon `[[0,1],[1,2]]`, inc law `[16,0]`,
m[1,110], holes [2]) is the `e=1` member of the seed-less family
`T''(e) = (0,1),(1,2)^e`. K2342 (computed) derived the closed forms
and conjectured the merge-every-step loop structure. THIS KIT
upgrades F1 from computed to **proved**, with the published MP-ring
single-step lemma machinery (K2318/K2341 pattern; `pair_push_family`
of the 0930z kit, variable slots `(m, e, -, t)`):

```
C  For every e >= 1 and m >= m0(e) = e+2 the grammar completes
   (no skip) and reaches
     G''(e,m) = ((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1))
   with per-step incs 8m+2 (seed) and 8m-4t+2 (loop step t,
   t-DEPENDENT) and total inc (e+1)(8m+2-2e).
I  Hole m0-1 = e+1: still completes; the last push annihilates
   block 1; reached state D(m) = ((-1,m-2),(m+1,3m),(3m+2,4m+1)),
   last inc 4m+6, total EXACTLY the ray law at m (inc-ON-law
   identity).
   Prefix m0-2 = e: e=1 the published 4-block prefix
   ((-1,-1),(1,1),(3,3),(6,6)) total 18 = law+2 (finite); e >= 2
   the 5-block regime-exit P(m) = ((-1,m-2),(m,m),(m+2,3m),
   (3m+2,4m),(4m+2,4m+2)), last inc 6m+2, total law+2e.
V  Cap algebra (fully factored): 20m - inc = 2[(6-4e)m+(e-1)(e+1)].
   e=1: gap 4m > 0, ray IMMORTAL (oracle-proved universal in m).
   e >= 2: ray window EMPTY (slope 6-4e < 0, gap(m0) =
   2(-3e^2-2e+11) < 0, all-monomials-negative after e := 2+R').
   Hole margin h(e) = -6e^2+4e+10 (h(1)=8, h(2)=-6, increment
   -12e-2 < 0); prefix margin g(e) = -6e^2+10e-2 = 2-(e-1)(6e-4)
   (g(1)=2, g(2)=-6, increment -12e+4 < 0 on e >= 1) — the F1
   prefix-visibility function, the analogue of K2341 D3b(vii).
   Sub-prefix m <= e-1 NEVER kept (E2: m >= 3 the cumulative
   6m^2+4m > 20m = cap already at the E1 push since 2m(3m-8) > 0,
   later steps add >= 6; m=2 total 46 > 40; m=1 total 24 > 20).
   So the family footprint is EXACTLY {e=1} and the quasi/clean
   dichotomy is EXACTLY the prefix visibility, which holds ONLY
   at e=1.
```

## The lemma chain

```
L1  W ->(0,1)-> S(0)          m >= 2        inc 8m+2
L2  S(t-1) ->(1,2)-> S(t)     m >= t+2, t >= 1   inc 8m-4t+2
E1  S(m-2) ->(1,2)-> D(m)     m >= 2        inc 4m+6  (block 1 annihilates)
E1b D(m) ->(1,2)-> P(m)       m >= 2        inc 6m+2  (no merge, 5-block exit)
W1  G''(e,m) valid iff m >= e+2 (block 1 nonemptiness m-e-2 >= 0)
G1  replay hygiene: states valid, (i<j) pushes inc >= 6 (hand
    argument; machine-verified on the whole R1 grid)
D1  telescopes (Faulhaber): ray / hole 6m^2+4m / prefix 6m^2+10m+2
D2  norm identity norm(G'')-norm(W) == inc (state function)
D3  cap algebra + e=1 immortality oracle + e>=2 empty-window algebra
D3b visibility margins g/h (strictly decreasing, single nonneg point)
D4  composition margins (TIGHT corners disclosed)
E2  sub-prefix never kept (3 universal cases + grid, 0 kept)
R1  replay grid (published sym_apply): e in [1,8], m in
    [m0..m0+30] u {200,500,1000}: 272 points, 0 mismatches;
    every intermediate state valid, every inc >= 6
R1b edge points m0-1 / m0-2 on the grid (0 mismatches)
R2  footprint grid e in [1,12], m in [1,110]: e=1 kept at EVERY
    m, e >= 2 NEVER kept — matches the universal prediction
R3  tie-in: published groups[1] byte-equal (canon, inc law,
    schema == affine G''(1,m), range, holes, n, n_ray,
    anomalous_prefix == exact replay); T''(e) canon ABSENT for
    e in [2,12] (the empty-footprint prediction)
```

## Why this is the series-minimal universal proof

The `(1,2)` loop of L2 is a **MERGE-EVERY-STEP** loop: each push's
singleton `(t-1,t-1)` merges into block 0 (TIGHT identity
`t-1 = (t-2)+1`) and the singleton `(4m-t+1,4m-t+1)` merges into
block 3 (TIGHT identity `4m-t+2 = (4m-t+1)+1`). Both merges fire on
EVERY step by identities, so the loop needs NO no-merge domain link
at all (domain just `m >= t+2`) — the structural dual of the
no-merge loops of K2334-K2341, which need `r_minus_s`/`d_minus_s`
links to keep the wandering singleton away from the block. The
family has no seed block, one loop, and the whole proof reduces to
4 single-step lemmas + polynomial algebra.

## Position in the quasi-ray program

```
F2 (quasi #2, groups[27])  PROVED  (K2341, the 6-ray template)
F1 (quasi #1, groups[1])   PROVED  (this kit, K2343)
F3 (quasi #3, groups[55])  computed (K2342; the e=f=1 slice of the
                            4-ray template (b,e,f) fully derived;
                            universal proof = natural next step)
```

With F1 proved, 2 of the 3 quasi rays are fully theoremized and the
K2342 uniformity thesis (prefix@m0-2 / hole@m0-1 inc-on-law /
ray@m0, quasi/clean = prefix visibility) holds with proved members
F1 and F2; F3 remains computed.

## Epistemic disclosure

Universal: the single-step lemmas L1/L2/E1/E1b/W1 (MP ring, corner
oracle), the exact polynomial/integer algebra D1/D2/D3/D3b, E2's
three cases, and the composition argument above. G1 is a hand
argument machine-verified on the whole R1 grid. Finite (disclosed):
R1/R1b replay grids, R2 footprint grid, R3 census tie-in, E2 grid.
Scope: the T''(e) family only. 11x11 empty board: UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout, fast-lane
convention). Dependencies: the PUBLISHED 0930z kit scripts
(`pair_push_family.py`, `q20_extract.py`, sha256 in MANIFEST-sha256)
and the PUBLISHED 1145z `b4-log.json`; nothing here modifies them.

## Files

```
scripts/l3_f1.py              the verifier (this kit's only code)
output/f1_output.json         machine-readable theorem record
output/f1_stdout.txt          full note log, 2 runs byte-identical
README.md                     this file
MANIFEST-sha256               sha256 of every file + pinned deps
```
