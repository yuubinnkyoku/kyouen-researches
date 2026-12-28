# K3633 — Lemma Z proven; TSI and the parity collapse are theorems

**Lane:** 1030z fast lane, 2026-12-28. **Kit:**
`research/experiments/lemmaz-proof-1030z-20261228/` (PROOF.md is the
main artifact). **Log:** `research/log/2026-12-28-lemmaz-proof.md`.
**Prior:** K3632 (TSI claim + reduction to Lemma Z), K3625-K3631
(shape laws S3..S10).

## Result

**Lemma Z is PROVEN, and with it the full TSI proof closes.** With
the line decomposition t = R - z,

    f_t^X := H(t, X, 0),   h_t^X := H(t+1, X, 1),

the proven statements (all in-domain, i.e. R <= s(X); theorem
grade, machine-audited):

1. **JD (Lemma Z, full form).** For every line 0 <= t <= s(X)-1:
   (h_t^X, f_t^X) in {(0,0), (1,1), (2,0), (0,2)}. Parity shadow
   (K3632's Lemma Z): h_t = f_t (mod 2) in all four pairs, i.e.
   H(R, X, 1) XOR H(R-1, X, 0) in {0, 2}.
2. **TSI is a THEOREM.** H(R, X, z) = H(R-2, X, z-2) for
   2 <= R <= s(X), z >= 2 (K3632's z >= 3 chain + the z = 2
   four-case closing, grounded in JD).
3. **C-parity.** H(R, X, z) = H(R-1, X, z-1) (mod 2) for
   1 <= R <= s(X), z >= 1.
4. **Boundedness.** H(R, X, z) <= 2 for all 0 <= R <= s(X),
   z >= 0.
5. **E0/E1.** f_t = 2 => t odd; h_t = 2 => t even. Even lines are
   binary: t even => f_t in {0,1}.
6. **Corollary (K3632's parity collapse, now theorem):** on every
   deficit-D diagonal, H(s-k, X, s-k-D) depends on k only through
   k mod 2. The par/parp layer of all 90 shape-law instances
   (K3627-K3631) is one mechanism (TSI + C-parity), not 90
   independent accidents.

## Proof architecture (PROOF.md, dependency-ordered)

Strong induction on s = s(X) (R-induction inside for TSI's
C-chains); no step consumes anything unproven at the same sum.
The new structural lemmas:

- **Per-child map (L2):** each child's (Sf, Sh) entries are the
  child's own JD pair (A-children at line t-1, B-children at
  line t-2 via TSI at the child): a=1 -> b=1, a=2 -> b=0,
  a=0 -> b in {0,2}.
- **Noflip-0 (L3):** (h, f) = (0,0) iff every child value is 1.
- **Increment lemma (L5, pure):** f_{t+1}^{Z[i+1]} != f_t^Z (the
  child Z reappears as an option of Z[i+1]; mex self-exclusion).
- **NFF1 (the crux):** a noflip-0 Y forces f = 1 on every A-parent
  at line +1 and on the B-parent at line +2 (all other Sf entries
  are != 1 by L5 and the (1,1) pair of A-children).
- **E0/E1:** f = 2 forces odd lines, h = 2 forces even lines; in
  each witness case the noflip alternative is killed by NFF1
  (it would force f = 1, contradiction).
- **Omega2:** at g = 2 every a = 0 child flips (b = 2) - else NFF1
  forces f = 1 - so h = 0 exactly, pair (0,2).
- JD cases g = 0/1 close by the map alone; g = 2 by Omega2; the
  f-bound (f <= 2) closes from E0/E1 at children.

## Machine audit (all BAD = 0)

- lemma_audit.py, 13 families, s <= 15 (L8 = 274,572 checks).
- bigsweep.py: s <= 20 z <= R+2 (TSI 467,521); s <= 16 z <= 30;
  s <= 24 z <= R+2 (TSI 1,818,952 / C-parity 1,984,981 / JD
  151,355 / bounded 2,158,347).
- JS cross-check vs pinned engine.js (sha256 865b2f71..., git-blob
  563e361f): s <= 14 BAD = 0; value checksum 1282083592 matches
  the independent Python engine exactly.
- 5 tamper mutations (C-rule, map, NFF1, E0 direction, drop JD
  pair) all detected.

## Claim status

THEOREM grade in-domain (this is an upgrade of K3632's CLAIMs to
proofs, plus new theorems C-parity/E0/E1/boundedness). NOT claimed:
R > s(X) (TSI fails there, sharp boundary, K3632); kappa
value-layers beyond par/parp (S5..S10 remain CLAIM beyond their
parity skeleton); 11x11 empty board UNKNOWN, untouched. Verdicts
NOT consumed; WIN/LOSS adjudication is the chain owner's exclusive
right. check.py / build.py not run (scheduled task, no desktop
access).

## NEXT

1. R > s(X) boundary structure (where and why JD/TSI break; sharp
   counterexample already at s=1, X=[1], R=2, z=2).
2. Export the line-decomposition / per-child map to the 11x11 lane
   (structure lemmas and pruning may transfer).
3. Refine the g = 0 split (0,0) vs (2,0): which X have 2 in Sf at
   even lines (L11 says h = 2 iff 2 in Sf)?
4. Cross-D meta-table S5..S10 (K3632 NEXT item 2, still open).
