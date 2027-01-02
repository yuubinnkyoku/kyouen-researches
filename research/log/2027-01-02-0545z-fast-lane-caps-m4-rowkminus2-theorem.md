# 2027-01-02 0545z fast lane: caps m4 row k-2 universal closed-form theorem (K8501, proved) + t35 taylor-certificate audit (K8502, verified)

Third and fourth deliverables of this fast-lane execution (after
K8500 row k-1, commit f27c59a4b6, and the k=45 en-scan prelim
log, commit df7ac23e72).  The row k-2 theorem is the
one-level-deeper sibling of K8500: where row k-1 needed only the
lead coefficients (Lemma A), row k-2 needs the SECOND lead
coefficients (Lemma B), and the row turns out to be QUADRATIC in
a with a three-position Newton support, a no-tie gcd+v2 lemma,
a base-free exit formula N2(k), and a fully explicit dominance
analysis.

## Headline results (K8501, kit caps-m4row-rowkminus2-theorem-20270102)

1. **Lemma B (second lead law), t>=2, a>=t+1**: the x^{t-2}
   coefficient of the T-FACTOR quotient Q_t(a,.) is
   t^{t-1}(t-1)(-2a^2+5at-29t+62)/2.  e_2=(e_1^2-p_2)/2
   bookkeeping with Faulhaber sums; the degree-(a-1) terms
   t2/t4/t6 carry an EXTRA factor t in the x^{a-2} bracket
   (the one subtle point; omitting it was the initial bug, caught
   against the pinned engine).  Expansion carried out with
   sympy assistance (stated as such, NOT claimed as by-hand);
   machine-verified at 176 grid points, 0 mismatches.
2. **Theorem ROW-KMINUS2, k>=3, a>=k+1** (extraction identities
   P_{k-2}=(k-1)[c_{k-2}+(a-k+1)c_{k-1}],
   S_{k-2}=(k-1)d_{k-2}[1+(k-2)(a-k+1)]+(k-1)^2 d_{k-3}; both
   closed forms quadratic in a; 172-point verification).
3. **C1**: t_{k-2,2}=2(k-2)(k-1)^{k-1}/((2k+1)k^{k-1}) is
   BASE-FREE (j=2 Newton ratio of two quadratics) and strictly
   below mu_k for all k>=3 (ratio 2k(k-2)/((2k+1)(k-1))<1 iff
   3k>1).  Row k-2's deepest position sits below the row k-1
   tie line at every k.
4. **C2**: support exactly {0,1,2} at every base (210 points).
5. **C3 dominance**: t_2>t_1 iff k>=4 (sign of
   k^3+14k^2-79k+64, -20 at k=3, strictly increasing after);
   t_1>t_0 iff g(k,B)<0 (explicit quadratic in B; B0(k) computed
   for k=4..45, max 46).
6. **C4 no-tie (all cases)**: (2k+1)k^{N+k-2}=2(k-2)(k-1)^{N+k-1}
   has no integer solutions k>=3, N>=1.  Odd prime p|k cannot
   divide the RHS (p|k-2 => p|2; p|2k+1 => p|1), so k=2^alpha;
   then v_2(LHS)=alpha(N+k-2)>=6 vs v_2(RHS)=2.  Machine-checked
   around N2 for k=3..45.
7. **C5 exit law**: nbad(row k-2)=[r<=t_0]+[r<t_1]+[r<t_2];
   under C3 dominance nbad=0 iff r>t_2, so the exit is
   N2(k)=min{N>=1: k^{N+k-2}(2k+1)>=2(k-2)(k-1)^{N+k-1}}
   (base-free explicit formula) for every k>=4, B>=B0(k).
   Count exactly 4 on the failing range additionally needs
   t_0>=r(N2-1) (base-dependent): machine-verified at canonical
   bases for ALL k=28..45 (18/18, exit==N2, count 4, pure
   {k-1:3} segment [N2(k),NEXP-1], length series
   1,1,2,1,2,1,2,1,2,1,2,2,1,2,2,1,1,2).  N2(45)=123 matches
   the k45 prelim's pure {44:3} pair at N=123,124.  NOTE: the
   sibling prelim logs' "terminal 3-run length" series
   (2,1,2,5,4,4,4) could not be reverse-engineered to any
   consistent definition (pure-singleton run, clean-staircase
   suffix, NEXP-lastdip-1, exit-row offsets all fail for some
   k); the convention ambiguity remains open and is recorded in
   K8501.  The remaining gap to a universal count-4 law is a
   base-free sign analysis of t_{k-2,0}-r(N2(k)-1)
   (next candidate), after which the table-level first-pass law
   needs only the OTHER rows (k-3 and deeper).

