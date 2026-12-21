# PROOF.md — Direction coverage of complete caps in AG(2, 2^e)

All proofs are self-contained. q = 2^h, h >= 2. AG(2,q) has point set GF(q)^2.

## 0. Definitions

- **Direction classes.** The q+1 one-dimensional subspaces ("directions") of GF(q)^2 as a GF(q)-vector space; equivalently the parallel classes of lines. The *vertical* direction is ⟨(0,1)⟩; the direction of slope m ∈ GF(q) is ⟨(1,m)⟩. In characteristic 2, P − Q = P + Q.
- **Determined directions.** A direction d is *determined* by a point set S if some pair of distinct points of S has direction d, i.e., some line of direction d is a secant (a line meeting S in >= 2 points). D(S) = number of determined directions. A set *covering all directions* has D(S) = q+1.
- **Cap = arc**: no 3 collinear points; hence every line meets S in at most 2 points.
- **Complete cap**: every point of AG(2,q) \ S lies on a secant of S. (Equivalently, S is a maximal arc: a point P can be added while preserving the arc property iff P lies on no secant of S. This identity is used throughout and is immediate from the definition of collinearity.)

## 1. Lemma 1 (basic direction facts) — PROVEN

**Lemma 1.** Let S ⊆ AG(2,q) be a cap of size k, d a direction.
(a) d is undetermined ⟺ every line of direction d meets S in at most 1 point.
(b) If d is undetermined then k <= q.
(c) The number of secant lines of S in direction d is at most ⌊k/2⌋.

*Proof.* The lines of a fixed direction d partition AG(2,q) into q lines. (a): a pair of points of S lies on a common line of direction d iff the pair has direction d; so d is undetermined iff no line of direction d contains 2 points of S. (b): immediately, S has at most one point on each of the q lines of direction d. (c): the secant lines of direction d are disjoint (parallel), and each contains exactly 2 points of S (exactly, not at least, because S is a cap); hence their number is at most ⌊k/2⌋. ∎

**Corollary 1.**
(i) D(S) >= C(k,2)/⌊k/2⌋ >= k−1: the C(k,2) pairs of S are partitioned by direction, with at most ⌊k/2⌋ per direction.
(ii) An all-directions cap (D = q+1) requires C(k,2) >= q+1, i.e., k(k−1) >= 2(q+1).
(iii) A cap of size k = q has D >= q−1, i.e., at most 2 undetermined directions.
(iv) A cap with an undetermined direction has k <= q; **hence every complete cap with k > q covers all directions** (and dually: any cap missing a direction has k <= q). *Proof of (iv)*: by Lemma 1(b); "complete" is irrelevant for the conclusion. ∎

## 2. Theorem (parabola) — PROVEN

**Theorem.** Let q = 2^h, h >= 2, and P = {(t, t²) : t ∈ GF(q)} ⊂ AG(2,q). Then:
1. P is a cap of size q.
2. P is complete.
3. P determines exactly the q−1 directions of nonzero slope: D(P) = q−1; the undetermined directions are exactly the horizontal (slope 0) and the vertical.
4. Consequently, for every ordered pair (d1, d2) of distinct directions there is a complete cap of size q in AG(2,q) whose undetermined directions are exactly {d1, d2}: an AGL(2,q)-image of P. (GL(2,q) is transitive on ordered pairs of distinct 1-dim subspaces: two distinct directions span GF(q)^2.)
5. The value D = q−1 attains the Corollary 1(iii) lower bound for k = q caps.

*Proof.*
**(1) Cap, size q.** The squaring map t ↦ t² is a field automorphism of GF(2^h) (Frobenius), hence injective: |P| = q. A line of slope m with equation y = mx + c meets P in the solutions of t² + mt + c = 0. If m = 0 this is t² = c, which has exactly one solution (squaring is bijective). If m ≠ 0, substituting t = mu (u ≠ 0 allowed; also t = 0 handled by u = 0) gives m²(u² + u) + c = 0, i.e., u² + u = c/m². The map φ(u) = u² + u is a homomorphism (φ(u+u') = φ(u)+φ(u')) with kernel {0,1}, so each value is taken 0 or exactly 2 times: the line meets P in at most 2 points. A vertical line x = a meets P in the single point (a, a²). So no line meets P in 3 points: P is a cap.

**(3) Directions.** A pair of distinct points (t1, t1²), (t2, t2²) has t1 ≠ t2, so the pair is never vertical. Its slope is (t1² + t2²)/(t1 + t2) = (t1 + t2)²/(t1 + t2) = t1 + t2 ∈ GF(q)\{0}, the last because t1 = t2 would give slope 0... precisely: t1 + t2 ≠ 0 (distinct, characteristic 2) and the slope equals t1 + t2 which ranges over GF(q)* as the pair ranges over all pairs (for any s ≠ 0 pick t1 = 0, t2 = s). Slope 0 would need t1 + t2 = 0, i.e., t1 = t2, impossible. So the determined directions are exactly the q−1 nonzero slopes, and horizontal + vertical are undetermined.

