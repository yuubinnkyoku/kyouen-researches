# intfail-1515z — integer failures in the k-ladder: census + pair-tie theory

Session: 2026-12-19 1515z, fast lane s11.
Claim: `research/claims/2026-12-19-1515z-intfail-claim.md`.
K items: K2669 (Theorem T, proved), K2670 (census + k=2 account, computed).
Proofs and statement labels: `proof.md` in this directory.

## What this kit establishes

1. **Theorem T [PROVED]** — exact biconditional for same-side pair-structure
   ties: W(S) = D(S) = 2|x_R| ⟺ (T1) x_R+h_R ≥ x_{r'}+h_{r'} and
   (T2) 2x_R + min(h_R, h_{r'}) ≥ H_0, all integer comparisons. Supersedes the
   previous session's Proposition M ((C2)∧(C3) ⟹ tie) as the exact form.
   Machine-verified on 8,832 (structure, spot) cases, 0 mismatches.
2. **Lemma P2 [PROVED]** — uspan = vspan identically for same-side pair
   structures (not an instance of Lemma P1: the set is one-sided).
3. **Census [COMPUTED]** — exact integer-t failure census, k ≤ 48, t ≤ 300:
   314 failures = k=2 family (Theorem F) + 18 sparse, 4 of them new:
   (43,27), (44,3), (44,14), (46,29). (46,29) is the first sparse failure
   with value rung R=45 < k. Deterministic (two runs byte-identical).
4. **k=2 account [COMPUTED + exact algebra]** — W = min(2x_2, stair),
   D = pair-structure value, grid-verified on 363 rational spots; crossing
   H_0+h_2 = 2x_2 ⟺ t²−4t−1 = 0 ⟺ t = 2+√5 re-derives Theorem F's
   threshold from structure theory; gap region [2+√3, 2+√5) = tie without
   failure.
5. **Record correction** — K2666's "FIRST INTEGER FAILURES IN THE LADDER:
   t = 2, 3, 6" and "smallest-magnitude failure value" claims are incorrect
   as written (k=7 t=4 published in K2658; k=2 t≥5 by Theorem F;
   960 < 497,280 < 4,031,000). Correct scope: k=10 integer failures.
6. **Necessary condition [OBSERVED]** — cot-hit (18/18 sparse failures) but
   weak (682 false positives). **Negative result [COMPUTED]** — naive
   pair-model W reproduces only 18/13,754 spots (generic W-winner is a
   staircase).

## Files

- `scripts/intfail_census.py` — model, WD_core (verbatim from the K2666 kit,
  validated), full-subset cross-check, published anchors, census driver.
  `validate` / `census KMAX TMAX` modes.
- `scripts/intfail_census_ext.py` — chunked census extension with per-k
  checkpointing (used to extend k ≤ 40, t ≤ 250 → k ≤ 48, t ≤ 300 across
  process limits; superseded by the single full re-run, kept for the
  determinism cross-check).
- `scripts/intfail_structure.py` — WD winner-subset extraction
  (WD_core_subset) and structure analysis.
- `scripts/intfail_mechanism.py` — Lemma P1 checks, winner-structure /
  Proposition-M / Theorem-T-condition verification at every sparse failure
  (`p1`, `propm`, `eps` modes).
- `scripts/intfail_cotrule.py` — cot-hit discriminating power.
- `scripts/intfail_pairmodel.py` — naive pair-model negative result.
- `scripts/intfail_tie.py` — Theorem T biconditional verifier (8,832 cases).
- `scripts/intfail_k2.py` — k=2 structural account on a rational grid.
- `outputs/census.json` — full census k ≤ 48, t ≤ 300 (314 failure records
  with value ids and winner pairs).
- `outputs/validate.json` — WD_core vs full enumeration + 6 published
  anchors, all OK.
- `outputs/p1.json`, `outputs/propm.json`, `outputs/eps.json`,
  `outputs/cotrule.txt`, `outputs/pairmodel.txt`, `outputs/tie.json`,
  `outputs/k2.json`.
- `proof.md` — statements with [PROVED]/[COMPUTED]/[OBSERVED] labels, full
  hand proofs of P1, P2, Theorem T, the Prop M corollary, the k=2 crossing
  algebra, and the K2666 correction.
- `MANIFEST-sha256.txt`.

## Reproduce

```sh
python3 scripts/intfail_census.py validate        # anchors + cross-check
python3 scripts/intfail_census.py census 48 300   # ~70 s, writes census.json
python3 scripts/intfail_tie.py                    # Theorem T, 8832 cases
python3 scripts/intfail_k2.py                     # k=2 grid, 363 spots
python3 scripts/intfail_mechanism.py p1|propm|eps
python3 scripts/intfail_cotrule.py
python3 scripts/intfail_pairmodel.py 48 300
```

Determinism: `census 48 300` was run twice (once via the chunked extension +
merge, once as a single run); the 314-record failure lists are identical.
All arithmetic is exact (integers / Fractions); the only floats are in the
ε/cot display tables, which are not used for any verdict.

## Epistemic status

- [PROVED] (universal, hand proof + machine check): Lemma P1, Lemma P2,
  Theorem T, Prop M corollary.
- [COMPUTED] (exact, stated finite range): census, k=2 grid account,
  pair-model counts, determinism.
- [OBSERVED] (finite evidence only): winner = pair structure at all 18
  sparse failures; cot-hit necessity; "no third structure wins" for k = 2.
- No claim is made about the sparse failure set outside the census range.