## Kit verification

P0 provenance (t35 script blob 3f36104f… + published output ALL
PASS), G1 Lemma B (176 points), G2 closed forms (172 points,
k=3..45), G3 t_{k-2,2}+mu_k (210 points), G4 support (210
points), G5 dominance signs + B0(k) (252 points), G6 no-tie
around N2 (k=3..45; k=3,4 are N2=1 boundary cases recorded as
r(1)>t_2, "no below-side witness in N>=1"), G7 exit law at
canonical bases (k=28..45, 18/18), G8 tamper 7/7.  195,967
checks, PASS, rerun byte-identical.

## Development bugs found and fixed (recorded in the kit README)

Two latent defects in the published T35 script's polynomial
helpers surfaced when evaluating families at SMALL bases:

1. `newton_eval` silently returns 0 for a<x0 (the
   `comb(w,j) if w>=j else 0` convention drops ALL terms
   including j=0 when w<0).  All published kits evaluated only
   at a>=x0, so no published number is wrong.  The kit now
   converts families to Taylor coefficients once
   (`comb_to_taylor`) and evaluates exactly everywhere.
2. `newton_to_taylor` uses Stirling numbers of the SECOND kind
   where the SIGNED FIRST kind is required: it does not
   reproduce its own interpolated values.  The T35 kit uses it
   only in the redundant "Taylor certificate" positivity gates.

## K8502: the taylor-certificate audit (kit caps-m4row-taylor-audit-20270102)

Because (2) touches published claims ("all-nonneg Newton AND
Taylor certificates" in the T35 README), the audit recomputed
the CORRECT Taylor certificates for the exact same value lists
of all three T35 Taylor gates (G3: 35 rows + exception, G4:
S34_i + E123_i at a=123, G6: 87 shift slices): **193/193 are
nonneg** (exception and G6 slices strictly positive).  Every
published claim SURVIVES the correction; only the gate tested
the wrong polynomial.  No revision of any published result is
needed.  Audit kit: 10 fail-closed checks + 193 certificates,
PASS, rerun byte-identical, P0a demonstrates the bug and
self-tests the correct conversion against newton_eval.

## Next candidates

- Base-free sign analysis of t_{k-2,0}-r(N2(k)-1) (completes the
  universal count-4 law for row k-2).
- Row k-3 and deeper: needs Lemma C (x^{t-3} coefficient, e_3
  bookkeeping); the families become cubic and the support grows
  to 4 positions; the exit formula should become a
  "N3(k)=min{N: ...}" with a 3-term inequality.
- Table-level first-pass law: with rows k-1 (K8500) and k-2
  (K8501) universal, the law reduces to a threshold-dominance
  statement over the remaining rows.
- Terminal-run convention: reconcile the sibling prelim logs'
  "terminal 3-run length" series with the NEXP-N2 definition
  (K8501 note).

## Limits

Universal claims are hand- or symbolic-identity-proved (Lemma B
is sympy-assisted with per-grid-point machine verification;
stated honestly).  The kit machine-verifies on the recorded
grids only.  T-FACTOR exactness for ALL a>=2 cited from K8423
(proved) and re-verified on the grid.  check.py/build.py not run
(PC unreachable, scheduled task); generated-area rebuild
deferred to integration.  11x11 empty board UNKNOWN; verdicts
NOT consumed; WIN/LOSS adjudication is the chain owner's
prerogative.
