# oddq-comp-rank-1550z (2026-12-24): COMP-RANK — the rank-1 structure of the assembly residual PROVED; the g-identification reduced to two pair-level scalars (HALF-NEG + U-CF)

1550z fastlane session, third kit of the day (follows the CPP-CORE kit
K3195 and the CPP-ASSEMBLY kit K3196 of the 1445z session). K3196
established COMP-CF (the assembly residual
S(a,P) = (-1)^{m(c2)+[crossed_a]}·(-chN·(-1)^{P+Q})^{eps1(a,sP)}
= (-1)^{[crossed_a]}·g(P)) as computed. This kit PROVES its rank-1
content and reduces the remaining g-identification to two isolated
pair-level claims.

## Results

1. **COMP-RANK is PROVED.** On every sec entry (a,P) of every odd-q
   norm model:

   S(a,P) = (-1)^{[crossed_a]} · X(P),
   X(P) := -(-1)^{[(d-s(P))%ncls >= h]},

   a pair-only factor, with the row factor exactly the
   crossed/parallel indicator. Proof (notes S2-S4): T1c (K3183,
   proved) gives c2(rho a,P) = ec1(a,Q)+h; the WRAP lemma
   (m(c2) = 1 - m(ec1), pure arithmetic with 2h = ncls) turns the
   row-dependence into the two pair-only candidates
   X0(P) = -(-1)^{[Q*>=h]} (eps1=0) and
   X1(P) = (-1)^{[Q>=h]}·chN·(-1)^{P+Q} (eps1=1); PAIR-EQ
   (X0 = X1) is proved by a 5-branch case analysis using only
   d odd (K3177 proved; independent one-line proof in notes S1).
   The sec domain automatically satisfies P != tau_{rho a}
   (T1c corollary 1), so the derivation covers all sec entries.
   Verified end-to-end (R1): 384 sec entries over q=5..23, 0
   failures. This upgrades the rank-1 part of K3196's COMP-CF from
   computed to PROVED, with a new explicit pair factor X(P).

2. **XIMATCH is PROVED (arithmetic).** On xi=1 pairs
   (xi(P) = [Q == (P+h) mod ncls], the proved K3181/K3183 closed
   form), [Q>=h] = [Q>d] (notes S5, 2-case proof; M1 0 failures;
   brute force over all odd d, q<=47: the constant
   (-1)^{1+[Q>=h]+[Q>d]} = -1 whenever the xi=1 set is non-empty).

3. **G-EQ is decomposed (proved reduction).** The remaining
   identification g(P) = X(P) (the exact g-form of K3196) is
   equivalent, given PAIR-EQ + XIMATCH, to the disjoint union of:
   - **HALF-NEG** (xi=1 pairs): chi(c*/2) = -1. Computed for
     q=7..23 (at q=5 the xi=1 set is empty, d = ncls-1, and
     chi(c*/2) = +1 — no constraint, consistent).
   - **U-CF** (xi=0 pairs): the pair chart product has the closed
     form u[P] = (-1)^{[Q*>=h]+P+Q+[Q>d]}·chN·gamma_q·chi(c*/2).
     Computed, 0 failures q=5..23. By design this formula does NOT
     extend to xi=1 pairs (u[P] is absent from the xi=1 branch of
     G-EQ).

   So the proof burden of the full COMP-CF (and of the sec column of
   the T3-CF assembly B1) is now exactly: HALF-NEG + U-CF (plus the
   RHO-TRANSFER write-up, whose ingredients are all proved).

4. **Erratum (fixed in this push):** the published assembly kit's
   verify_assembly.py used `sys.argv[1:7]`, silently dropping the
   7th prime from the README reproduction command (the published
   outputs file is complete — it was generated with all 7 primes).
   Fixed to `sys.argv[1:]`; the assembly kit's MANIFEST-sha256 is
   updated accordingly.

## Kit layout

- scripts/verify_comprank.py — the consolidated verifier (DODD,
  SINV, XICF, W1, P1, R1, SEC, M1, G1, U0, UC). Run from scripts/:
  python3 verify_comprank.py 5 7 11 13 17 19 23  (~2.5 min; writes
  outputs_comprank_q5_23.json, byte-identical to
  outputs/comprank_q5_23.json).
- scripts/probe_compc_proof.py — the T1c-based derivation probe
  (D1/D2/D3/D4 of the discovery chain).
- scripts/probe_pairq_arith.py — PAIR-EQ brute force over ALL odd d,
  q <= 47 (the arithmetic-character control).
- scripts/probe_geq_split.py — G-EQ split into the xi branches.
- scripts/probe_ucf.py, probe_ucf_x1.py — U-CF identification and
  the xi=1 deviation study.
- scripts/probe_x1_const.py — the xi=1 constancy brute force (all
  odd d, q <= 47).
- scripts/anchor_full.py, probe_t3proof.py, oddq_norm_model.py,
  oddq_norm_model_fast.py, oddq_census_q19.py — vendored deps
  (byte-identical to the published assembly/core kit blobs).
- outputs/comprank_q5_23.json — per-prime check counters (all 0).
- notes/notes-1550z-comp-rank.md — statements and proofs.

## Verification summary (all 0 failures, q=5..23)

| q | d | DODD SINV XICF P1 | M1 | G1 | U0 | UC | W1/R1 (sec) | SEC |
|---|---|---|---|---|---|---|---|---|
| 5 | 5 | 0 0 0 0 | 0/0 | 0/0 | 0/3 | 0 | 0/6 | 0 |
| 7 | 5 | 0 0 0 0 | 0/2 | 0/2 | 0/2 | 0 | 0/12 | 0 |
| 11 | 5 | 0 0 0 0 | 0/6 | 0/6 | 0/0 | 0 | 0/30 | 0 |
| 13 | 9 | 0 0 0 0 | 0/4 | 0/4 | 0/3 | 0 | 0/42 | 0 |
| 17 | 13 | 0 0 0 0 | 0/4 | 0/4 | 0/5 | 0 | 0/72 | 0 |
| 19 | 17 | 0 0 0 0 | 0/2 | 0/2 | 0/8 | 0 | 0/90 | 0 |
| 23 | 5 | 0 0 0 0 | 0/6 | 0/6 | 0/6 | 0 | 0/132 | 0 |

## Status discipline

- proved (this kit): WRAP lemma; PAIR-EQ (5-branch case analysis,
  arithmetic + d odd); COMP-RANK (T1c + WRAP + PAIR-EQ); XIMATCH
  (2-case arithmetic); the G-EQ decomposition (reduction to
  HALF-NEG + U-CF, given PAIR-EQ + XIMATCH).
- proved elsewhere, used here: T1c (K3183), d odd (K3177, with an
  independent one-line re-proof), xi closed form (K3181/K3183),
  CPP-SEC/CORE (K3195), EPS-XOR closed form (K3181).
- computed, no universal claim: HALF-NEG (chi(c*/2) = -1, q=7..23);
  U-CF (xi=0 pairs, q=5..23); the brute-force controls (all odd d,
  q<=47) are themselves finite verifications, not part of the
  arithmetic proofs.
- Verification is not part of the proofs; it is independent
  recomputation support.
