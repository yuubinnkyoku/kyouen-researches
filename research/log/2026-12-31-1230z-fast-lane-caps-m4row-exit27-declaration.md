# Fast lane declaration: K8299 — caps m=4 row (2,7) exit structure: finite-v exit divergence, never-exit for v>=6

- Timestamp: 2026-12-31 12:30Z (1100z fast-lane session, continuation)
- Lane: fast lane (short/medium rigorous results), long-lane subjects (11x11) untouched
- Prior state at declaration: HEAD d2ca20cd (K8298 EXIT26 published). K8299 confirmed free.

## Claim to be proven (universal theorem, caps model, m=4, row r=(2,7))

Below region of the (2,7) caps row, in the V-level convention (below ⟺ V >= 1, e(v) = max{t >= 4: V(t,v) >= 1}):

1. **Finite-v exits**: e(2) = 23, e(3) = 52, e(4) = 130, e(5) = 498.
2. **Never-exit for v >= 6**: for every v >= 6 and every t >= 4, V(2,7)(t,v) >= 1. The below region is all of t >= 4 — no exit exists.
3. **Structure**: (2,7) is the first figure whose exit diverges to infinity at a *finite* v. The exit column 23, 52, 130, 498 diverges as v -> 6^-, explained by the t^6 coefficient of the Pascal numerator Num27, namely v^4 - 4v^3 - 8v^2 - 5v - 1, which is negative for v <= 5 (-59, -115, -149, -101) and flips to +113 at v = 6.
4. **New coefficient phenomenon**: the normalization V(2,7) = 19 + 9C(n,t-1) + (t+21)C(n,t-2) + ... (n = N - 7) contains a positive coefficient that *increases with t* — (t+21)C(n,t-2) — the first such shape in the m=4 family; this term powers the never-exit regime.

## Proof plan (gates of verify_exit27.py)

- G1: engine regression + normalization form match (0 mismatch, t=4..35 x w=4..19, already confirmed pre-declaration).
- G2: Pascal identity V·D = C(n,t-6)·Num27 + 19·D grid (D = (t-1)(t-2)(t-3)(t-4)(t-5)) + per-v closed form of Num27 (degree-6 in t, coefficients as polynomials in v).
- G3: chain C(n,t-6) > 19·D for t >= 15, v >= 2 (ratio step (tv-1)/(t-5) vs t/(t-5)) + sign transfer: Num27 < 0 ⟹ V < 1.
- G4: domination lemma (the core of never-exit): for v >= 6, t >= 7, each negative share bound C(n,t-3)/C(n,t-2) <= 1/6, C(n,t-4)/C(n,t-2) <= 1/36, C(n,t-5)/C(n,t-2) <= 1/216, C(n,t-6)/C(n,t-2) <= 1/1296 gives |negatives| <= 1183/1296 · t · C(n,t-2) < (t+21)C(n,t-2), hence V >= 19 + 9C(n,t-1) > 1; t ∈ [4,6] all coefficients positive. Grid + exact fraction comparison.
- G5: v ∈ {2,3,4,5} finite classes: direct V-scan on [4, e(v)], per-v Num27-tail negative_forall_ge (t^6 coefficient < 0) + chain for t >= e(v)+1 >= 24 > 15.
- G6: assembly — V-level exit bisection v=2..5 == {23,52,130,498}, v=6..15 V >= 1 grid + spot checks, engine end-to-end, B-level cross-check.

## Publication plan

kit at research/experiments/caps-m4row-exit27-20261231/ (README.md, scripts/verify_exit27.py, output/exit27_verification.json, MANIFEST.sha256), knowledge item K8299-caps-m4-exit27.md (kind: proposition, status: proved upon ALL GATES PASS), session log. Main direct, no branch/PR (repo policy). On push conflict: record and defer.
