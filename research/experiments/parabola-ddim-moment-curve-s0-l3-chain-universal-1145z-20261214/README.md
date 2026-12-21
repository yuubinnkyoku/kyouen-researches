# L3 chain: the push-chain family (0,0),(1,1)^k proved universal (s0
# fast lane, 1145z session, 2026-12-14)

## Claim packaged (PROVED: universal symbolic proof; finite replay and
## census checks are tie-ins, labeled as such)

The B5 kit (K2330, Addendum 36) verified the push-chain family
G_k = (0,0),(1,1)^k by finite replay only (S5: 2,118 points, COMPUTED,
"universal proof NOT provided").  This kit closes that gap: the full
theorem below is proved by machine-checked single-step lemmas on
multivariate polynomial endpoints (the published pair_push_family.py
MP/Dom/Oracle corner-substitution machinery, 0930z kit, K2318
template), exact Faulhaber identities, and an explicit composition
argument; the published q20_extract.sym_apply/bfs provide the concrete
tie-in.  Setting and census semantics are exactly the published ones:
relative coords A=0, W(m) = ((0,m-1),(m+1,4m)), push (i,j): x=w[i][0]
-> x-1 paired with y=w[j][1] -> y+1, per-step inc = 2(y-x)+2, census =
BFS at cap 20m, skip when x == y or x == y+2; each (1,1) acts on the
SECOND block of the current state; "completes" = no push skipped.

## THEOREM CHAIN (all k >= 0, m >= 1)

C  (completion biconditional)  G_k completes  <=>  m in {2k} u [2k+2,inf).

F  (final states, on completion)
     general slice   m >= 2k+3 :  A(k) = ((-1,k-1),(k+1,m-k-2),(m-k,4m))
     boundary slice  m == 2k+2 :  F2   = ((-1,k-1),(k+2,4m))
     degenerate sl.  m == 2k   :  F4   = ((-1,k-2),(k,k),(k+2,8k-1),
                                            (8k+1,8k+1))   (k >= 1)
   Per-step incs: seed 2m; loop push t (0-based): 2m-4t-4; vanish push:
   4; final push of the degenerate slice: 14k.  (k=0, m=2: the seed
   lands on D(1) = F2(k=0); the degenerate slice of k=0 would be m=0,
   outside the domain m >= 1.)

I  (total inc)  general+boundary: 2(k+1)(m-k);  degenerate: 2k^2+16k
   (k=1: 18 = 4 + 14).  Two independent machine verifications: the
   step telescopes (D1-D3) and the norm identities
   norm(final) - norm(W) == closed form (D4, Faulhaber).

V  (visibility)  the final state lies in census(20m) iff total inc
   <= 20m (Theorem VIS semantics, K2310; steps are >= 4 so the final
   state carries the maximum cumulative inc), i.e.:
     general:    20m - 2(k+1)(m-k) == 2(k(k+1) - (k-9)m), so
                 k <= 9: immortal;  k >= 10: m <= k(k+1)/(k-9)
                 (general-slice window nonempty iff k <= 17;
                  k=10: m <= 110, the census window boundary)
     boundary:   20(2k+2) - 2(k+1)(k+2) == 2(18-k)(k+1): k <= 18
     degenerate: 40k - (2k^2+16k) == 2k(12-k): k <= 12
   k >= 19 has NO visible slice at all.  Full window table for
   k <= 30 in output/chain_output.json (windows_k_le_30).

S  (stuck states, when not completing)
     m = 2s+1 (k >= s):    stalls at A(s-1) = ((-1,s-2),(s,s),(s+2,4m)),
                            block1 = (s,s) a single point (x == y);
     m = 2j (k >= j+1):   stalls at F4(j), block1 = (j,j);
     m = 1 (all k):        stalls at the seed, block0 = (0,0).

S2 (stuck census visibility; 1220z in-place extension)
     stuck total incs:  odd 2s(s+2) (D8 telescope + D9 norm
     identity, doubly verified);  even 2j^2+16j (= the degenerate
     completion inc, D3/D4c);  m=1: 0.
     census(20m) membership:  odd stuck visible iff s <= 18
     (m <= 37) -- cap gap 20(2s+1) - 2s(s+2) == 2(s(18-s)+10),
     monotonicity g(s+1)-g(s) = 17-2s, g(18) = 10 > 0, g(19) =
     -9 < 0;  even stuck visible iff j <= 12 (m <= 24) (D7: the
     stuck state IS F4(j));  m=1 always visible.
     Corollary: for every m >= 38 the push-chain family contributes
     NO stuck state to census(20m); its census-visible states at
     m >= 38 are exactly its completed finals within their V
     windows.

