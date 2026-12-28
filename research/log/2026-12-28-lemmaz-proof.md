# 2026-12-28 — Lemma Z proof session (1030z fast lane)

Fast-lane run. Start state: K3632 (0937z lane) published TSI as
CLAIM with the z = 2 gap reduced to Lemma Z; K3630 fixup at 10:20Z
was the latest main commit.

## Work done

1. Fetched the K3632 kit (engine.js pinned sha256 865b2f71,
   git-blob 563e361f) and rebuilt an independent Python raw
   engine (engine.py) mirroring it.
2. Found the line decomposition t = R - z (f_t = H(t,X,0),
   h_t = H(t+1,X,1)) and the exact recursions L1/L1b; discovered
   the per-child map (L2), the noflip-0 characterization (L3),
   the increment lemma (L5), NFF1 (L4a/L4b), and the E0/E1 /
   Omega2 / JD / TSI / C-parity / boundedness chain.
3. Wrote the full dependency-ordered proof (PROOF.md) with an
   explicit no-circularity induction architecture (strong
   induction on s; R-induction inside for TSI C-chains).
4. Built and ran the machine audit: lemma_audit.py (13 families,
   s <= 15, TOTAL BAD = 0), bigsweep.py (s <= 24: TSI 1,818,952 /
   C-parity 1,984,981 / JD 151,355 / bounded 2,158,347, BAD = 0),
   JS cross-check vs the pinned engine (checksum 1282083592
   matches Python exactly), 5 tamper mutations all detected.
5. Published kit research/experiments/lemmaz-proof-1030z-20261228/
   + knowledge item K3633 + this log; updated K3632's item
   (status: gap closed by K3633).

## Outcome

- K3632's Lemma Z: PROVEN (JD full form, 4 pairs).
- TSI: THEOREM (was CLAIM).
- K3632's diagonal parity collapse: THEOREM (corollary).
- New theorems: C-parity, E0/E1, in-domain boundedness (all z).
- The par/parp layer of all 90 shape-law instances (K3627-K3631)
  is now theorem-grade as a class.

## Next

R > s(X) boundary structure; line-decomposition export to the
11x11 lane; (0,0)-vs-(2,0) refinement at g = 0; cross-D
meta-table S5..S10 (K3632 NEXT item 2).
