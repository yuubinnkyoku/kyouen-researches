# DEF5-D8 two-lane independent extraction equivalence (0745z fast lane, 2026-12-28)

DEF5-D8 point: H(s-5, X, s-13), sum(X)=s, s>=13 (kappa=5, D=8).
Engine pin: engine.js sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (git-blob 563e361faff9935ce7f96d607923a7c2905f5a5a).

## 0. Provenance (why this kit exists)

This lane (0745z) independently extracted the full DEF5-D8 class law from the
census s=13..24 (7,066 families) and completed the entire verification stack
(census/OOS/far-OOS/TAMPER/Py xcheck) plus the V18 battery BEFORE checking
latest main. The pre-push check then detected that the parallel 0740z lane had
published K3623 (commit 5999d712, 07:54:09Z) containing the same DEF5-D8 law
(plus DEF5-D9) with the same verification envelope. Following the K3607/K3610/
K3616/K3617 precedent, the unpublished portion is published here as a two-lane
independent extraction equivalence verification: my extraction
(claims_def5d8.js) vs the K3623 canonical claims (canon_claims_def5d8.js,
git-blob 115a411fd450eddf21d31d6a1483bef9227795ee, fetched byte-exact) vs the
pinned engine, over the FULL in-domain envelope s=13..34.

## 1. My independent extraction (claims_def5d8.js)

Value function par(s) = 2*(1-(s%2)) (kappa alternation DEF5=par, 4th point).
Classification identical to K3593..K3623 (r=#1s, Y=X minus 1s, mu=min(Y),
R=Y minus 2s, j=#2s, mn=min(R), n3=#3s).

- ones -> par(s)
- m1: m=2 -> 1 (singularity; in-domain X=[2,1^r], r>=11); m>=3:
  r=0->0, r=1->1, r=2->0, r=3->1, r>=4->par(s)
- p2: r=0->0, r=1->0, r=3->1, else par(s) (r=2 and r>=4)
- p3: r=2->0, r=3->1, else par(s)
- mu5: r=0->0, r=1->1, r=2->0, r=3->1, r>=4->par(s)
- mu4: r=0->par(s), r=1->1, r=2->0, r=3->1, r>=4->par(s)
- mu3n1: r=0->1, r=1->par(s), r=2->0, r=3->1, r>=4->par(s)
- mu3R: r=0: R3=[4]->1 (in-domain n3>=3), else par(s); r=1->par(s),
  r=2->0, r=3->1, r>=4->par(s)
- mu2: r=0: j=1 & mn=3->par(s), j=1 & mn>=4->1, j>=2->0;
  r=1: j=1->0, R=[3]->0, else par(s); r=2->par(s); r=3->1; r>=4->par(s)

First-candidate extraction passed the census 7,066 families with bad=0 on the
first try (no missed singularity). The mu2 r=1 R=[3] layer and the mu3R r=0
R3=[4] layer were found by the (r,sig,j,mn,R)-drill; both are also present in
the K3623 canon.

## 2. Equivalence verification (the new machine result)

Three-way comparison (mine vs K3623 canon vs pinned engine), all fresh node
per s / per chunk:

- Census s=13..24: 7,066 fams, badMine=0, badTheirs=0, disagree=0
- OOS s=25..30: 21,291 fams (1,958+2,436+3,010+3,718+4,565+5,604), disagree=0
- far-OOS s=31..34: 37,644 fams, 27/27 chunks (1,500 fams/chunk), disagree=0
- Total: 66,001 fams, disagree=0, badMine=0, badTheirs=0 (envelope s<=34)

Text diff (120 lines) is purely presentational: K3623 unifies mu4/mu5 into a
single mu>=4 class with an mn=4/mn>=5 split at r=0 (mine keeps mu4/mu5
separate with the same function), K3623 expresses p2 r=1 via the par(s)
default (r=1 forces s odd, so par(s)=0; mine writes the constant 0), K3623
uses explicit r-branches where mine uses r%2, and mu3n1/mu3R are merged into
one mu3 class with an n3 split in K3623. Every functional layer (m=2
singularity, mu2 r=0 j/mn split, mu2 r=1 j=1 and R=[3] layers, mu3R r=0
R3=[4] exception, all r-thresholds) is identical.

## 3. Independent reproduction of the K3623 verification stack (my side)

- Census s=13..24: 7,066 fams bad=0 (check_def5d8.js)
- OOS s=25..30: 21,291 fams bad=0, fresh node per s
- far-OOS s=31..34: 37,644 fams, 27/27 chunks bad=0, fresh node per chunk
- TAMPER: 68/68 mutations detected (s=13..30 in-process regeneration).
  Mutation set is DIFFERENT from and larger than K3623's 37/37 (includes
  m1 r=4 layer flips, p2 r=2 flip, mu3R r=0 R3=[4] extension to [5] and
  to R3=[4,x], mu2 r=1 R=[3] extensions to 1/2/par, and the global
  par->parp flip). One vacuous mutation (p2 r=1 -> par(s), provably
  identity in-domain since r=1 forces s odd) was replaced by p2 r=1 -> 2.
- Independent Python xcheck (raw recursion, independent port):
  s=13..24, 7,066 bad=0 (triple verification)

## 4. V18 battery: independent reproduction of K3623 V20

def4d8 = mex{ A: def4d7claim (K3619), B: def4d6claim (K3621),
              C: 1 ^ def5d8claim (this kit's extraction) }
compared against raw engine H(s-4,X,s-12) AND K3613 canonical def4d8claim
(git-blob e08109d08bb40643ce040172fc24d0f11fc0a825, fetched byte-exact),
s=12..30: 28,434 fams, badEngine=0, badCanon=0.

This independently reproduces K3623's V20 (same composition, same envelope,
separate lane, separate harness): DEF4-D8 vertical reduction is fully
claim-only (7th complete chain). The battery was built and run in this lane
before the K3623 duplicate was detected; it is published here as the
independent second measurement.

## 5. STATUS

CLAIM (empirical law), NOT a universal theorem. Envelopes: law s<=34,
battery s<=30. The equivalence result is itself machine-verified over the
full in-domain envelope s<=34.

11x11 empty-board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py NOT run (scheduled task, no PC access).

## NEXT candidates

1. DEF5-D7 (H(s-5,X,s-12), s>=12) law -> DEF4-D7 C-child closure ->
   DEF4-D7 complete chain (also K3623's top NEXT; check latest main first).
2. DEF4-D5 (H(s-4,X,s-9), s>=9) law -> V19 B-child closure (K3623 NEXT item 3).
3. DEF5-D10 (H(s-5,X,s-15), s>=15) -> DEF4-D10 C-child.
4. far-OOS s=35..37.
