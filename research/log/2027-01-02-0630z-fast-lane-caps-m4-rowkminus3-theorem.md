# 2027-01-02 0630z fast lane: caps m4 row k-3 universal closed-form theorem (K8505, proved) - third-last en_scan row closed, canonical count-5 census with three last-step dips

Sixth deliverable of this fast-lane execution (after K8500 f27c59a4b6,
k45 prelim df7ac23e72, K8501+K8502 df16fa79, K8503+predictions
9c67b020/2c8b43ab by the parallel 0545z run).  One level deeper
than the K8501 row k-2 theorem: the third-last en_scan row
(family row k-3) now has a complete closed-form chain.

Numbering note: this item was drafted as K8504 but renumbered to
K8505 before push: the misere-swap lane published
K8504-misere-swap-exact-h-pairs-vle4 (6f345f56e, 06:49Z) while
this kit was being finalized.

## Headline results

1. **Lemma C (third lead law)**: the x^{t-3} coefficient of the
   T-FACTOR quotient Q_t(a,x) is
   t^{t-2}(t-1)(t-2)(8a^3-24a^2t+(21t^2+21t-20)a-129t^2+591t-876)/24,
   cubic in a; 258-point grid verification against the
   blob-pinned published T35 engine.
2. **ROW-KMINUS3 extraction**: P_{k-3}(a) and S_{k-3}(a) as
   explicit cubics (substitution into the extraction
   identities), 168-point verification k=4..45.
3. **Full Taylor table**: all eight standard coefficients
   (alpha/beta/gamma/delta for P and S) in closed form,
   machine-fitted and verified k=5..45.
4. **D1**: t_{k-3,3} = 5(k-1)^{k-1}(k-3)/(k^{k-2}(5k^2+2k+2)) is
   base-free and < mu_k for ALL k>=4 (hand proof 12k^2>2).
5. **D3**: t_3>t_2 iff k>=6, base-free via the Wronskian
   W = k^{k-2}(k-1)^{k+1}(k-2)^2(k^3+2k^2-35k-46)/6 with the
   identity ncS[3]ncP[2]-ncS[2]ncP[3]=12W; increasing chain
   t_0<t_1<t_2<t_3 from B0inc(k) (k+2 for k>=8, 18 at k=7, 56 at
   k=6); k=5 REVERSED at every base.
6. **D4 no-tie (hand proof, all cases)**:
   k^{N+k-3}(5k^2+2k+2)=5(k-3)(k-1)^{N+k-1} has no integer
   solutions (odd prime p|k outside {3,5}; p=3 and p=5 v_p
   balance; k=2^alpha v_2).
7. **D5 exit law**: row k-3 fails exactly on N < N3(k) =
   min{N: k^{N+k-3}(5k^2+2k+2) >= 5(k-3)(k-1)^{N+k-1}}; at
   canonical bases exit==N3 for ALL k=7..45 (39/39; k=28..45
   18/18 gated in G6, k=7..27 21/21 gated in G9).  k=6 is the
   domain boundary (canonical base 8 < B0inc(6)=56, exit=2>1).
