# Muse round 3: constructive routes after the current frontier

You are a finite-geometry research scout. Your job is IDEA GENERATION for a
small, honest pilot campaign, NOT to solve a huge search here and NOT to
repeat searches that are already closed. Do not run heavy jobs. Reason first;
output a ranked menu of genuinely new constructive mechanisms, each with a
concrete finite pilot. Clearly separate (a) provable/derivable claims,
(b) plausible constructions, (c) speculation. Anything about literature that
you recall but cannot verify from the material below must be marked
"unverified memory".

## 1. The object

Let q = 7. W(3,7) is the symplectic polar space on F_7^4 with a nondegenerate
alternating form. It has 400 points, 400 totally isotropic lines, 8 points per
line and 8 lines per point. Aut(W) = PGSp(4,7) (with GSp(4,7) acting through
its projective quotient).

A line-side m-cover is a set S of lines of W such that every point of W lies
on exactly m lines of S; then |S| = 50m (m=2: 100 lines; m=4: 200 lines; m=4
is a line-side hemisystem). Write x_S in {0,1}^400 for its line-incidence
vector; the condition is A x_S = m*1 where A is the 400x400 point-line
incidence matrix of W(3,7).

By the Klein correspondence / duality Q(4,7) <-> W(3,7):
- points of Q(4,7) correspond to lines of W,
- lines of Q(4,7) correspond to points of W,
- incidence is preserved.
Hence a line-side m-cover of W is exactly a POINT m-ovoid of Q(4,7) (a set of
points meeting every line of Q in exactly m points). So our target is:
200-point hemisystems (4-ovoids) of Q(4,7), and 100-point 2-ovoids of Q(4,7).

The q=7 target is one specific parameter choice. We also care about routes
that generalize to other odd q, but a q=7 pilot must be finite and cheap.

## 2. Current computational frontier (treat as reliable, do not redo)

Fixed object Y0: a known 100-line 2-cover of W(3,7) (K2903).

Closed routes (do NOT propose repeating these):
- K3290: valid projective images form a GSp orbit of size about 276 million;
  minimum pairwise overlap is 2; there is no disjoint pair; stabilizer 16.
- K3291: there are 12 Singer-invariant m4 covers; GSp transports all of them
  (they are unsplittable as far as tested). So any new m4 cover should be
  non-Singer (or a genuinely new family), and any new 2-cover should be
  asymmetric or at least outside the already handled behavior.
- K3292: no repair within 40 edits of the best overlap-2 seed (DRAT proof).
- K3293: any 2-cover disjoint from Y0 must have trivial stabilizer in
  Aut(W)=PGSp(4,7): all 14 prime-order classes were checked and every
  invariant 2-cover has forced overlap with Y0 (forced-disjoint count zero
  for all classes).
- K3294: pseudo-involution-invariant line-side 2-covers exist (at least
  1428), but their minimum overlap with Y0 is 9; outer involutions give none;
  all symmetric classes have zero forced-disjoint covers.
- K3296: unfixed global searches found no candidate; integer incidence
  "trades" of volume a=3..7 do not exist; a=8 is untested; CP-SAT stays
  UNKNOWN.
- Earlier work: orbital-profile / level-2 / invariant-Q9.1 searches were
  already done; do not recycle "enumerate subgroup orbits and solve the
  quotient ILP" as a new idea unless you can point to an exact group or
  orbit-splitting mechanism that was provably not of that type.
- A teammate is already implementing the Lansdown-Niemeyer groups B=Omega3(7)
  and A=<B,tau> and testing whether they are invariant under Q-POINT m-ovoids
  m=4 or m=2. Do not duplicate that specific computation.

Known finite geometry background: Singer cycles in PGSp(4,7) give invariant
m4 covers (the 12 above). Q(4,7) has ovoids/spreads (m=1) and the 2-cover Y0
above. We do not know literature constructions of m=4 point hemisystems of
Q(4,q) or of m=2 point 2-ovoids of Q(4,q).

## 3. New literature: Lansdown-Niemeyer, arXiv:1908.08886 (2019)

"A family of hemisystems on the parabolic quadrics": for all odd prime
powers q and d>=2, constructs 2n hemisystems of Q(2d,q) admitting
Omega_3(q) = PSL_2(q), where n is the number of Omega_3(q)-orbits on maximals.
They use the AB-Lemma (Bayens):

AB-Lemma: Let S=(P,M,I) be a two-type incidence structure, A and B subgroups
of Aut(S) such that (1) B normal in A, (2) A and B have the same orbits on P,
(3) each A-orbit on M splits into two B-orbits. Then there are hemisystems
admitting B (the paper states "2m hemisystems ... where m is the number of
A-orbits on maximals"; the precise exponent/2n wording is in Theorem 1.1: 2n
hemisystems where n is the number of Omega_3(q)-orbits on maximals). A
hemisystem is obtained by choosing a representative from each A-orbit on M
and taking the union of its B-orbits.

