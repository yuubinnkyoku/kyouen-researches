# Independent audit 103 — K1519 / K1520 / K1518 / K1513 (fresh code, no edits to the items)

Scope: the four items added/updated last round. All checks below were run with code written
from scratch in this directory (`w3q.py` = own W(3,q) model; `a1..a5` = own verifiers), on
the raw board `research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt` where a
board is involved. My model's isotropic line set is **identical** to the board file
(`same_line_set: true`, 400 points / 400 lines), so numbering conventions agree.

Reproduce: `python a1_polar.py; python a1c_q7cert.py; python a2_quadratic.py;
python a3_krein.py; python a4_arithmetic.py; python a5_board.py`.
Reports: `a1_polar_report.json`, `a1_polar_q7_from_cert.json`, `a2_quadratic_report.json`,
`a3_krein_report.json`, `a4_arithmetic.json`, `a5_board_report.json`.

## PASS/FAIL table

| # | Claim | Verdict | My numbers |
|---|---|---|---|
| 1 | K1520 Thm A: `|S∩L| + |S∩L⊥| = 2m` for all non-isotropic `L` | **PASS** | 0 violations on 5 m-ovoids: (3,2) 90 lines, (5,2) 650, (5,3) 650, (5,4) 650, (7,2) 2450 |
| 1a | polarity fixed-point-free on non-isotropic lines, involutive | **PASS** | `fixed = 0`, `involution_failures = 0` in all 5 cases |
| 1b | `n_j = n_{2m−j}`, `Σn_j = q²(q²+1)`, `Σj n_j = m q²(q²+1)`, `ΣC(j,2)n_j = …` | **PASS** | all three moments exact in all 5 cases (e.g. (5,3): 650 / 1950 / 2535) |
| 1c | re-derivation of the `C(j,2)` moment | **PASS** | own derivation `ΣC(j,2)n_j = m q(q²+1)(m(q−1)+1)/2` (via `#{{P,Q}⊂S : B(P,Q)≠0}`, using `|S∩perp(P)| = (q+1)m−q`); matches item's formula with `N = |S|` (see D1) |
| 1d | `2m = q+1 ⟺ m = (q+1)/2` | **PASS** | trivial integer identity, checked odd q<60, all m; no content beyond `m=(q+1)/2` |
| 2 | K1520 Thm B: all perp-derived quantities are integer-valued polynomials | **PASS** | 23 quantities (own derivation) + 276 pairwise products: all integral for every odd q ∈ [3,41] and all m, and on the calibration grid |
| 2a | "no quantity integral at (5,3),(9,5) but not at (7,3)" | **PASS but vacuous** | search over family + products: 0 hitters — because every member is integral *everywhere* (see D2) |
| 3 | no quadratic refinement of the alternating form, odd char | **PASS** | `rank A = 10 < rank[A|b] = 11` for q=3,5,7 (10 unknowns, 16 basis-pair equations); q=3 brute force: 0 of 59 049 coefficient vectors satisfy all 6 561 (x,y) pairs |
| 4 | K1520 Krein parameters: q=3 `[15, 20/3, 10/3]`, q=5 `[65, 156/5, 104/5]`, none vanishes | **PASS (identified)** | triples are exactly `(q⁰₂₂, q¹₂₂, q²₂₂)` of the 3-class scheme (equality / collinear / non-collinear), standard normalisation `E_i∘E_j = (1/v)Σ_k q^k_{ij}E_k`. Reproduced exactly; exact-matrix cross-check (idempotents, traces = m, ΣE = I, orthogonal) agrees |
| 4a | closed forms (mine) | — | `q⁰₂₂ = q(q²+1)/2`, `q¹₂₂ = (q−1)(q+1)(q²+1)/(4q)`, `q²₂₂ = (q−1)²(q²+1)/(4q)`; all 8 parameters with i,j,k ≥ 1 are > 0 for every odd q ∈ [3,39] |
| 5 | K1519: `(q+1)/2`-ovoid exists for q=5 | **PASS** | built a 78-point 3-ovoid of W(3,5) by exact ILP (all 156 lines exactly 3 points), then verified Thm A on it |
| 6 | K1518: 149-point 3-safe set | **PASS** | `climbA_149.json`: 149 pts, line histogram `{3:392, 2:8}`, max 3; the 8 deficient lines are concurrent at point **205**, which **is in S** (item's "inside" claim confirmed); counting identity `Σ(3−|S∩L|) = 8 = 1200−8·149` ✓ |
| 6a | K1518: 200-point 4-ovoid | **PASS** | `m4_from_2ovoids.json example_points`: 200 pts, all 400 lines exactly 4 |
| 6b | (bonus) K(1) ≥ 33 witness | **PASS** | 33 pts, max line count 1, histogram `{0:136, 1:264}` — matches K1513 exactly |
| 7 | K1513: sweep final numbers | **PASS (chain reproduces)** | `C(400,3) = 10 586 800`; `1 851 484 / C(400,3) = 17.49%`; survival chain: rule of three (56 runs, 0 resolved) → median ≥ 12.589·C; C = 7.72M ⇒ **97.2M**; integrating `rate(c)=9.06k/s·(c/1M)^{−0.36}` to 97.2M ⇒ **11.38 h/orbit** ⇒ **979 CPU-h** for 86 orbits — all reproduce |
| 7a | K1513: orbit-completeness checklist | **NOT VERIFIABLE here / one arithmetic error found** | `stab_q7.bin`, `group_q7.bin`, `check_group.py`, `group_closure.c` are all absent from the checkout (as K1513 says). The quoted "order 235 200 incompatible with 1176 spreads" is arithmetically **wrong** as stated — see D3 |

## Discrepancies

**D1 (minor, documentation).** K1520 writes the second moment as `Σ C(j,2) n_j = N q (m(q−1)+1)/2`
without defining `N`. Numerically the correct factor is `N = |S| = m(q²+1)` (so the value is
`m q(q²+1)(m(q−1)+1)/2`); the ambient point count `q³+q²+q+1` gives wrong values. Values verified:
150 / 1170 / 2535 / 4420 / 4550 for the five ovoids. Same symbol `N` is used for the point count
in K1516's context, so this is a real (if small) ambiguity.

**D2 (minor, logic).** K1520's calibration sentence "there is no quantity that is integral at
(5,3),(9,5) but not at (7,3)" is presented as a search finding, but it is forced: every quantity
in the family is integer-valued for *all* odd q and *all* m (I verified 23 quantities and their
276 products over odd q ∈ [3,41], all m, and on the grid). Hence no such quantity can exist, and
the claim carries no information about (7,3) beyond Theorem B itself. Stated as evidence for
"arithmetic blindness" it is fine; as an empirical result it is vacuous. No correction of the
mathematical content is needed.

**D3 (medium, arithmetic; affects the strength of the orbit-completeness argument).** K1513 (b)
quotes `group_closure.c`'s header: "order 235,200 is incompatible with the 1176 spreads
(= 8·147) unless |Stab(spread)| = 117 600 = |PSp(4,7)|/1176". This is arithmetically wrong:
`|Sp(4,7)| = 7⁴·48·2400 = 276 595 200`, and `276 595 200 / 1176 = 235 200` **exactly**
(`235 200 × 1176 = 276 595 200`, verified). So the order 235 200 is precisely what the spread
stabiliser *must* be if the group is transitive on 1176 spreads — the quoted "incompatibility"
does not exist, and the "117 600" in the sibling `final_report.md`/`report.py` is off by a
factor 2. The separate 86-vs-96 Burnside discrepancy and the missing per-orbit sizes remain
genuine (and K1513's own conclusion — treat the orbit split as unverified — is unaffected and
still the right call). Severity medium because this sentence is one of the two stated reasons
for distrusting the split.

**D4 (minor, reproducibility).** The 97.2M median bound corresponds to a per-run conflict cap
of 7.72M, whereas the quoted total `420 640 000 / 56 = 7.51M` per run gives 94.5M (−2.8%). The
chain is consistent to ~3%; the exact constant used for the cap is not recorded.

## Notes / limits of this audit

* q=7 `m`-ovoids: my exact ILP (400 vars / 400 equalities, `m=2`) hit a 180 s limit without a
  feasible point, and a min-conflicts local search stalled at cost 32 (never 0). So the q=7
  evidence for Theorem A is a **replayed certificate** (repo `seed100_2ovoid.json`, 100 points,
  independently confirmed to be a 2-ovoid, then all 2450 non-isotropic lines checked with my own
  code), not an independent construction. Independently built: (3,2), (5,2), (5,3), and (5,4)
  as the union of two disjoint 2-ovoids.
* K1519 is largely a literature statement (BLP/CCEM/Thas/De Beule–Mannaert–Smaldore/Gavrilyuk–
  Metsch–Pavese); only its computational core (the q=5 `(q+1)/2`-ovoid) is audited here. The
  literature attributions were **not** re-checked against the papers in this pass.
* No item was edited. No git operations. No PDFs/HTML produced.