8. **D5b canonical count-5 census (NEW this session)**: count
   exactly 5 on the failing range fails at exactly THREE k:
   10 (dip {9:2}, r(9) in (t_1,t_2)), 17 (dip {27:3}, r(27) in
   (t_0,t_1)), 28 (dip {61:3} = the published K8494 anomaly
   (61,25):3, now explained as r(61) in (t_0,t_1]).  ALL three
   are single LAST-STEP dips at N=N3(k)-1; count-5 is
   equivalent to r(N3-1) <= t_0(B), so the domain is governed by
   the cubic h3_k(B) = S_{k-3}(B) - r(N3-1)P_{k-3}(B) >= 0 (the
   row k-3 analog of K8503's B1(k); open next rung).
9. **D6 staircase**: t_{k-3,3} < t_{k-2,2} < mu_k for all k>=4
   (9k^2+11k-8>0), hence N3<=N2<=NEXP universal for the three
   deepest rows; the m=1,2,3 "deepest threshold decreases with
   depth" mechanism is now closed-form.
10. **D7 segments**: [N3,N2) = {k-1:3, k-2:4}, [N2,NEXP) =
    {k-1:3} at canonical bases k=28..45 (18/18).
11. **K8494 anatomy cross-check**: row k-3 exits match the
    published anatomy 8/8 (k=28..35); the k=28 dip equals the
    published anomaly exactly.

## Method notes

- Discovery path: Lemma C by sympy interpolation from exact
  engine values, then the ROW-KMINUS3 extraction by matching
  the s^{k-3} slot contributions of Q_k and the shifted
  Q_{k-1}; the Taylor table then fell out by standard-coefficient
  fitting; D1..D7 followed the K8500/K8501 playbook (Newton
  support, Wronskian, no-tie p-adics, exit law).
- The small-k canonical extension (G9) was added after the main
  kit passed: probing k=6..27 at canonical bases found the two
  new count-5 failures (k=10, 17) and confirmed exit==N3 for
  k=7..27; all dips sit at N=N3-1, which pinned count-5 to the
  single binding inequality r(N3-1) <= t_0 and produced the
  h3_k(B) next-rung question.
- Relation to the parallel 0545z run: their K8503 count-4 domain
  (row k-2 canonical failures at k=6,9,14,18,23, all k<28) has
  a DIFFERENT failure pattern from row k-3 (k=10,17,28); the
  row k-3 census includes a failure at k=28, i.e. inside the
  range where row k-2 count-4 holds canonically.  The h3/B3
  domain computation is the natural next deliverable.

## Kit verification

Kit `caps-m4row-rowkminus3-theorem-20270102`: P0 provenance
(blob-pinned published T35 engine 3f36104f..., published output
PASS re-checked), G1 Lemma C grid, G2 extraction grid, G3
support {0,1,2,3} + t3 closed form + Taylor table, G4 Wronskian
identity + both-direction dominance + B0inc table + k=5
reversal, G5 no-tie around N3, G6 exit law + count-5 + dip
location + segments (canonical k=28..45) + K8494 anatomy 8/8,
G7 staircase k=4..59, G9 canonical small-k extension
(k=6..27: exit==N3 21/21, dips exactly {10:(9):2, 17:(27):3},
k=6 boundary), G8 tamper 7/7.  20,146 checks ALL PASS, rerun
byte-identical, ~6 s.

## Watch items (falsifiable)

- k=46 table: row 43 exit should be N3(46); canonical count-5
  should hold unless h3_46(a0(46)-2) < 0 (first live test of
  the D5b census beyond k=45).
- B3(k) domain of h3_k(B) >= 0 (cubic, K8503 B1 analog): open;
  k=10,17,28 have canonical base outside the domain.
- Lemma D / x^{t-4} (row k-4, quartic families): next rung of
  the ladder.

## Limits

Universal (hand or symbolic-identity): ROW-KMINUS3 extraction,
D1, D3 base-free part + Wronskian identity, D4, D6.  Lemma C is
computer-algebra-assisted with independent grid verification
(258 points).  Machine-verified on recorded grids only: D2
support, D3 base-dependent chain (B0inc table), D5 canonical
39/39 (k=7..45), D5b census (k=6..45 canonical), D7 segments.
NOT claimed: count-5 for all bases (needs h3_k(B)>=0, open);
exit law for k<=5 (k=5 order-reversed) and k=6 canonical bases
(below B0inc); table-level first-pass law (rows k-4 and
deeper).  check.py/build.py not run (PC unreachable, scheduled
task).  11x11 empty board UNKNOWN; verdicts NOT consumed; WIN/
LOSS adjudication is the chain owner's prerogative.