**(2) Completeness.** Let Q = (a, b) ∈ AG(2,q) \ P; then b ≠ a². We show Q lies on a secant of P.

*Case a ≠ 0, b ≠ 0.* Consider the line y = (b/a)x. It contains Q. It meets P where t² = (b/a)t, i.e., t ∈ {0, b/a}; these are two distinct points (0,0) and (b/a, (b/a)²) of P (distinct since b/a ≠ 0), and both lie on this line (t = b/a: t² = (b/a)² = (b/a)·(b/a) ✓). So the line is a secant of P through Q.

*Case a ≠ 0, b = 0.* (Then Q ∉ P since a² ≠ 0.) Fix any m ≠ 0 and consider the line through Q of slope m: y = m(x + a) (characteristic 2). It meets P where t² + mt + ma = 0; substituting t = mu: u² + u = a/m. This has a solution iff Tr(a/m) = 0, where Tr is the absolute trace GF(q) → GF(2); standard fact: the image of u² + u is exactly the trace-zero subspace. Writing s = 1/m, the condition is Tr(a·s) = 0. The map s ↦ Tr(as) is a nonzero GF(2)-linear functional on the GF(2)-space GF(q) (nonzero because a ≠ 0: Tr is not identically zero and multiplication by a is bijective, so Tr(a·) is a nonzero functional). Its kernel has dimension h − 1 >= 1, so there is s ≠ 0 with Tr(as) = 0. For m = 1/s the equation u² + u = a/m has exactly 2 solutions u ≠ u' (kernel {0,1}), giving two distinct points t = mu, mu' of P on the line through Q: a secant.

