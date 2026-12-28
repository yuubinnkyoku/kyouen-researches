# DEF4-D5 law + V19' battery (0745z fast lane, 2026-12-28)

DEF4-D5 point: H(s-4, X, s-9), sum(X)=s, s>=9 (kappa=4, D=5).
Engine pin: engine.js sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (git-blob 563e361faff9935ce7f96d607923a7c2905f5a5a).

## 1. Law (CLAIM, empirical; NOT a theorem)

Default value 1 (the D9-type default-1 structure appears at the D5 level of
the kappa=4 series), with parp(s) exception layers.

Classification identical to K3593..K3624 (r=#1s, Y=X minus 1s, mu=min(Y),
j=#2s).

- ones -> 1
- m1 (single non-1 part m): r=0 -> 1, r=1 -> 0,
  m=3 -> parp(s) (singularity; in-domain X=[3,1^r], r>=6),
  else -> 1 (m=2 in-domain r>=7 shows NO singularity at D5; m>=4, r>=2)
- p2 (all 2s): r=0 -> 0, r=1 -> 2 (both equal parp(s) on their fixed
  s-parity domains), j=2 -> parp(s) (singularity; in-domain X=[2,2,1^r],
  r>=5), j>=3 -> 1
- mu>=3 (p3 / mu3 n1+R / mu4 / mu5 unified into ONE law at D5):
  r=0 -> 1, r=1 -> 0, r>=2 -> 1
- mu2 (min=2, mixed): r<=1 -> parp(s), r>=2 -> 1

Extraction note: first candidate law passed the census 7,271 families with
bad=0 on the first try. The two singularities (m1 m=3, p2 j=2) were found by
the (m,r) / (j,r) drills; both take the value parp(s) (equivalently
2-if-r-even / 0-if-r-odd, since s and r have opposite parities there).

## 2. Verification

- Census s=9..24: 7,271 families, bad=0 (check_def4d5.js)
- OOS s=25..30: 21,291 families (1,958+2,436+3,010+3,718+4,565+5,604), bad=0, fresh node per s
- far-OOS s=31..34: 37,644 families, 27/27 chunks (1,500 families/chunk, fresh node per chunk), bad=0
- Total: 66,206 families, engine bad=0. Envelope s<=34.
- TAMPER: 42/42 mutations detected on s=9..28 (18,393 rows, in-process;
  s<=28 to stay inside the node heap, same convention as K3621/K3623)
- Independent Python xcheck (raw recursion, independent port): s=9..24, 7,271 bad=0 (triple verification)

## 3. V19' battery: DEF4-D7 B-child closure

def4d7 = mex{ A: def4d6claim (K3621), B: def4d5claim NEW (this kit),
              C: 1 ^ engine DEF5-D7 (gate s>=12) }
compared against raw engine H(s-4,X,s-11) AND K3619 canonical def4d7claim
(git-blob c3d6911484f14209dcd69633b4ae8a8f52f97cc8, fetched byte-exact),
s=11..30: 28,490 families, badEngine=0, badCanon=0.

K3621 V19 had B (engine DEF4-D5) as an engine dependency alongside C;
V19' closes B. DEF4-D7's remaining engine dependency is C (DEF5-D7) only.
When DEF5-D7 is law-ized (K3623's top NEXT), DEF4-D7 becomes a complete
claim-only chain.

## 4. Structural observations (not theorems)

- Default-1 structure at (kappa=4, D=5): the D9-level default-1 pattern
  (DEF2-D9/DEF3-D9/DEF4-D9) also governs the low-D side D5. This is the
  first law-ized DEF4 point with default 1 (D6/D7/D8 are parp-default).
- m1 singularity is m=3 (not m=2) at D5, with value parp(s). Across the
  kappa=4 series the m1 singularity moves: D6 none (K3621), D7 m=3->1
  (K3619), D8 m=2->1 (K3613), D9 m=2->1 and m=3->0 (K3614), D5 m=3->parp(s).
- p2 j=2 singularity (X=[2,2,1^r]) with value parp(s) is NEW: no previous
  law-ized point had a j-threshold singularity in p2 (previous p2 layers
  split only on r).
- mu>=3 five-class unification (p3/mu3n1/mu3R/mu4/mu5 into one law) at D5,
  same unification level as DEF2-D4 (K3622).
- mu2 r<=1 -> parp(s): the whole low-r band of mu2 is parity-driven,
  with no j/mn/R dependence (contrast D6/D7/D8).

## 5. Conventions

11x11 empty-board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py NOT run (scheduled task, no PC access).
CLAIM (empirical law), NOT a universal theorem. Envelope: law s<=34,
battery s<=30.

## NEXT candidates

1. DEF5-D7 (H(s-5,X,s-12), s>=12) law -> V19' C-child closure -> DEF4-D7
   complete chain (K3623's top NEXT; check latest main first).
2. DEF5-D10 (H(s-5,X,s-15), s>=15) -> DEF4-D10 C-child.
3. DEF2-D3 / DEF2-D2 / DEF3-D4 (K3622's NEXT) -> DEF2-D4's own reduction.
4. far-OOS s=35..37.
