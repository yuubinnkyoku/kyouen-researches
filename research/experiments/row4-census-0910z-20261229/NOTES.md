# NOTES - Row_4 (c=4) master-classification census & law (0910z fast lane, part 2)

Date: 2026-12-29 (~10:15-10:50Z). Kit: research/experiments/row4-census-0910z-20261229/
Engine scope: pinned engine model 447f639d semantics. Row_4(X,y) = H(y+B(X)-4, X, y),
B = s+k-1, sigma = s mod 2, t = 2n-B, tau2 = s-k-2n+4 (t+tau2 = 5-2k).
11x11 empty board is out of scope (UNKNOWN invariant). No verdicts consumed.

## 0. Coordination

- 1020z fast lane declared the Row_4 master-classification THEOREM lane at
  10:19:46Z (commit 5e7592c1, planned item K3771). This kit is the EXPERIMENTAL
  foundation for that lane: full census, complete k<=4 law conjecture,
  k>=5 AS regions, and the child-coordinate/closure facts a proof needs.
  This kit makes NO universal claim (status: computed).
- K3767 (0910z part 1) covered C & t<=-3 all-sigma at s<=24 (978 comps).
  This kit extends it in two directions: the FULL C range t in [6-2k,-1]
  (including the shallow part t in {-1,-2}) and s<=30 (4118 comps).

## 1. Engines (dual, independent)

- ENG-A (row recursion, c-invariant): stone child same y, removal child y+1,
  toggle 1^row(y-1); R = y+B-4. Well-founded on lex (s,-y).
- ENG-B (raw H): direct H(R,X,z) per the pinned docstring; Row_4 = H(y+B-4,X,y).
- X1: 46,614 cells identical, all comps s<=16, y<=50.

## 2. Census (all compositions, exact values, not samples)

- s<=20, y<=70: 2,713 comps. Full dump: output/census_big_s20_y70.txt
  (regenerable: python3 census_big.py 20 70). Form map: output/census_kt_s20.txt.
- Every window is eventually-sigma with a finite prefix (2,713/2,713, C7).
- Only 9 distinct SPEC shapes exist (all at k<=3; k>=4 has NONE):
    k=3: S3a(sig=0)=[0,2,0,0,...] (26), S3b(sig=1)=[2,0,2,1,1,...] (25)
    k=2: S2a(sig=1)=[0,2,0,2,1,1,...] (9), S2b(sig=0)=[2,0,2,0,0,...] (8),
         S2c(sig=0)=[0,0,2,0,...] (1: (1,1))
    k=1: (1,)=[1,1,1,0,2,1,...], (2,)=[0,0,0,2,0,...],
         (3,)=[1,0,2,0,2,1,...], (4,)=[0,2,0,2,0,...]

## 3. The law (CONJECTURE, machine-verified; law_row4.py)

k=1: n>=5 -> AS; (1,)(2,)(3,)(4,) fixed windows.
k=2: t>=4 AS; t=3 S2b; t=2 S2a; t=1 P(4); t=0 P(5) except (2,1) S2a;
     t=-1: (1,1) S2c, (2,2) P(4), (a,a)>=3 P(6).
k=3: t>=1 AS; t=0: (n,n-3,1) S3a else AS; t=-1: (n,n-2,1) S3b else AS;
     t=-2: (n,n-1,1) P(3) else S3a; t=-3: (1,1,1) AS, (n,n,1) P(4) else S3b;
     t=-4: (2,2,2) S3a else P(3); t<=-5 P(tau2).
k=4: t>=0 AS; all-{1,2} -> P(#2s-2); (b,c,1,1) with c>=1 (c=1 means three
     1s), b>=4, d=b-c<=4 -> P(4-d); t<=-3 else P(tau2); t in {-2,-1} else AS.
     [The (b,c,1,1) family REQUIRES b>=4: (3,3,1,1)->P(2)=P(tau2),
      (3,2,1,1)->P(1)=P(tau2), (3,1,1,1)->P(0)=P(tau2) are dominant-side.]
