# 2027-01-01 0830z fast lane (continued 3): Theorem J2-ROW-CLOSED (K8429)

## Context

Same session as K8427 (DA-ROW-CLOSED, commit d4c83f6c).  After
publishing the k=a diagonal row, the natural next target was the
first off-diagonal row k=a-1 (K8401's j=2 slice), which is exactly
the a=k+1 exception row of AK1-UNIV (K8425) - the cell family of
K8425's open problem (a).

## What was done

1. **STIR-TOP3 reduction**: extended K8427's STIR-TOP2 to three top
   coefficients: Delta^{a-1}P(0) = (a-1)!*([t^{a-1}]P + C(a,2)[t^a]P
   + S(a+1,a-1)[t^{a+1}]P), S(a+1,a-1) = C(a+1,3)+3C(a+1,4).

2. **e_{a-1} pairing derivation** (11 terms) with per-term machine
   pins.  **Actual derivation error found and fixed**: the t5 pin is
   -S3*v^{a-1}, not -S3*v^{a-2}.  v=1-only verification cannot catch
   this (v^{a-1} = v^{a-2} = 1 at v=1); the v>=2 grid exposed it
   (399/441 mismatches at a in [5,25] x v in [0,20] before the fix).
   The kit's tamper T2 permanently detects this exact error.
   Second error of the same kind this session: my quick verification
   script initially called NumL_a(a-1, a, v) with the wrong argument
   order (t=a instead of the t=0 difference) and dropped e_a's
   -2v^a term; the "everything fails" output was the tell.  Both are
   lessons in "verify the verifier against a known-good pin before
   trusting a full-grid mismatch report".

3. **General-v closed form verified**: 473/473 on the dense grid
   (a in [5,25] x v in [0,20] + sparse a in {30,40,60,100}), then
   TIE-UNIV consecutive runs (10 = 4j+2 points at j=2) for
   v in [0,150] u {200,500,1000} universalize the tie per v.

4. **Collapses and sign theorems**:
   - v=1: D1 = 2^{a-6}F + G, F = -q/4 with q = 3a^4-26a^3+73a^2-50a+216,
     positivity chain q(5)=416, q'(5)=230, q''(5)=266, q'''>0 (a>=5).
     => AK1-V1-UNIV: the a=k+1 row is v=1-negative for ALL k >= 2
     (with K8425 pins a=3,4).  Answers the v=1 part of K8425 open (a).
   - v=2: D2 = 3^{a-6}P + 2^{a-1}Q, certificates P<0 (a>=15:
     33*15-464=31, disc -18509552<0 - note: my hand value -18502352
     was wrong by 6800; the machine caught it, third lesson of the
     session), Q<0 (a>=3), window [5,15) => negative for all a>=5;
     with the K8425 pin a=4 => all a>=4, a=3 (+8) unique exception.
     Sharpens K8401 STAIR-T0 (v=2,j=2) a>=6 -> a>=4, second proof.
   - v=3: D3 = 4^{a-6}P3 + 3^{a-3}Q3, certificates (45*35-1526=49,
     disc<0; Q3<0 a>=2), window [5,35) => NEG iff a in {5} u [32,inf).
     **Independently re-derives K8401's A_2(v=3)=32** (their j=2 is
     this row) by a different method (explicit closed form + quadratic
     inequality certificates vs their EXP-POLY/TIE-UNIV + Taylor
     certificates).  a=5 pin (-41472) is outside their domain a>=6.
   - v=0: closed form is identically 0; this is the j=2 instance of
     K8425's v=0 structural vanishing (k<=a), positioned as a
     consistency tie, not a new claim.  Structural identity
     NumL(a,t,0) = -(t)_{a+1} machine-confirmed.
   - v-lead tie: [v^{a-1}]d_{a-1} = 3(a-5)C(a,2)(a-1)! (K8422
     NUML-LEAD at k=a-1; confirms the K8427 log memo).

5. **AK1 exception-row synthesis**: the "exception set is exactly
   {1,2}" pattern (K8425 AK1-UNIV, proven k in [5,8], observed
   k in [9,13]; T9/T10-EXACT proved k=9,10) holds only for
   k in [5,30]: from k=31 (a=32) the v=3 entry joins, i.e. the
   exception set grows to {1,2,3}.  Row-direction (a=k+1) structure,
   orthogonal to the fixed-k T_k-EXACT exception-row law.

## K-number

K8428 was taken by the 0820z lane (T10-EXACT, commit 3be5646249,
which also renumbered their K8427->K8428 per the AGENTS.md
first-published policy after our K8427).  This item is K8429
(availability re-checked immediately before push).

## Operational notes

- The sandbox execution environment was reset mid-session (workdir
  wiped); the engine + closed form were rebuilt from the conversation
  record and all verifications re-run from scratch before the kit was
  finalized (the 473/473 grid was re-established, then the kit).
- GitHub file listing caps at 1000 entries alphabetically; K84xx
  items are beyond the cap.  search_code located K8401's item
  (K8401-caps-m4row-stair-t0.md) and its kit, which was essential for
  correct positioning (their j = a+1-k convention means their j=2
  slice IS this row; their A_j tables gave the A_2(v=3)=32 tie).
- check.py/build.py not run (PC unreachable).  Verdicts NOT consumed.
  11x11 empty board UNKNOWN.  WIN/LOSS adjudication is the chain
  owner's exclusive right.

## Open problems handed forward

(a) v=4 threshold A_4 for the j=2 row: negative only at a=5 within
    a in [5,800] (finite observation via closed form); the exact
    A_4 (where the (v+1)^{a-6}P_v term dominates again) is unknown
    and grows fast with v.  A general v-direction staircase law
    (fixed j=2, thresholds A_v) is open; K8401 covers the
    j-direction (fixed v, thresholds A_j).
(b) STIR-TOP generalization: the top-(j+1)-coefficient Stirling
    reduction should give closed forms for the whole j-th
    off-diagonal row k=a+1-j; j=3 (k=a-2) is the natural next
    target.  The e_a/c_a reuse pattern suggests only the new
    e_{a-j} functions need deriving.
(c) The v=1 column for general j (K8425 open (a) full answer):
    NumL(k+1,t,1) = 0 for t <= floor(k/2) and 4t1+2t2-2t3-t4 only
    on t in (k/2, k] (K8425's structural observation) is the
    starting point; j=2 is done here.
(d) Bivariate closed form: P_v, Q_v as explicit polynomials in
    (a, v) for the two-base collapse D_v = (v+1)^{a-6}P_v(a) +
    v^{a-3}Q_v(a) would subsume the per-v collapses; the v=1,2,3
    pins here are the first three data points.
