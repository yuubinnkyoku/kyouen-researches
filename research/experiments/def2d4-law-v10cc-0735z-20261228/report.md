# DEF2-D4 law + V10'' battery (0735z fast lane, 2026-12-28)

DEF2-D4 point: H(s-2, X, s-6), sum(X)=s, s>=6 (kappa=2, D=4).
Engine pin: engine.js sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d (git-blob 563e361faff9935ce7f96d607923a7c2905f5a5a).

## 1. Law (CLAIM, empirical; NOT a theorem)

Value function: parp(s) = 2*(s%2) (DEF2 family parity, invariant at D4).

Classification identical to K3593..K3621 (r=#1s, Y=X minus 1s, mu=min(Y), R=Y minus 2s, j=#2s).

- ones -> parp(s)
- m1 (single non-1 part m): m=2 -> 1 (singularity; in-domain X=[2,1^r] with r>=4), else r=0 -> 0, r=1 -> 1, r>=2 -> parp(s)
- p2 (all 2s): r=1 -> 1, else parp(s)
- mu>=3 (p3 / mu3 n1+R unified / mu4 / mu5, one law): r=0 -> 0, r=1 -> 1, r>=2 -> parp(s)
- mu2 (min=2, mixed with parts >=3): r=1 -> 1, else parp(s) (r=0 included: no j/mn/R dependence at D4)

Extraction note: first candidate law passed the census 7,319 families with bad=0
on the first try (no missed singularity, unlike DEF3-D6's m=2).

## 2. Verification

- Census s=6..24: 7,319 families, bad=0 (check_def2d4.js)
- OOS s=25..30: 21,291 families (1,958+2,436+3,010+3,718+4,565+5,604), bad=0, fresh node per s
- far-OOS s=31..34: 37,644 families, 27/27 chunks (1,500 families/chunk, fresh node per chunk), bad=0
- Total: 66,254 families, engine bad=0. Envelope s<=34.
- TAMPER: 28/28 mutations detected on s=6..30 (28,610 rows, in-process)
- Independent Python xcheck (raw recursion, independent port): s=6..24, 7,319 bad=0 (triple verification)

## 3. V10'' battery: DEF2-D6 becomes the 6th complete claim-only chain

def2d6 = mex{ A: def2d5claim (K3612), B: def2d4claim NEW (this kit),
              C: 1 ^ def3d6claim (K3620) }
compared against raw engine H(s-2,X,s-8) AND K3611 canonical def2d6claim,
s=8..30: 28,584 families, badEngine=0, badCanon=0.

V10' (K3620) had B as the last engine dependency; V10'' closes it.
Complete claim-only chains now: DEF2-D9 (K3609), DEF2-D8 (K3611),
DEF2-D7 (K3615 V11-FULL), DEF3-D9 (K3616 V14), DEF3-D8 (K3620 V12''),
DEF2-D6 (this kit).

## 4. Structural observations (not theorems)

- m1 m=2 singularity value moves across D levels within DEF2:
  D4 m=2 -> 1 (here), D6/D7/D8 have no m=2 exception of this shape;
  contrast DEF3: D6 m=2 -> 0, D7 m=3 -> 1, D8 m=2 -> 1.
- p3/mu3(n1)/mu3(R)/mu4/mu5 collapse into ONE law at D4 (r=0->0, r=1->1,
  r>=2 -> parp), the same unification seen at DEF3-D6 for p3/mu3.
- mu2 r=0 is parp(s) with NO j/mn/R dependence at D4 (contrast D6/D7/D8
  where mu2 r=0 carries j/mn/tight-set exceptions).
- p2 r=1 -> 1 is a constant exception inside an otherwise pure parp class.

## 5. Conventions

11x11 empty-board UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py NOT run (scheduled task, no PC access).
CLAIM (empirical law), NOT a universal theorem. Envelope: law s<=34,
battery s<=30.

## NEXT candidates

1. DEF2-D3 (H(s-2,X,s-5), s>=5) + DEF2-D2 (H(s-2,X,s-4), s>=4) + DEF3-D4
   (H(s-3,X,s-7), s>=7) laws -> DEF2-D4's own reduction becomes complete
   (children A=DEF2-D3, B=DEF2-D2, C=1^DEF3-D4), and DEF2-D5's A+B children
   close (A=DEF2-D4 claim, B=DEF2-D3 claim; remaining C=DEF3-D5).
2. DEF3-D5 (H(s-3,X,s-8), s>=8) law -> DEF2-D5 C-child closure ->
   DEF2-D5 7th complete chain.
3. far-OOS s=35..37.