k>=5: t>=0 AS (827 comps s<=30); C-class (t<0, tau2<0) AS (4118 comps s<=30).
     t<0 & tau2>=0 (UB region): NO SPEC forms; AS or P(tau), tau<=13 at s<=30.
     P-band at k>=6 is a bounded WINDOW in t (AS below it too), unlike k=4,5.

Verification (verify_law.py): all comps s<=30 k<=4 + s<=26 k>=5-scope,
y<=60: 4,816 in-scope, 0 fails; + 4,000 random k<=4 comps s in [31,44]: 0 fails.
headline.py: C&k>=5 4,118 comps s<=30 y<=90: 0 fails; k>=5&t>=0 827: 0 fails.

## 4. Child-coordinate facts (for the proof lane)

Children of Row_4(X,y) (all have s-1 stones, sigma_c = 1-sigma):
- U (unique-max stone): (k, t-1, tau2+1), same y
- D (dup-max / non-max stone): (k, t+1, tau2-1), same y
- R (removal of a 1): (k-1, t+2, tau2), evaluated at y+1
- toggle: 1^Row_4(X, y-1)
C-class membership of children (C = t<0 & tau2<0, forces k>=4):
- U in C iff tau2<=-2; U leaves C at tau2=-1 -> lands at (k, 5-2k, 0) [UB]
- D in C iff t<=-2; D leaves C at t=-1 -> lands at (k, 0, tau2-1) [AS region]
- R in C iff t<=-3 and k-1>=5; for k=5, R lands at k=4 with
  t_R = t+2 in {-2,-1} (C(k=4), mixed P(1)/P(0)/AS) or t_R>=0 (AS)
- R child of a k=5 C-comp always has t_R >= -2 (tau2 invariant, k=4 identity
  tau2 = -3-t); so the k=4 deep P(tau2) region is NEVER hit from k=5 C.
- (n,1^(k-1)) in C is impossible for k<=6 (needs k+4 <= n <= 2k-3);
  for k>=7 it exists but its U child stays in C.
AS-closure mechanism (mex conditions for Row_4(X,.) = all-sigma):
- sigma=0 (sigma_c=1): closes iff every child value avoids 0 at the used
  positions; AS(1), P0(1)=[2,1,1,...], P1(1)@y+1 all qualify.
- sigma=1 (sigma_c=0): closes iff no child value is 1 anywhere and some
  option is 0 at each y (the D child in C, or the U child, provides it;
  toggle provides it for y>=1).
These two conditions are the only mechanism behind C1/C2; a proof by joint
induction (T: C&k>=5 AS; L1: k>=4 t>=0 AS; UB: {AS,P0}; M4: C(k=4)
{AS,P0}/{AS,P1}; k=4 t=-3 {P0,P2}; k=3 t=0 {S3a,AS}; k=3 t=-1; k=2/k=3
SPEC tables) reduces to finite mex tables + realizability invariants.
Not completed this run: the k>=5 P-band form criteria (two interleaved
families tau4 = tau2-2(k-4) and tau2-2(k-4)-2 at k=5, all-2s AS exceptions)
remain census-only.

## 5. Provenance

- Engine semantics from the pinned model 447f639d docstring (0915z/0910z
  kits). All engines in this kit written fresh in this session; ENG-B is a
  from-docstring reimplementation cross-checked against ENG-A (X1).
- Census/classification code paths independent of the 0915z kit's
  verify_row3.py (which is a corrupted revision on main; see K3766 X9).
- All outputs in this kit were produced by the scripts in this kit,
  single runs, deterministic (no RNG except verify_law.py's seeded random
  stage, seed 20261229).

pinned engine model 447f639d semantics only. 11x11 empty board out of scope
(UNKNOWN invariant). No verdicts consumed. All rows adoption-pending scratch.
WIN/LOSS decisions are the chain owner's prerogative. check.py/build.py not
run (PC unreachable, scheduled task).
