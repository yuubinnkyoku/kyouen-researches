# DEF5-D7 law + V22 battery (0835z fast lane, 2026-12-28)

DEF5-D7 point: H(s-5, X, s-12), sum(X)=s, s>=12 (kappa=5, D=7).
Engine pin: engine.js sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (git-blob 563e361faff9935ce7f96d607923a7c2905f5a5a).

## 1. Law (CLAIM, empirical; NOT a theorem)

Value function par(s) = 2*(1-(s%2)) (deficit-5 parity alternation DEF5=par,
matching DEF5-D8/DEF5-D9). The class/r-layer skeleton is IDENTICAL to
DEF4-D7 (K3619) with the value function flipped parp -> par, except that
the mu2 r=0 layers follow the value function (see below). This is the
kappa=5 instance of the K3616 observation (DEF2-D7 <-> DEF3-D7 same
skeleton, value function only).

Classification identical to K3593..K3625 (r=#1s, Y=X minus 1s, mu=min(Y),
R=parts>2 of Y, j=#2s, mn=min(R)).

- ones -> 0 uniformly (NOT the default layer; same as DEF3-D7/DEF4-D7)
- m1 (single non-1 part m): m=3 -> 1 (singularity; kappa-independent at D7,
  now confirmed for kappa=3,4,5; in-domain X=[3,1^r], r>=9),
  m=2/m>=4: r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> par(s)
  (m=2..9 force r>=3 in-domain, so only the par layer is visible;
   m=2 is NOT a singularity at D7, unlike DEF5-D8 m=2 -> 1)
- p2 (all 2s): j=2 -> 1 (in-domain r>=8), j>=3: r<=2 -> 1, r>=3 -> par(s)
- p3 (all 3s): r=0 -> 0, r=2 -> 1, else par(s) (identical skeleton to DEF4-D7)
- mu4/mu5 (unified): r=0 -> 1, r=1 -> 0, r=2 -> 1, r>=3 -> par(s)
- mu3 (n1 and R unified, NO R=[4] exception at D7): r=2 -> 1, else par(s)
- mu2 (min=2, mixed): r=1, r=2 -> 1; r>=3 -> par(s); r=0 split by j:
  - j=1: mn=3 and s even -> 2, else 0 (value-function-following:
    2 = par(s); DEF4-D7 had mn=3 and s odd -> 2 = parp(s))
  - j>=2: R=[4] or R=[3,3] (tight set, identical to DEF4-D7) -> par(s)
    (=2; s is even on the in-domain of both tight shapes), else 1
    (DEF4-D7 tight value was 0 = parp(s); the tight VALUE follows the
    value function across kappa, generalizing K3616 observation (b))

Extraction: census s=12..24 (7,143 fams) aggregate + mu2 r=0 (j,R-shape)
drill (965 shapes); first-candidate claim passed census with bad=0.

## 2. Verification

- census s=12..24: 7,143 bad=0
- OOS s=25..30 (fresh node per s): 21,291 bad=0
- far-OOS s=31..34 (27/27 chunks of 1500 fams, fresh node per chunk):
  37,644 bad=0
- TOTAL: 66,078 fams engine bad=0 (envelope s<=34)
- TAMPER: 31/31 single-branch mutations DETECTED (s=12..28, 18,265 rows
  in-process; s<=28 for node heap, same convention as K3621/K3623/K3625),
  including tight-set extensions (R=[5], R=[4,4]), the j=1 mn=4 extension,
  the m=2 -> 1 (DEF5-D8-style) mutation, and the global par -> parp flip
- Python xcheck (raw recursion, independent port): s=12..24, 7,143 bad=0
  (triple verification)

## 3. V22 battery (C-child closure; main result)

def4d7 = mex{ A: def4d6claim (K3621), B: def4d5claim (K3625),
               C: 1 ^ def5d7claim (NEW, this kit; gate z>=1 i.e. s>=12) }
s=11..30 (28,490 fams): badEngine=0 badCanon=0 against raw engine
H(s-4,X,s-11) AND K3619 canonical def4d7claim (git-blob c3d69114).

=> Closes the C-child of BOTH K3621 V19 and K3625 V19'.
**DEF4-D7 vertical reduction is now a COMPLETE claim-only chain (9th)**
(after DEF2-D9/D8/D7, DEF3-D9/D8, DEF4-D8/D9, DEF4-D7).

## 4. Structural observations (NOT theorems)

- DEF4-D7 <-> DEF5-D7: identical class/r-layer skeleton, value function
  parp -> par only; the kappa=5 instance of the K3616 cross-kappa pattern.
- m1 m=3 -> 1 singularity is kappa-independent at D7 (kappa=3,4,5 all
  confirmed); m=2 is not a singularity at D7 for kappa=5 (it is at D8).
- mu2 r=0 tight set {[4],[3,3]} is kappa-invariant at D7 (same as D9 tight
  sets being kappa-invariant, K3623 observation (c)); the tight VALUE
  follows the value function (0 = parp(s) at kappa=4, par(s) at kappa=5),
  generalizing K3616 observation (b) from DEF2/DEF3-D7 to DEF4/DEF5-D7.
- mu3 has NO R=[4] exception at D7 (same as DEF3/DEF4-D7); the exception
  reappears at D8 (DEF5-D8 mu3 Q=[4]).

## 5. Status

CLAIM, not a theorem. Envelopes: law s<=34, battery s<=30.
11x11 empty board UNKNOWN; verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. check.py/build.py NOT run (scheduled task, no PC access).