For d=2, Q(4,q): V is 5-dimensional over F_q with basis z,e0,f0,x,y and
quadratic form kappa(v)=beta(v,v)/2, where (e0,f0) is a hyperbolic pair,
<z> anisotropic, and U=<x,y> is an anisotropic (elliptic) plane. Decompose
V = W perp U with W=<z,e0,f0> a 3-dimensional parabolic (orthogonal) space.

  B = Omega(W) = Omega_3(q) = PSL_2(q), acting as Omega_3(q) on W and
  identically on U. Choose tau in O(V) which is diag(-1,1,1) on W (or the
  unique involution fixing p^perp pointwise in the geometric description;
  tau acts as -1 on z and +1 on e0,f0,x,y). Let A = <B,tau>, with B normal of
  index 2 in A.

  They prove: A and B have the same orbits on the POINTS of Q(4,q), and each
  A-orbit on the LINES (maximals) of Q(4,q) splits into two B-orbits.
  Hence their hemisystem is a B-invariant subset of Q-LINES meeting each
  Q-POINT in (q+1)/2 lines. In W language: a subset of W-POINTS meeting every
  W-LINE in (q+1)/2 points, i.e. a POINT-SIDE W hemisystem. It is NOT our
  line-side m4 / Q-point-side 4-ovoid.

Geometric description from the paper's conclusion: p is a point of
PG(2d,q) with p^perp elliptic; tau is the unique involution fixing p^perp
pointwise; ell is a hyperbolic line of p^perp; B is the derived subgroup of
the pointwise stabilizer of <p,ell>^perp. For d=2, <p,ell> perp is an
elliptic plane; B is PSL2(q) fixing that plane pointwise.

The paper also mentions: Cossidente-Pavese constructed hemisystems of
Q(6,q), q odd, admitting PSL2(q^2); for d=2 prior constructions by Feng,
Momihara, Xiang ("A family of m-ovoids of parabolic quadrics", JCTA 140
(2016) 97-111) and by Cossidente-Culbert-Ebert-Marino ("On m-ovoids of
W_3(q)", FFA 14 (2008) 76-84). Be careful: in the literature "m-ovoid of
Q(4,q)" vs "m-ovoid of W_3(q)" are different point-side objects; Q(4,q) and
W(3,q) are dual, so saying "m-ovoid of W_3(q)" only gives the side that is
line-side for Q, i.e. point-side W, NOT our line-side W object. Likewise
check which side each paper's "hemisystem" lives on.

## 4. What we want from you

Ranked constructive routes for:
(1) Non-Singer line-side m4 covers of W(3,7) / 200-point hemisystems
    (4-ovoids) of Q(4,7). Consider, if you can make them concrete and
    genuinely different: adapting/dualizing/twisting the LS B or A
    construction; other literature families or groups; AB-Lemma in the
    reversed incidence structure; field reduction / subfield / tensor
    constructions; importing or lifting constructions from other GQ/dual
    polar spaces; switching/trades from the known Singer m4 covers or from
    2-covers; algebraic constructions (cyclic, relative difference sets,
    bent functions, hemisystems from strongly regular graphs); etc.
(2) Asymmetric 2-covers, or a 2-cover disjoint from Y0 / proving none.
    Since any Y0-disjoint 2-cover has trivial stabilizer, symmetry routes are
    only useful if they give a structured trade; consider trades of volume
    a=8 (the first untested volume), switching along subconfigurations,
    building 2-covers as unions/differences of known m4 or invariant 2-covers,
    needle-in-haystack seeded local search, SAT/CP-SAT symmetry-free
    formulations, or a proof that no disjoint 2-cover exists.
(3) Q9.1 or variant only if truly novel and not invariant orbital-profile.

For EACH idea give:
- Name and one-line mechanism.
- Why it is not already closed / what exact gap in the frontier it exploits.
- Exact finite pilot on q=7 (or smallest informative q if a generic
  construction is the point): objects to build, group/field, algorithm, size
  estimate, expected runtime, decisive pass/fail criterion. It must be
  something a researcher could implement in a few hours in Python/Sage/GAP,
  not "run a bigger search".
- Honest weakness / probability of success / what could make it fail; whether
  a negative pilot would be informative or merely inconclusive.
- How it generalizes, if at all.
- Verdict: PILOT-WORTHY (rank order), SPECULATIVE, or KILL (with reason).

Explicitly list and kill weak ideas (including tempting traps like confusing
the two sides under duality, retrying invariant orbital profiles, trusting
unverified literature side assignments, or "just add more compute").
End with a ranked top-3 with concrete first commands/pilots, and a short
"what we would learn even from failure".

Keep the final answer under roughly 3000 words, dense and technical. Prefer
exact group names, matrices, orbit sizes, and formulas over generalities.