*Case a = 0.* Then b ≠ 0 (Q ∉ P since 0² = 0 ≠ b). The line through Q of slope m meets P where t² + mt + b = 0, i.e., (t = mu) u² + u = b/m², solvable iff Tr(b/m²) = 0. As m ranges over GF(q)*, m² ranges over GF(q)* (squaring is bijective), so we need t' ≠ 0 with Tr(b·t') = 0; the functional t' ↦ Tr(bt') is nonzero (b ≠ 0), so its kernel, of dimension h − 1 >= 1, contains a nonzero t'. Taking m = sqrt(t'/b)^{-1}... concretely, m = (t'·b^{-1})^{2^{h−1}} satisfies m² = t'/b, and then Tr(b/m²) = Tr(b·b/t') = Tr(b²/t')... simpler: choose m with m² = t'·b^{-1}·b = ... we only need existence of m with b/m² in the trace-zero set {t' : Tr(bt') = 0}, which holds because m ↦ b/m² is a surjection of GF(q)* onto GF(q)*: pick t' ≠ 0 in the kernel and m = sqrt(b/t')... any m with m² = b/t' (squaring is bijective). Then Tr(b/m²) = Tr(t') = 0 ✓, and the line meets P in exactly 2 points: a secant through Q.

In all cases Q lies on a secant; P is complete. ∎

**Remark (novelty caveat).** Conic-related complete caps in even-order planes are classical territory; we did not perform a literature check in this environment. The proof above is elementary and self-contained; the repo claim is the proof + its role in the direction-coverage structure, not literature novelty.

**Remark (computation).** Verified computationally for e = 2..7 (`out_parabola_e{2..7}.json`, C internal verify + independent Python): arc ✓, complete ✓, D = q−1 ✓, missing = {slope 0, vertical} ✓.

## 3. Exhaustive results — EXHAUSTIVE

Full enumeration of all caps of AG(2,4) and AG(2,8) (DFS over points in increasing index order; a point is addable to an arc iff it lies on no secant; complete ⟺ no addable point; `dircover enum`). Counts calibrate exactly against the published K1408/K1300 boardwide census (which counts the empty set; ours does not):

| q | caps (this, nonempty) | + empty | published | maximal per k (this = published) |
|---|---|---|---|---|
| 4 | 1,792 | 1,793 | 1,793 | {4:120, 6:48} |
| 8 | 9,136,800 | 9,136,801 | 9,136,801 | {6:959,616, 8:20,160, 10:12,544} |

Direction spectra on complete caps (exact, full histograms in out/out_enum_q*.json):

| q | k | complete caps | D_min = D_max | all-directions |
|---|---|---|---|---|
| 4 | 4 | 120 | 3 | 0 |
| 4 | 6 | 48 | 5 | 48 (all) |
| 8 | 6 | 959,616 | 9 | 959,616 (all) |
| 8 | 8 | 20,160 | 7 | 0 |
| 8 | 10 | 12,544 | 9 | 12,544 (all) |

**Exact thresholds.** k_all(4) = 6; k_all(8) = 6: the smallest size of a complete cap covering all q+1 directions, by complete census.

**D-determinism.** At q = 4 and 8, D is a function of (q,k) on complete caps. This fails at q = 16 already (greedy terminals k=10 have D ∈ {15,16,17}).

## 4. k_all bounds for q = 16, 32, 64, 128

- **q=16: k_all = 9 [EXACT]**. Lower: K1410 proved min complete cap size 9 in AG(2,16) (exhaustive B&B), and k_all >= that. Upper: verified all-directions complete 9-cap witness (greedy, embedded in out/out_greedy_q16.json, double-verified).
- **q=32: k_all ∈ [10,14]**. Lower: k_all >= min complete cap size >= 10 (K1414 first-admissible bound). Upper: K1414's published 14-cap covers all 33 directions; our greedy witness at 15 (out/out_greedy_q32.json).
- **q=64: k_all ∈ [13,24]**. Lower: max of the completeness lower bound (K1410 Lemma A / K1416 first-admissible k = 13 for q=64) and Corollary 1(ii) (k(k−1) >= 2·65 = 130 → k >= 12): so k_all >= 13. Upper: verified greedy witness 24 (out/out_greedy_q64.json).
- **q=128: k_all ∈ [18,38]**. Lower: the completeness lower bound (K1410 Lemma A / K1416 first-admissible k = 18 for q=128) dominates Corollary 1(ii) (k(k−1) >= 258 → k >= 17). Upper: verified greedy witness 38 (out/out_greedy_q128.json); independently corroborates K1416's observation that among their witnesses the 38-cap is the first all-directions one. greedy2 (800 restarts) found no all-directions complete cap <= 37 (search statement, not nonexistence).

Summary table (observed/known):

| q | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| k_all | 6 | 6 | 9 | [10,14] | [13,24] | [18,38] |
| min complete cap (published bounds) | 4 | 6 | 9 | [10,14] | [13,23] | [18,32] |

## 5. Heuristic observations — HEURISTIC (seeds/params in out/*.json)

1. **k = q terminals sit at the parabola value D = q−1.** q=16: 1575/1575 k=16 greedy terminals have D=15. q=32: 2/2 k=32 terminals D=31. Matches the exhaustive q=4 (k=4: D=3) and q=8 (k=8: D=7) censuses and the parabola theorem. **Open:** is D = q−1 forced for *every* complete cap of size q (exhaustively true q=4,8; greedy-sampled q=16,32)?
2. **q = q+2 terminals are all-direction uniformly** at q=16 (5121/5121 at k=18) and q=8 (12,544/12,544 at k=10). Explanation open.
3. **Direction-restriction profile at q=128**: terminals k=39..42 can miss exactly 1 direction (D=128); the unique k=38 terminal is all-direction. The heavy restriction (D=31 for a 32-cap) seen in K1416's SA witnesses is stronger than anything greedy terminals show; smaller caps appear able to miss more directions, consistent with Lemma 1(b) (missing requires k <= q) and with the open question of a lower bound on D(k,q) for complete caps.
4. **greedy2** (direction-preferring: among sampled addable points, take one maximizing newly covered directions) produces all-direction terminals at essentially every size at q=64 (D=65 uniform) but does not produce smaller all-direction caps than plain greedy (q=64: min 24 both; q=128: min 39 vs 38).

## 6. Open problems

1. Is D = q−1 forced for every complete cap of size q in AG(2,2^h)? (Exhaustive q=4,8; sampled q=16,32; parabola shows attainability.)
2. Is there a function f(k,q) lower-bounding D for complete caps, stronger than Corollary 1(i)? (Exhaustive D-spectra at q=4,8 give the exact answer for all k there.)
3. Determine k_all exactly for q = 32, 64, 128 (current bounds above); in particular whether the gap k_all − mincomplete(q) (0 at q=4? no: q=4 gap = 2; 0 at q=8,16; unknown at 32..128) grows with q.
4. Does every even-q AG(2,q) admit complete caps of size q+2 covering all directions (observed q=8,16)? Such caps are the minimal D2-usable witnesses above size q.
5. Structural reason for "D-determined by k at q=4,8, not at q=16".

## 7. Relation to published items

- K1408/K1300: calibration anchors (cap and maximal-cap counts).
- K1409: "addable ⟺ unattacked" identity used in the DFS.
- K1410: Lemma A lower bounds; exact min complete cap q=16 = 9 (used for k_all(16)).
- K1413/K1416: D2 PG-transfer needs all-directions witnesses; k_all(q) = minimal D2-usable AG witness size; K1416's GF(2^7) direction-restriction observation is corroborated and framed by Lemma 1 and the q=128 bounds.
