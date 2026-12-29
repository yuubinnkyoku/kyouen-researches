# Tower stabilization universal theorem - kit NOTES (0520z fast lane, 2026-12-29)

engine pin 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d,
sha256 952fcdae... - byte-exact copy of the K3752/K3750 kit engine).

## What is proved here

**Theorem (universal tower stabilization).** In the pinned engine semantics,
for ALL j >= -1, n >= 1, y >= 0, w >= n + 2j + 2:

    H(y + w, (n, 1^(j+1)), y) = [n == j (mod 2)]

where j = -1 is the single pile (n) (boundary w >= n, value n mod 2),
j = 0 is (n, 1) (boundary w >= n+2, value [n even]), and j = 15 is the
17-pile family of K3752 (boundary w >= n+32, value [n odd]).

This absorbs, as the single universal statement, corollaries 1-2 of every
published pile map (K3734 Thm D/E stable branches, K3735..K3753 cor 1-2),
which had been verified only for j <= 15 individually, and extends them to
ALL j (engine-anchored here through j = 26).

## Why the proof is uniform in j (no saturation in j needed)

The per-j maps are proved by saturated finite case verification: the closed
form's decision tree is finite per j, and the signature set saturates. That
method cannot cross to all j at once. The stabilization slice, however, has
a much simpler structure that closes by a *uniform* strong induction on
R = y + w:

1. **Move set at tower states is j-uniform** (engine source: the move loop
   iterates over the DISTINCT pile values of X; for X = (n, 1^(j+1)) the
   distinct values are a subset of {n, 1} for every j):
     - stone child  (n-1, 1^(j+1)) @ (R-1, z)   -> (w-1, y)
     - pile child   (n, 1^j)      @ (R-1, z+1)  -> (w-2, y+1)   [j >= 0]
     - empty child  ()            @ (R-1, z+1)                 [only X=(1)]
     - z child      value 1 ^ H(R-1, X, z-1)    -> (w, y-1)    [y >= 1]
   Layer X2 verifies this identity against the engine on 21,151 cells for
   j = -1..16 (BAD=0).
2. **Children of stable points are stable** (pure arithmetic, layer X3):
     w - 1 >= (n-1) + 2j + 2  and  w - 2 >= n + 2(j-1) + 2  whenever
   w >= n + 2j + 2; the z child keeps w.
3. **All children of a stable point have value 1-s**, where s = [n==j mod 2]:
   stone -> [n-1==j] = 1-s (IH), pile -> [n==j-1] = 1-s (IH), z -> 1^s = 1-s
   (IH), empty -> 0 = 1-s (empty lemma, since the empty child only arises at
   (n,)=(1,) where s = 1). Every stable point with R >= 2 has at least one
   child. Hence value = mex{1-s} = s.
4. **Base**: stable points have R >= 1; the only stable point with R = 1 is
   (j,n,w,y) = (-1,1,1,0), whose value is mex{H(0,(),1)} = mex{0} = 1 =
   [1 == -1 mod 2] (layer X4). The empty lemma H(R,(),z) = 0 is itself a
   one-line sub-induction on R (z=0: no options; z>=1: mex{1^0} = 0),
   engine-checked in layer X1.

Because every layer of the induction is either pure arithmetic, the
j-uniform identity (2), or the IH, the induction simultaneously proves the
statement for all j >= -1. No finite window in j is consumed by the proof
itself; the windows below are corroboration anchors, not the proof's basis.

## Machine layers (verify_stab_universal.py, output/verify_stab_universal.txt)

| Layer | Content | Size | Result |
|---|---|---|---|
| X0 | engine byte pin (sha256 + git blob) | - | PASS (447f639d) |
| X1 | empty lemma H(R,(),z)=0 | R<=40, z<=16 | BAD=0 |
| X2 | tower recursion identity vs engine | 21,151 cells, j=-1..16 | BAD=0 |
| X3 | induction-step algebra + boundary arithmetic | both parities, j<40, n<40, e<12 | OK / 0 violations |
| X4 | base point H(1,(1,),0)=1 | - | PASS |
| X5 | direct stable band vs engine | 125,356 cells, j=-1..20, n<=14, w in [n+2j+2,+10], y<=36 | BAD=0 |
| X6 | deep-j band (beyond all published maps) | 13,020 cells, j=21..26, n<=10 | BAD=0 |
| X7a | independent implementation (iterative, explicit memo, different code path) vs engine on towers | 18,417 cells, j=-1..8 | BAD=0 |
| X7b | independent implementation vs engine on ALL compositions s<=10, R<=12, z<=8 | 14,904 cells | BAD=0 |
| X8 | sharpness census at w=n+2j+1 (empirical) | j=0..12, n<=2j+6, y<=60 | law holds (see below) |

## Empirical sharpness law (X8, NOT proved)

At one below the uniform boundary, w = n + 2j + 1, the row is *already*
pointwise stable (value = s for all scanned y) exactly when n <= 2j + 1,
and for n >= 2j + 2 there is a witness, in fact always at y = 0 for
n = 2j + 2 (first witnesses: (2j+2, 0) for every j = 0..12). So the uniform
boundary n+2j+2 is sharp for every scanned j, but the pointwise boundary is
much lower for small n. This refines (and is consistent with) the staircase
structure of the per-j maps: their w = n+2j+1 segment is Zeros/Ones with
k = n-2j-2, whose constant tail covers n <= 2j+1. A proof of the row law
would need the universal staircase (i.e. the full unified map); it is
recorded here as an empirical law with the census table in the output.

## Relation to the pile-map ladder

- The per-j maps K3735..K3753 remain the only source for the *exceptions*
  and the pre-stable bands; this kit does not touch those claims and does
  not predict count(j) (K3754's predictions are independent).
- K3752 cor 1-2 ("stabilization boundary n+2j+2 / stable value [n==j mod 2]
  confirmed for j <= 15") is promoted from "conjecture for j >= 16" to a
  universal theorem; the per-j verifications become special cases.
- K3734 Thm D (w >= n -> n mod 2) and Thm E (n <= w-2 -> [n even]) are
  re-proved independently by the same induction (they are the j=-1 and j=0
  instances), giving a second, saturation-free certificate for those two
  branches.
- Via the anti-diagonal transfer (K3733), the reference row (k-1, 1^16) of
  every line family inherits the stabilization; for j >= 16 this transfer
  itself is still per-j, so the line-family corollary is conditional on the
  transfer at that j.

## Epistemic conventions

Universal proposition inside the pinned engine model 447f639d; machine
checked. The 11x11 empty board is out of scope (UNKNOWN unchanged). Verdicts
not consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
the chain owner's exclusive right. check.py / build.py not run (no PC
access, scheduled task).

## Reproduction

    python3 verify_stab_universal.py   # ~65 s, writes the same stdout as output/
