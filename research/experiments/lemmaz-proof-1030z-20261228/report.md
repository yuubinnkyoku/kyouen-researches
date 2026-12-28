# lemmaz-proof-1030z-20261228 — report

Lane: 1030z fast lane, 2026-12-28 (fast-lane run, main direct, no
branch/PR). Session goal: close K3632's single remaining gap (Lemma
Z). Result: **Lemma Z and the full TSI proof are complete**;
PROOF.md in this kit is the dependency-ordered, machine-audited
proof.

## What was proven (theorem grade)

1. **JD / Lemma Z (full form).** With f_t^X := H(t, X, 0) and
   h_t^X := H(t+1, X, 1) (line notation, t = R - z), for every
   in-domain line 0 <= t <= s(X)-1:
   (h_t^X, f_t^X) in {(0,0), (1,1), (2,0), (0,2)}.
   K3632's Lemma Z is the parity shadow (h = f mod 2 in all four
   pairs): H(R, X, 1) XOR H(R-1, X, 0) in {0, 2}.
2. **TSI is now a THEOREM.** H(R, X, z) = H(R-2, X, z-2) for
   2 <= R <= s(X), z >= 2. K3632's z >= 3 argument + the z = 2
   four-case closing, now grounded in JD.
3. **C-parity.** H(R, X, z) = H(R-1, X, z-1) (mod 2) for
   1 <= R <= s(X), z >= 1.
4. **Boundedness.** H(R, X, z) <= 2 for all in-domain R <= s(X),
   all z >= 0.
5. **E0/E1.** f_t = 2 => t odd; h_t = 2 => t even.
6. **K3632's diagonal parity collapse is now a corollary
   (theorem).** The par/parp layer of all 90 shape-law instances
   (K3627-K3631) is a consequence of TSI + C-parity, not 90
   independent accidents.

## Proof architecture (summary)

Line decomposition t = R - z reduces the z in {0,1} block to two
coupled recursions (L1/L1b). The proof is a strong induction on
s = s(X) (with R-induction inside for TSI's C-chains); no lemma at
sum s consumes anything unproven at sum s. Key new structure
(discovered this session, all in PROOF.md):

- **Per-child map (L2):** each child's (Sf, Sh) entries are the
  child's own JD pair; a=1 -> b=1, a=2 -> b=0, a=0 -> b in {0,2}.
- **Noflip-0 (L3):** (h, f) = (0, 0) iff every child value is 1.
- **NFF1 (L4a/L4b, the crux):** a noflip-0 child forces f = 1 on
  every A-parent (line +1) and on the B-parent (line +2). Built
  from the **increment lemma (L5)**: f_{t+1}^{Z[i+1]} != f_t^Z
  (mex self-exclusion), plus the (1,1) JD pair of A-children.
- **E0/E1 mutual parity:** f = 2 forces odd lines, h = 2 forces
  even lines; NFF1 kills the noflip alternative in each witness
  case.
- **Omega2:** at g = 2 every a = 0 child flips (b = 2) - otherwise
  NFF1 would force f = 1, contradicting g = 2 - hence h = 0 exactly.
- JD cases g = 0/1 close by the map alone; g = 2 by Omega2.
- TSI z = 2 closes by the four JD pairs (K3632's reduction, now
  grounded); z >= 3 by K3632's chain; C-parity and boundedness
  descend from JD + TSI.

## Verification (all BAD = 0)

- lemma_audit.py s <= 15: 13 families (L1, L1b, L2, L3, L4a, L4b,
  L5, L6, L7, L8, OMG, L11, L12), TOTAL BAD = 0; L8 = 274,572
  checks. Output: output/lemma_audit_s15.txt.
- bigsweep.py: s <= 20 (z <= R+2): TSI 467,521; s <= 16 (z <= 30):
  TSI 326,859; s <= 24 (z <= R+2): TSI 1,818,952, C-parity
  1,984,981, JD 151,355, boundedness 2,158,347. Outputs:
  output/bigsweep_s20.txt, bigsweep_s16_z30.txt, bigsweep_s24.txt.
- xcheck_js.js vs pinned engine.js (sha256 865b2f71..., git-blob
  563e361f, K3631/K3632 canon): s <= 14 BAD = 0, CHECKSUM
  1282083592 = Python checksum.py exactly (output/xcheck_js_s14.txt,
  output/checksum_py_s14.txt).
- Tamper (output/tamper_s10.txt): t1 C-rule 1^ -> 2^ (bad 26,688);
  t2 map a=0 -> b in {0,1} (440); t3 NFF1 conclusion (472); t4 E0
  parity direction (189); t5 drop JD pair (0,2) (173). All detected.

## Files

- PROOF.md - the proof, dependency-ordered (main artifact).
- engine.py - raw Python recursion engine (mirror of pinned
  engine.js).
- engine.js - pinned canon copy (sha256 865b2f71...).
- lemma_audit.py - 13-family step audit (arg: smax).
- bigsweep.py - wide-envelope sweep (args: smax, r2|z30).
- xcheck_js.js - pinned-engine JS cross-check + value checksum.
- checksum.py - Python checksum twin of xcheck_js.js.
- tamper/t1..t5.py - 5 single-site mutations of the audit.
- output/*.txt - captured outputs of all runs above.

## Status rules

CLAIM vs THEOREM: everything in PROOF.md Sections 3-4 is theorem
grade (in-domain). R > s(X) untouched (TSI fails there, sharp
boundary). Kappa value-layers beyond par/parp remain CLAIM.
11x11 empty board UNKNOWN, untouched. Verdicts NOT consumed;
WIN/LOSS adjudication is the chain owner's exclusive right.
check.py / build.py not run (scheduled task, no desktop access).

## NEXT (fast lane candidates)

1. R > s(X) boundary structure: where exactly does JD/TSI break,
   and is there a modified statement (e.g. in terms of min(R,
   s(X)) or a residue class)?
2. Line-decomposition exports for the 11x11 lane: the f/h
   framework and per-child map are engine-agnostic; check whether
   the 11x11 solvers' move trees embed the same A/B/C structure.
3. Flip-rule refinement: characterize (0,0) vs (2,0) at g = 0
   beyond L11 (which classes of X have 2 in Sf at even lines?).
4. Cross-D meta-table S5..S10 (K3632 NEXT item 2, still open).
