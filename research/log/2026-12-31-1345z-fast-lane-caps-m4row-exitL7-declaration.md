# Fast lane declaration: K8301 — caps m=4 row L(7)=(7,1): third-integer quadratic exit (2/3)v^2 with delta stabilizing at 0 from v=10 (Theorem EXITL7-Q)

- Timestamp: 2026-12-31 13:45Z (1100z fast-lane session, continuation after K8300)
- Lane: fast lane. Prior state at declaration: HEAD 8db604bd (long-term-lane takeover, unrelated). K8301 confirmed free (commit log + search; K8300 is the latest fast-lane number, published b2dfc5ec).

## Claim to be proven (universal theorem, caps model, m=4, row L(7)=(7,1), d=2 side)

Conventions: t >= 4, w >= 4, v := w-2, N = t(w-1), below ⟺ B < Phi(5) ⟺ V >= 1, e(v) := max{t >= 4: V >= 1}.

1. **Raw closed form (3 base levels, same family shape as L(6))**:
   V(L7) = 18 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-7)C(N-1,t-1)
           - 2C(N-7,t) - (t-1)C(N-7,t-1)
   (verified vs engine on t=4..35 x w=4..24, 0 mismatches).
2. **Rational Pascal form (basis C(N-7,t-1))**:
   V·D* = C(N-7,t-1)·NumL7 + 18·D*,  D* = t(tv)(tv-1)(tv-2)(tv-3)(tv-4)(tv-5) > 0 (tv >= 6),
   NumL7 = -(3v^2+3v+1)^2·t^8 + (6v^6+18v^5+90v^4+270v^3+297v^2+145v+28)t^7
         - (108v^5+387v^4+1386v^3+2202v^2+1389v+322)t^6
         + (816v^4+3168v^3+7533v^2+6691v+1960)t^5 - (3384v^3+12075v^2+16881v+6769)t^4
         + (8106v^2+20956v+13132)t^3 - (10236v+13068)t^2 + 5040t   (degree 8 in t).
   The t^8 coefficient is -((v+1)^3 - v^3)^2 — the 2-1-1 main-balance cancellation
   (v^6 and v^5 parts cancel across the three base levels, exactly as in L(6)),
   leaving lead degree 4 in v; the t^7 coefficient leads +6v^6.
3. **Theorem EXITL7-Q (universal)**:
   L(7)=(7,1) is below-Phi(5) ⟺ 4 <= t <= e(v), where
   - v in [2,9]: e(v) in {9, 13, 19, 26, 34, 44, 54, 66} (finite list);
   - v >= 10: e(v) = (2v^2+2v+21-[v≡1 mod 3])/3 = floor((2v^2+2v+21)/3)  — NO delta correction.
   Equivalently e(v) = floor((2v^2+2v+21)/3) - delta(v) with delta(v) = 2 (v∈{2,3}),
   1 (v∈{4,5,6,8,9}), 0 (v=7 and v>=10): delta stabilizes at 0 from v=10 — the
   earliest and cleanest stabilization in the m=4 family.
   Proof architecture:
   (a) Lemma U7 (8-level ASCENDING cascade, v >= 9): d_k(v) := D^k NumL7(4,v) > 0
       for k=0..7, all v >= 9 (per-term scale bounds, nb <= 9) + D^8 NumL7 =
       -40320(3v^2+3v+1)^2 < 0 constant => NumL7 single-peaked with a single zero
       crossing => NumL7 >= 0 ⟺ [4, e_num(v)] (single interval).
   (b) Lemma E7 (endpoints, v >= 10, per residue r ∈ {0,1,2}): with
       e_r(v) = (2v^2+2v+c_r)/3 (c_r = 21 for r∈{0,2}, 20 for r=1), substitute
       v = 3m+r: E'_r(m) = 3^8·NumL7(e_r(3m+r), 3m+r) > 0 and
       F'_r(m) = 3^8·NumL7(e_r(3m+r)+1, 3m+r) < 0 for all m >= m0(r) ∈ {3,4}
       (degree-18 polynomials in m, per-term scale bounds nb <= 24, grid
       corroboration to m=3000, exact integer spot identities) => the single
       crossing point is e_r(v)+1 => e(v) = e_r(v) exactly for v >= 10.
   (c) Finite classes v ∈ [2,9]: direct Num scans on [4, tail bound] (per-v
       negative tail via per-term bound, nb <= 69) — contiguity as verified fact.
   (d) Lemma R7 (sign-transfer chain): C(N-7,t-1) > 18·D* for all t >= 25, v >= 2
       (base t=25: grid v∈[2,8] + crude v >= 9: C(25(v+1)-7,24) >= v^24 >
       1.099e11·v^6 >= 18·D*(25,v) since 9^18 > 1.099e11; step: (tv-6)t^6 >=
       (t+1)(t+2)^6 via H(t) = 2t^7-6t^6-(t+1)(t+2)^6 >= 0 for t >= 20,
       per-term bound nb=20). Then Num >= 0 => V >= 18 >= 1 (below); Num <= -1 and
       chain => V·D* <= -C+18D* < 0 (not below). t ∈ [e+1,24] direct.
4. **Structure (first third-integer quadratic exit)**: the main balance is
   t ≈ 6v^6/(3v^2+3v+1)^2 ~ (2/3)v^2 — fifth confirmation of the main-balance
   rule (observation grade): (3,4) 3v, (2,5) 3v+1, (3,5) 6v^2, (2,6) (3/2)v^2, L(7) (2/3)v^2.
   New family-level conjecture (observation grade, NOT part of the theorem):
   for L(a)=(a,1), a >= 6, the 2-1-1 cancellation leaves the t^{a+1} lead at
   degree 4 in v and the t^a coefficient at degree a-1 in v, so the exit order
   is v^{a-5}: L(6) linear (3v, K8300), L(7) quadratic ((2/3)v^2, this item),
   L(8) cubic, ... — explaining why K8292's scan hit its cap at L(8)+.
   The exit column 9,13,19,26,34,44,54,66 (v=2..9) then (2/3)v^2+(2/3)v+7 for
   v >= 10; exact e(v) verified to v=400 (Num level) and v=60 (V level), 0 mismatches.

## Gates (verify_exitL7_quadratic.py)
G1 engine regression + raw 3-level form; G2 Pascal identity + NumL7 closed forms +
D^8 constant; G3 U7 cascade (d_k identities + universal positivity v>=9 + step
identity + corroboration); G4 E7 endpoints (m-polys, scale bounds, spot identities,
grids); G5 R7 chain (base grid, crude v>=9, H(t), ratio step, assembled grid);
G6 assembly (finite v=2..9 scans + tails, formula==bisection v=10..200 Num level,
V-level bisection v=10..60, engine end-to-end, B-level).

## Publication plan
research/experiments/caps-m4row-exitL7-20261231/ (README.md,
scripts/verify_exitL7_quadratic.py, output/exitL7_verification.json, MANIFEST.sha256),
knowledge item K8301-caps-m4-exitl7-quadratic.md (kind: proposition, status: proved
upon ALL GATES PASS), session log. Main direct. On conflict: record and defer.
