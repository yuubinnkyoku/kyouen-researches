# LD-s symbolic sufficiency kit (Part S of K2309)

Theorem LD-s (now PROVED, K2309 status partial -> proved).  For
all integers a > c >= 2, s >= 0, t >= 0 with m = a+(s+1)c+2s+3t+7,
the walk grammar

    (0,0) (0,1)^a (1,1) (1,2)^c (2,2) (2,3)
    [(2,3)^(c-1) (2,2) (2,3)]^s  [(3,3) (3,4)]^t

carries the seed W(m) = [0,m-1] u [m+1,4m] to

    LD-s(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m]

under the census sym_apply semantics, with every intermediate
state a legal sorted block union.  This closes the last open
claim of K2309 (the inc closed form was already proved there).

## Method

`scripts/ldss_symbolic.py` is a self-contained affine prover over
variables (A, C, S, T, P, U, V, W) with exact sequential
minimization (U at affine loop bounds; V, W at rectangle
corners; A at C+1; C at 2; T at 0; P at 2c; S at S_LO).  Every
step decision (legality, remainder emptiness, singleton merge /
separation) is proved unconditionally on the run box; no silent
acceptance.  Run split (RS set_run pattern, K2304 kit):

1. **s = 0** (P := 0, S := 0): the published LD s=0 proof,
   reproduced in this prover (t = 0 boundary: block 3 of S4 is
   the singleton {3}, P5 drops it).
2. **s = 1** (P := C, S := 0): the published LD s=1 proof.  At
   t = 0 the single block is the boundary case J = -1 exactly;
   at t >= 1 it is generic (J = 3t-1 >= 2).
3. **s >= 2, t = 0** (s := S+1, S >= 1, T := 0): the block loop
   E(v,h) -> E(v+1, h-c-1) is verified once over the rectangle
   v in [0, S-1], w in [0, (S-1)(C+1)] (w = cumulative decrement,
   h = H0 - w; W_HI = P-2c+S-1 affine in the composite P := s*c),
   which contains every on-curve entry (sigma, sigma(C+1)),
   sigma = 0..S-1.  The last generic application sits at the
   on-curve corner and its exit equals the boundary entry
   (machine-checked affine identity).  The boundary block
   (J = h-v-c-5 = -1 exactly, machine-checked) runs the same step
   sequence: the close leaves a singleton block 3, the final
   (2,3) has y-x = 2 (legal; the census skips only y-x in
   {0,-2}) and drops BOTH blocks, giving the 4-block final form
   LD-s(a,c,s,0) directly.
4. **s >= 2, t >= 1** (t := T+1): all S+1 blocks generic over
   the rectangle v in [0, S], w in [0, S(C+1)] (W_HI = P-c+S);
   J >= 3T+2 >= 2 on the whole rectangle (worst corner).  The
   last block's exit at the on-curve corner equals the rounds
   entry E(S+1, S+3T+6) (machine-checked; the P and S terms
   cancel in the composite coordinates).  Rounds R(q), generic
   q in [0, T-1] and last q = T (block 3 collapses to a
   singleton; both (3,3)/(3,4) remainders drop), final form
   LD-s(a,c,s,t).

The composite variable P := s*c keeps every state form affine
(m = A+P+C+2S+3T+9 for s >= 1); the only other product,
sigma*(C+1), is handled by the RS rectangle pattern (K2304 kit):
corner elimination by sign, on-curve corner for exits.  The
t=0/t>=1 and s=0/1/s>=2 splits are reparametrizations (T := 0,
t := T+1 slot shift, P := 0 / P := C).

## Loop scaffolds (declared, standard arithmetic)

Not machine-checked, same epistemic level as the published
LD/RS kits' generic-loop arguments: (i) the block applications
chain on-curve entries sigma = 0..s-1 with w = sigma*(C+1) <=
W_HI at actual parameters (W_HI = (S-1)(C+1) resp. S(C+1), exact
at P = (S+1)c); (ii) the extras and rounds generic-step
iterations.  Everything else (each step's decisions, entry /
exit / corner identities, boundary values J = -1, J_{s-1} =
3T+2) is machine-checked.

## Results (output/ldss-symbolic-log.json)

- 4 runs proved, 7 log entries, 0 failures.
- Concrete spot: 486 byte-exact sym_apply replays of the
  published grammar (box s in [0,5] x c in [2,6] x t in [0,3] x
  a in [c+1,c+4], plus the same 6 far points as the groundwork
  kit) all end exactly at the proved final forms.
- Two consecutive runs byte-identical (log JSON and stdout).

## Epistemic status

Sufficiency of the grammar for LD-s is PROVED for the full
domain a > c >= 2, s >= 0, t >= 0 (states; the inc closed form
is K2309 Part I).  Necessity outside the census window remains
open (K2309 section 3).  11x11 empty board: UNKNOWN, untouched.
check.py/build.py: not run (no repo checkout in this
environment; fast-lane convention, disclosed).

## Reproduce

    python3 scripts/ldss_symbolic.py   # writes
                                       # ldss-symbolic-log.json
                                       # in the cwd; run twice,
                                       # cmp the logs

Depends on `scripts/q20_extract.py` (W_blocks, sym_apply;
byte-identical copy of the groundwork kit's file, sha in
MANIFEST-sha256) for the concrete spot only; the symbolic proof
itself is self-contained.
