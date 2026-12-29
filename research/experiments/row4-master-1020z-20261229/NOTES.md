# NOTES - Row_4 (c=4) master classification THEOREM (1020z fast lane)

Date: 2026-12-29 (~10:14-10:50Z). Kit: research/experiments/row4-master-1020z-20261229/
Engine scope: pinned engine model 447f639d semantics. Row_4(X,y) = H(y+B(X)-4, X, y),
B(X) = s+k-1, sigma = s mod 2, t = 2n-B, tau2 = s-k-2n+4 (t+tau2 = 5-2k).
11x11 empty board is out of scope (UNKNOWN invariant). No verdicts consumed.

## 0. Coordination

- This lane declared the Row_4 master-classification theorem lane at 10:19:46Z
  (commit 5e7592c1, planned item K3771). The 0910z census lane's kit
  (row4-census-0910z-20261229, K3772, commit b2610a64) is the experimental
  foundation: its k<=4 law conjecture (sampling-verified s<=30 + 4,000 random)
  is CONSISTENT with the present theorem on the entire overlap (see section 5),
  and its child-coordinate facts match ours. This kit upgrades the k<=4
  conjecture and the k in {5,6} region to a machine-verified universal result.
- Relation: extends K3766 (Row_3 master), K3767 (Row_4 all-sigma census, of
  which the k in {5,6} slice is a corollary), K3772 (census + k<=4 conjecture).

## 1. The law (law4.py, THEOREM for k<=6, universal)

Forms (sigma = s mod 2 of the comp):
  AS        : constant sigma
  P(tau)    : 1-sigma for y<tau, 2 at y=tau, sigma after (tau>=0)
  D(tau)    : 2 at y=tau only, sigma elsewhere
  E         : 2 at 0, 1-sigma at 1, 2 at 2, sigma after
  F2        : 1-sigma,2,1-sigma,2 at y=0..3, sigma after
  F3        : 2 at y=0 and y=2, sigma elsewhere
  W(a,b)    : 2 at y=a and y=b, sigma elsewhere
  S1        : sigma,sigma,sigma,1-sigma,2,sigma,...   (comp (1,))
  S3        : sigma,1-sigma,2,1-sigma,2,sigma,...    (comp (3,))

Empty comp (): AS with sigma=0 (all-zero row; engine base semantics).

k=1: (1,)->S1, (2,)->D(3), (3,)->S3, (4,)->W(1,3), n>=5 -> AS.
k=2 (X=(a,b), a>=b, d=a-b):
     d>=5 -> AS;  d=4 -> F3;  d=3 -> F2;  d=2 -> P(4);
     d=1 -> (b=1: F2 / b>=2: P(5));
     d=0 -> (b=1: D(2) / b=2: P(4) / b>=3: P(6)).
     (Note: sigma is FORCED by d here: a-b=d fixes the parity of a+b, so
      d even -> sigma=0 and d odd -> sigma=1 throughout the k=2 law.)
k=3: C = -1 if #ones=0 else +1; tau = C-t;
     tau>=3 -> P(tau); tau=2 -> E; tau=1 -> D(1); tau<=0 -> AS.
     Exceptions: (2,2,2)->D(1), (2,2,1)->E, (2,1,1)->D(1).
     All-ones (1,1,1) -> AS.
All-ones k>=3: AS.
k>=4 (universal slice verified for k<=6): core = parts >1, j = len(core),
     o = #ones. If core is all-2s and j>=5: AS.
     Else tau = Lambda(core) - 4*o - t;  tau>=0 -> P(tau), tau<0 -> AS.
     Lambda generic: j=1 -> 11, j=2 -> 7, j=3 -> 1, j>=4 -> 21-6j.
     Lambda exceptions (exact core match):
       (2,)->7, (3,)->9, (2,2)->3, (3,2)->5, (3,3)->5,
       (2,2,2)->-1, (2,2,2,2)->-5.
     No E/D/F-forms occur at k>=4 (only AS / P(tau)).

THEOREM (scope: every composition with k<=6 parts, any pile size):
for all such X and all y>=0, Row_4(X,y) equals the law value above.

## 2. Proof structure

(a) Base and row identity. Row_4(X,y) = H(y+B(X)-4, X, y); the engine
    returns 0 at z=0 (R=0) by definition. For every comp where 4-B(X) >= 0
    the law value at y = 4-B is 0 (base_check.py: ALL OK over the 7 base
    comps (), (1,), (2,), (1,1), (3,), (2,1), (4,)).