## Proof architecture (l3_chain.py, 299 checks, two runs
## byte-identical, ~1.1 s)

  L1  seed step    W ->(0,0)-> A(0)              universal, m >= 3
  L2  loop step    A(t) ->(1,1)-> A(t+1)          universal, m >= 2t+5,
                   t >= 0; inc 2m-4t-4 (>= 4, corner-tight)
  L3  vanish step  A(t) ->(1,1)-> V(t)            universal, m = 2t+4;
                   V(t) = ((-1,t),(t+3,4m)); inc 4
  L4  final step   V(t) ->(1,1)-> F4(t+2)         universal, m = 2t+4;
                   inc 14t+28 = 14k
  L5  odd-stuck    block1 of A(s-1) at m=2s+1 is (s,s)   universal, s >= 1
  L6  even-stuck   block1 of F4(t+2) at m=2t+4 is (t+2,t+2)  universal
  C1-C4  corners: m=2 seed -> D(1) = ((-1,-1),(2,8)) (inc 4 = 2m);
         m=2, k=1: D(1) -> F4(1) (inc 14 = 14k); m=2, k >= 2: stall on
         (1,1); m=1: seed stall on (0,0)
  D1-D3  inc telescopes as exact polynomial identities in (m,k)
         (sum_shift Faulhaber; boundary and degenerate after the
         m-substitution m := 2k+2 / 2k)
  D4     norm identities norm(final) - norm(W) == closed forms
         (independent of D1-D3)
  D5-D7  cap algebra: the three cap differences factor exactly as
         2(k(k+1)-(k-9)m), 2(18-k)(k+1), 2k(12-k); per-k window edges
         verified for k <= 60 (finite sweep of the proved identity,
         disclosed as such)
  D8-D10 (S2) stuck inc telescope 2s(s+2) at m=2s+1, S2a stuck
         state == A(s-1) there, D9 norm identity (independent of
         D8), D10 cap gap 2(s(18-s)+10) + monotonicity identity
         g(s+1)-g(s) = 17-2s with g(18)=10, g(19)=-9; per-s sign
         sweep s <= 60 (finite, disclosed, mirrors D5b)
  R1     concrete replay, grid k in [0,30] x m in [1,200] u {500,1000}
         (6,262 points) with the PUBLISHED q20_extract.sym_apply:
         completion biconditional, final states, per-step and total
         incs, norm telescopes, stall states, stall depths and stall
         totals (S2 closed forms) all match the proved forms
         (0 mismatches)
  R2     census biconditional, m in [1,110] (3,410 points, published
         q20_extract.bfs): membership <=> inc <= 20m and BFS inc ==
         closed form (0 mismatches); stalled points additionally
         match the PROVED stuck windows (S2); 2,140 visible finals

## Composition argument (the induction; machine-checked steps)

A(t) = ((-1,t-1),(t+1,m-t-2),(m-t,4m)) is valid iff m >= 2t+3, and
the three behaviors of push t are exhaustive and monotone in t:
m >= 2t+5 loop (L2), m = 2t+4 vanish (L3), m = 2t+3 stall (L5).
Hence, by induction on the push index:
  m = 2s+1: pushes 0..s-2 loop, push s-1 stalls; completes iff
     k <= s-1, i.e. m >= 2k+3 (odd members of [2k+2,inf)).
  m = 2j (j >= 2): pushes 0..j-3 loop, push j-2 vanishes, push j-1
     lands F4(j), push j stalls; completes iff k <= j: k <= j-2
     general (m >= 2k+4), k = j-1 boundary (m = 2k+2, final V(j-1)
     = F2), k = j degenerate (m = 2k, final F4), k >= j+1 stall.
  m = 2 (j = 1) and m = 1: C1-C4 give the same partition.
Collecting the cases yields C; F follows from the step targets; I
from D1-D3 (independently D4); V from D5-D7 + K2310 semantics; S
from L5/L6/C3/C4; S2 from D8-D10 (odd) + D7 (even) + the bfs
budget reading below.  Every step lemma is a machine-checked polynomial
proof; the induction above is the only meta-level argument and uses
only the explicitly verified domain inequalities.

## S2: stuck-state census visibility (1220z in-place extension)

The stuck states are reached by legal trajectories whose per-step
incs are all >= 4 (L1-L6, machine-checked), so the cumulative inc
is strictly increasing along the trajectory; the stuck state's
total inc is the closed form 2s(s+2) (odd, D8 telescope + D9 norm
identity, doubly verified), 2j^2+16j (even, D3/D4c: the stuck state
IS the degenerate completion F4(j)), 0 (m=1).

