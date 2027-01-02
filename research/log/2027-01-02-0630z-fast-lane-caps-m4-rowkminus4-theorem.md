# 2027-01-02 0630z fast lane: caps m4 row k-4 stage-1 closed-form theorem (K8507, proved) - fourth-last en_scan row: Lemma D, base-free dominance t_4>t_3 iff k>=9, four-row staircase

Fourth deliverable of this fast-lane execution (after K8505 3bbcdd5b,
K8506 67ee789f, and the k=46..48 row k-3 predictions log 41349e2b).
One level deeper than the K8505 row k-3 theorem: the fourth-last
en_scan row (family row k-4) now has a stage-1 closed-form chain.

## Headline results

1. **Lemma D (fourth lead law)**: the x^{t-4} coefficient of the
   T-FACTOR quotient Q_t(a,x) is
   t^{t-3}(t-1)(t-2)(t-3)(-4a^4+16ta^3-2(9t^2+11t-10)a^2
   +(9t^3+19t^2+4t-24)a-(57t^3-419t^2+1378t-1592))/48, quartic in
   a; 246-point grid verification against the blob-pinned
   published T35 engine.
2. **ROW-KMINUS4 extraction**: P_{k-4}(a) and S_{k-4}(a) as
   explicit quartics, 160-point verification k=6..45.  This is
   the m=4 instance of the general pattern
   P_{k-m} = sum_{j=k-m}^{k-1} C(j,k-m)(k-1)^{k-1-j}
   (a-k+1)^{j-k+m} c_j, now observed at m=1,2,3,4 (general m
   open).
3. **D1'**: t_{k-4,4} = 3(k-1)^{k-1}(k-4)/(k^{k-3}(3k^3+k^2+k+1))
   is base-free and < mu_k for ALL k>=6 (hand proof 10k^3>1).
4. **D2'**: support {0,1,2,3,4} at every base, ncP[0..4]>0
   (240 (k,base) points).
5. **D3' dominance (base-free, hand proof)**:
   ncS[4]ncP[3]-ncS[3]ncP[4] = (k-1)^{k+1}k^{k-3}(k-2)^2(k-3)^2
   G(k) with G(k)=3k^4-12k^3-100k^2-103k-118 (the B-terms cancel;
   144(e4S e3P - e3S e4P) with the closed forms
   eps_P=k^{k-3}(k-1)(k-2)(k-3)(3k^3+k^2+k+1)/12,
   eps_S=(k-1)^{k-1}(k-1)(k-2)(k-3)(k-4)/4,
   e3P=-k^k(k-1)(k-2)(k-3)(k+9)/4,
   e3S=-(k-1)^{k-2}(k-3)(k-2)(k-1)^2(3k^2+15k-118)/12).
   G(8)=-1198, G(9)=1790, G'>0 for k>=8, single root in (8,9):
   **t_4 > t_3 iff k >= 9**, and k=6,7,8 are REVERSED (t_3 > t_4
   at every base).  Same type as row k-3's "t_3>t_2 iff k>=6"
   (K8505 D3), one step later; the reversal window widening by
   one per row depth is recorded as a structural observation
   (conjecture for m>=5).
6. **D6' four-row staircase (hand proof)**:
   t_{k-4,4} < t_{k-3,3} < t_{k-2,2} < mu_k for all k>=6; the new
   step reduces to 14k^3+8k^2+14k+15>0.  Hence the
   threshold-crossing order N4*(k) <= N3(k) <= N2(k) <= NEXP(k)
   is universal for the four deepest rows (N4* = min{N:
   r(N) >= t_{k-4,4}}, base-free).
7. **D4' no-tie (machine window only)**:
   k^{N+k-4}(3k^3+k^2+k+1) = 3(k-4)(k-1)^{N+k-1} has no
   solutions in [N4*-3, N4*+3] for k=6..45; hand p-adic proof
   OPEN.  N4* table recorded (N4*(28)=61, one below the
   published N3(28)=62, consistent with the staircase).

## Verification

Kit `caps-m4row-rowkminus4-theorem-20270102`: P0 (blob-pinned
T35 engine, published output re-checked) + G1..G7, 11,141 checks
ALL PASS, ~2 s, byte-identical across two consecutive runs,
tamper battery 7/7.  Report in output/rowkminus4_report.json,
MANIFEST.sha256 alongside.

## Not claimed (stage-2 candidates)

- Exit law for row k-4 (exit == N4*): needs the no-tie hand
  proof, the increasing-chain base table B0inc4 (t_3 < t_4 FAILS
  at k=6,7,8 - a genuinely new small-k regime), and the count-6
  domain (quartic h4_k(B), the K8503/K8506 analog).
- Full Taylor table (e2/e1/e0) not fitted; only e4/e3 (they carry
  D1'/D3').
- General-m extraction formula: observed m<=4 only.
- 11x11 status UNKNOWN; verdicts not consumed.  check.py /
  build.py not run (PC unreachable this session).

## Session context

0630z fast-lane run, fourth deliverable; session also published
K8505 (3bbcdd5b), K8506 (67ee789f) and the k=46..48 predictions
log (41349e2b).  HEAD at push time: 41349e2b (no parallel pushes
since 07:02Z).  K8507 confirmed free on latest main before push.