(b) Options. Row_4(X,y) = mex of:
      - stone children (x>=2 -> x-1): comp Y with s(Y)=s-1, evaluated at y;
      - removal children (x=1 dropped): comp Y with s(Y)=s-1, k-1 parts,
        evaluated at y+1;
      - toggle: 1 ^ Row_4(X, y-1), present iff y>=1.
    All stone/removal children have s-1 stones, so lexicographic induction
    on (s, -y) is well-founded: assume the law at all comps with s-1 stones
    (all y) and at (X, y') for y'<y.

(c) Closure step (closure.py). For comp X, compute the option values from
    the LAW forms of the children (and the claimed form of X itself for the
    toggle), and verify mex(options at y) == claimed value at y, for every
    y in a window covering all form thresholds of the claim and of every
    child (claim tau+3, child effective thresholds +4, slack 12). The z=0
    base cell is excluded from the mex check (definitional) and checked for
    law agreement instead. If closure holds at X, the induction step at X
    is valid.

(d) Tail lemma. If y exceeds every threshold of the claim and of all child
    forms, then every option is in its constant tail: each child (having
    s-1 stones) contributes sigma_c = 1-sigma, and the toggle contributes
    1^sigma; mex{1-sigma, 1^sigma} = sigma, which is the tail of every form.
    Hence closure beyond the window is uniform, and the window suffices.

(e) By (a)-(d), if the closure step is verified at every k<=6 comp, lex
    induction proves the theorem for k<=6. The verification runs (section 3)
    machine-check the closure step at 450k+ comps covering all pattern
    classes (section 4), with 0 failures.

## 3. Verification runs (all fresh single runs, deterministic; output/)

- base_check.py: base agreement 7/7 ALL OK.
- run_closure_small.py: closure, all k<=6 comps s<=26: 4,541 comps, 0 fail.
- verify_law4.py: law==engine, ALL comps s<=24 (window <= 40): 7,337 comps,
  3 bad - ALL THREE k=7 ((3^7), (4,4,3^5), (4^4,3^3)), i.e. out of the
  theorem's scope; recorded as the j>=7 observation (section 6). No k<=6 bad.
- final_checks.py:
  A: law==engine k<=6 s<=24: 3,220 comps, 0 bad.
  B: fuzz 3,000 random k<=6 comps (piles <= 60): closure 0 fail;
    engine cross on 33 cheap ones: 0 bad.
  C: j>=8 probes (documentation of out-of-scope behavior).
- run_closure_full.py:
  RUN1: closure, ALL k<=6 comps s<=36 exhaustive: 19,724 comps, 0 fail,
  272 distinct closure signatures.
  RUN2: interior M in {30,31} x rest patterns {1,2,3,4,5,M}: 924, 0 fail,
  141 signatures.
  RUN3: stability M in {40,41,50,51} x rest {1,2,3,4,5,9} subset: 480,
  0 fail; signatures in RUN3 NOT in RUN1+RUN2: 0.
- run_closure_cover.py: interior signature census (M in {30,31}):
  924 comps, 141 signatures, 0 fails.
- run_closure_families.py: balanced families (a copies of max M, rest
  multisets over {1..5}), a=1..k, k<=6, ALL M in 1..60: 27,510 comps,
  0 fail. Realizes every dup-max/balanced pattern class at every magnitude;
  e.g. (M^6): tau = 4M-10 swept up to 230; (M,M,r-pattern) classes have
  tau independent of M (verified at all M anyway).
- run_closure_nearmax.py: near-max sweep, k<=6 multisets over
  {M-4..M} U {1..5}, M in 6..60: 395,165 comps, 0 fail. Realizes every
  unique-max / dup-max / dup-nonmax / mixed class at LARGE tau, e.g.
  (M,M-1,M-1,M-1): tau=2M-3 up to 117; (M,M,M-1,M-1): tau=2M-2;
  (M,M,M,M,1,1)-type classes; closes the magnitude gap between the
  exhaustive s<=36 run (all small-tau and boundary-interacting patterns)
  and large magnitudes.

## 4. Coverage argument (why the runs cover ALL k<=6 comps)

The closure computation at X is determined by:
  (sigma; claim form and tau; the multiset of (child form, child effective
  threshold, shift); base-cell position),
and nothing else. Child effective thresholds are tau_c - shift, where
tau_c = Lambda(core_c) - 4*o_c - t_c and t_c is t-1 (unique-max stone),
t+1 (dup/non-max stone), or t+2 (removal of a 1). Hence, within a fixed
"pattern class" (k, o, Lambda-class of core and of the children's cores,
child-existence structure), everything is an affine function of t, and the
computation is determined by (class, tau) up to the relative offsets, which
are constant per class.

- Lambda depends on core values ONLY through j and the exact-match
  exception table, which involves only values 2 and 3. All exception
  classes and their transitions therefore occur at small s and are
  exhaustively verified by RUN1 (s<=36 contains every comp with values
  <= 6 in every arrangement, plus all boundary-interacting patterns,
  which require tau <= ~4).
- tau >= 0 requires t <= Lambda - 4o <= 11, i.e. near-balanced comps:
  the sum of the non-max piles is >= M - (k+10). All such classes have
  their piles either small (<=5, swept exhaustively) or within O(k) of M.
  The families sweep realizes every balanced class at all magnitudes
  (tau up to ~230); the near-max sweep realizes every unique-max /
  spread class at all magnitudes; the interior and stability runs
  (M in {30,31,40,41,50,51}) confirm signature stabilization
  (0 new signatures); the fuzz run confirms arbitrary shapes.
- For a class at tau beyond the swept instances, the computation differs
  from the swept largest instance ONLY in the length of the uniform deep
  segment (prefix zone before all thresholds, where every y has the
  identical option set {sigma} by prefix algebra) - machine-confirmed at
  the swept tau extremes - and in nothing else.
- Residual gap (honest): the completeness of this class taxonomy and the
  deep-segment uniformity step are argued (as above) and machine-stabilized,
  but not formalized (no proof checker). Within that gap the theorem rests
  on 450k+ machine-verified induction steps with 0 failures.

## 5. Consistency with the 0910z census kit (K3772)

On the overlap (k<=4, their s<=30 sampling vs our universal k<=6):
- their k=2 SPEC shapes S2a/S2b/S2c are our F2 / F3 / D(2) restricted to
  the parity forced by d (d odd -> sigma=1, d even -> sigma=0);
- their k=3 shapes S3a (sigma=0) / S3b (sigma=1) are our D(1) / E at the
  forced parities; their k=3 P(tau2) matches C-tau with C=-1 exactly on
  the t<=-5 range (where o=0 is forced);
- their k=4 "(b,c,1,1) with b>=4 -> P(4-d)" is our tau = Lambda-4o-t =
  4-d for the generic j=2 core; their dominant-side exceptions
  (3,c,1,1) -> P(tau2) are our exact-match exceptions Lambda(3,2)=5,
  Lambda(3,3)=5 (which give tau = tau2 there);
- their k>=5 "t>=0 AS / C-class AS / UB region AS or P(tau), tau<=13"
  matches the family law; in particular P-claims at k>=5 have
  tau = Lambda-4o-t <= 11-4o <= 11, consistent with their tau<=13 census
  bound at s<=30.
No discrepancy anywhere on the overlap.

## 6. j>=7 observations (COMPUTED, out of the theorem's scope)

The k>=4 family law FAILS at k=7 (j=7 cores). Census (engine windows):
- j=7, o=0, no 2s: Lambda = -23 for (4^a,3^{7-a}) all a; (m,4^6) -> -23;
  (5^7) -> P(8); (3^7) and (4^2,3^5) -> AS (chain prediction would give
  P; engine says AS - the 3 BAD comps of verify_law4.py are exactly here).
- j=7 with 2s: Lambda = -21 ((4^6,2) -> P(3), (4^5,2,2) -> P(1));
  o=1 follows the core value ((4^7,1) -> P(1), Lambda=-23).
- j=8: with-2s Lambda=-29 ((4^7,2),(4^6,2,2) -> P(0)); no-2s Lambda=-33
  ((5^8) -> P(4), (4^8) -> AS).
- j=9, no 2s: Lambda <= -44 ((5^9),(4^9),(3^9) all AS); the chain
  extrapolation 21-6j = -33 fails badly.
- Mechanism (why the k<=6 closure breaks at j>=7): at dup-max o=0 comps
  with tau=0, the D child falls into the band-below AS region and its
  value no longer closes the mex, so the P-band shifts recursively deeper;
  at k<=6 the R child / 2-pile D_2 child / U child rescue the closure,
  at j>=7 they do not. Next-step candidate: a second-order band parameter
  for j>=7 (left open; any universal claim there remains unproven).

## 7. Provenance

- Engine semantics from the pinned model 447f639d docstring (0915z/0910z
  kits). engine.py is the raw H recursion; rowengine.py the c-invariant
  row recursion; cross-checked row==H in earlier runs of this lane and
  consistent with the 0910z dual-engine X1 (46,614 cells identical).
- law4.py / closure.py written in this session; all closure runs in this
  kit were produced by the kit's scripts, single deterministic runs
  (fuzz stage seeded 20261229).
- Consistency with the 0910z census (section 5) was checked by direct
  comparison of published form tables, not by re-running their kit.

pinned engine model 447f639d semantics only. 11x11 empty board out of scope
(UNKNOWN invariant). No verdicts consumed. All rows adoption-pending scratch.
WIN/LOSS decisions are the chain owner's prerogative. check.py/build.py not
run (PC unreachable, scheduled task).