Census membership reading (meta-level, from the published bfs code):
census(m) = bfs(m, 20m) explores every pool state with all legal
pushes and keeps results with cumulative inc <= cap, so a state is
in the pool IFF some legal trajectory reaches it with total inc
<= 20m (=> direction: by construction; <= direction: induction on
the trajectory length, using monotone cumulative incs along our
trajectories).  inc is a state function (the norm telescope D4/D9:
norm(st) - norm(W) == total trajectory inc), so membership is
decidable from the closed forms alone:

  odd m = 2s+1:  20m - 2s(s+2) = 2(s(18-s)+10) =: 2g(s);
    g(s+1) - g(s) = 17 - 2s (machine-checked identity), so g is
    strictly decreasing for s >= 9; g(18) = 10 > 0, g(19) = -9 < 0
    (machine-checked), and g is a downward parabola, so g > 0 on
    [1,18] and g < 0 on [19,inf):  visible iff s <= 18 (m <= 37).
  even m = 2j:  the stuck state is F4(j), D7 gives 2j(12-j):
    visible iff j <= 12 (m <= 24).
  m = 1:  inc 0 <= 20:  always visible.

Corollary (structural input for the large-m census canon): for
every m >= 38, no stuck state of any G_k is in census(20m); the
push-chain family's census-visible states at m >= 38 are exactly
its completed finals within their V windows (general m <=
k(k+1)/(k-9) for k >= 10, immortal k <= 9; boundary k <= 18;
degenerate k <= 12).  This is a concrete no-new-grammar input for
the census stabilization arguments (K2330/K2333) on this family.

The per-s sign sweep (s <= 60) and the R2 stalled-point window
checks are finite tie-ins over the proved identities, disclosed
as such.

## Consistency with published results (no duplication)

K2330 S5 (COMPUTED): general slice inc 2(k+1)(m-k) (2,118 replay
points), degenerate inc 2k^2+16k alive for k in [1,12], k <= 9
immortal, k=10 (inc 22m-220) visible exactly for m <= 110 and dying
at m=111.  All of these are theorems here: 2*11*(m-10) = 22m-220,
22m-220 <= 20m <=> m <= 110, degenerate cap 2k(12-k) >= 0 <=> k <= 12.
The B5 census-window boundary m=110 is thus the PROVED life end of
the last finite-life general-slice chain.  K2330's other parts (ray
structure, stabilization profile) are untouched and not re-claimed.

K2315 (Theorem PP, 0615z): the general slice (m >= 2k+3) coincides
exactly with PP's d=1 column.  PP's grammar for P(k,1) -- entry
(0,0),(1,1) then r-loop (1,1)^(k-1), k+1 pushes -- IS G_k, and
P(k,1) = A(k), inc (k+1)(2m-2k) = 2(k+1)(m-k), window
m <= k(k+1)/(k-9) (the K2315+K2310 VIS value at d=1).  Those
general-slice claims were already proved universal there; this
kit re-proves them on an independent machine and its R1 replay
grid cross-checks them finitely.  NEW here, all outside PP's
domain (PP proves only positive reachability for m >= 2k+3): the
completion biconditional C with the full stuck-state
classification S, the boundary slice m = 2k+2 (F2, window
k <= 18), and the degenerate slice m = 2k (F4, inc 2k^2+16k,
window k <= 12).  The degenerate F4(k) is census-visible for
k <= 12 (inc 2k^2+16k <= 40k), connecting to the 4-block census
leftover decompositions K2331/K2333 (finite census side); the
universal grammar-side reachability is proved here.

## Reproduction

    cd research/experiments/parabola-ddim-moment-curve-s0-l3-chain-\
universal-1145z-20261214/scripts
    python3 l3_chain.py        # ~1.1 s, prints CHAINPROOF_OK
    # writes ../output/chain_output.json; run twice -> byte-identical
    # (output/l3_chain_stdout.txt is the recorded first stdout)

Dependencies pinned to published blobs (MANIFEST-sha256): the sibling
0930z kit's q20_extract.py and pair_push_family.py.  The two stub
modules family_visibility.py / anchor_ladders.py in this kit's
scripts/ exist ONLY so the kit's scripts directory executes
standalone: pair_push_family.py imports both at module level but the
chain proof calls no fv/al function.  On a full checkout the
sibling's real modules (also pinned) win the import; proof behavior
is identical either way.  check.py/build.py not run (no repo
checkout, fast-lane convention, disclosed).

## Epistemic status

The theorem CHAIN is PROVED (universal): every push step, corner,
telescope, and cap factorization is a machine-checked exact
polynomial proof; the composition is the explicit induction above.
S2 (1220z in-place extension) is PROVED: D8-D10 are machine-checked
exact polynomial identities; the only meta-level ingredients are the
bfs budget-completeness reading of the published census code (S2
section) and the elementary parabola/monotonicity deduction from the
machine-checked identities g(s+1)-g(s) = 17-2s, g(18) = 10, g(19) =
-9.  R1/R2, the D5b sweep and the S2 per-s sign sweep are finite
computations and are labeled as tie-ins, not part of the universal
proof.  11x11 empty board: UNKNOWN, untouched; verdicts not consumed;
user's computer unreachable (scheduled task run).
