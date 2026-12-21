# PROOF: direction dichotomy for size-q caps in AG(2,q), q even

Experiment: `research/experiments/ag2q-evenchar-sizeq-cap-direction-dichotomy-20261129/`
Conventions identical to K1418 (`dircover`): AG(2,q) ⊂ PG(2,q) with line at infinity ℓ_∞; point id = y·q + x; direction 0 = vertical, 1+slope; q+1 directions. Field moduli e=2..7: 0x7, 0xB, 0x13, 0x25, 0x43, 0x89.

Throughout q = 2^h, h ≥ 2 (so q ≥ 4 and q even).

## 0. Definitions

For S ⊆ AG(2,q):
- S is a **cap** if no line of PG(2,q) meets S in 3 points (equivalently no 3 points of S collinear in AG).
- A **secant** of S is a line meeting S in at least 2 points.
- Direction d (a parallel class of q affine lines, plus its point at infinity ∞_d ∈ ℓ_∞) is **determined** by S if some line of direction d is a secant; otherwise **undetermined** (every line of direction d meets S in ≤ 1 point).
- u(S) = number of undetermined directions.
- S is **complete** if every point of AG(2,q) outside S lies on some secant of S.

## 1. Lemma L1 [PROVEN, elementary]: (q+2)-arcs in PG(2,q), q even, have no tangents

**Lemma L1.** Let A be a (q+2)-arc of PG(2,q), q even (i.e. |A| = q+2 and no 3 points of A collinear). Then every line of PG(2,q) meets A in 0 or 2 points (in particular A has no tangents, and no 3-secants by assumption; such an A is called a hyperoval).

*Proof.* Suppose the line ℓ is tangent to A at P ∈ A. The other q+1 points of A each lie on exactly one of the q+1 lines through P. Any line through P other than ℓ meets A in P plus at most one further point (two further points would give 3 collinear points of A). Since ℓ meets A only in P, the q lines through P other than ℓ carry at most q points of A ∖ {P}, but |A ∖ {P}| = q+1 > q. Contradiction. □

(Relation to K1419: K1419 Lemma A establishes the 0-or-2 property for the explicit conic-plus-nucleus hyperoval; L1 is the corresponding statement for an *arbitrary* (q+2)-arc and is used here as the engine of the dichotomy.)

## 2. Theorem A [PROVEN]: u(S) ≤ 2 for every size-q cap

**Theorem A.** Let S be a cap of AG(2,q) with |S| = q, q ≥ 4. Then u(S) ≤ 2.

*Proof.* Suppose u(S) ≥ 3 and let d₁ ≠ d₂ ≠ d₃ be three undetermined directions, with points at infinity ∞₁, ∞₂, ∞₃ ∈ ℓ_∞. Consider S̄ = S ∪ {∞₁, ∞₂} in PG(2,q). We claim S̄ is a (q+2)-arc:
- ℓ_∞ meets S̄ exactly in {∞₁, ∞₂} (the affine points of S are not on ℓ_∞, and ∞₃ ∉ S̄): 2 points.
- A line of direction d₁ (through ∞₁, other than ℓ_∞) meets S̄ in ∞₁ plus at most one point of S (d₁ undetermined): ≤ 2 points. Same for d₂.
- Any other affine line meeting S̄ in ≥ 3 points would meet S in 3 collinear points, contradicting S cap.
So no 3 points of S̄ are collinear, |S̄| = q+2. By Lemma L1 every line meets S̄ in 0 or 2 points.

Now consider the q affine lines of direction d₃. As PG lines each meets S̄ in 0 or 2 points; none of them contains ∞₁ or ∞₂ (they meet ℓ_∞ only in ∞₃ ∉ S̄), so their intersection with S̄ is contained in S. Since d₃ is undetermined, each meets S in ≤ 1 point, hence meets S̄ in ≤ 1 point; by the 0-or-2 property each meets S̄ (and hence S) in **0** points. But the q points of S each lie on exactly one line of direction d₃, so at least one such line meets S in ≥ 1 point — contradiction. □

## 3. Theorem B [PROVEN]: u(S) = 2 ⟹ S complete

**Theorem B.** Let S be a size-q cap of AG(2,q) with u(S) = 2, undetermined directions d₁, d₂ (q ≥ 4). Then S is complete.

*Proof.* As in Theorem A, S̄ = S ∪ {∞₁, ∞₂} is a (q+2)-arc, so by Lemma L1 every line meets S̄ in 0 or 2 points. Let P ∈ AG(2,q) ∖ S. Each point of S̄ lies on exactly one line through P, and each line through P carries 0 or 2 points of S̄, so the number of S̄-secants through P is (q+2)/2 = q/2 + 1. At most two of them pass through an infinity point (the lines P∞₁ and P∞₂; such a line carries exactly one affine point of S since d_i is undetermined). Hence at least q/2 + 1 − 2 = q/2 − 1 ≥ 1 secants through P carry two points of S; P lies on a secant of S. Since P was arbitrary, S is complete. □

## 4. Theorem C [PROVEN, classical-cited]: u(S) = 1 is impossible

**Classical input (Segre's nucleus theorem, cited, not re-proved).** In PG(2,q) with q even, the q+1 tangents of an oval (a (q+1)-arc) are concurrent; their common point n is the nucleus. This is the classical theorem of tangents for even order (B. Segre; see any standard reference on ovals in planes of even order). Each point of an oval lies on exactly one tangent (proof included below for completeness, since it is elementary).

*Elementary sub-fact.* For a (q+1)-arc O and P ∈ O, each of the q other points of O determines with P a line meeting O in exactly {P, Q} (no 3 collinear), and distinct Q give distinct lines; so exactly q lines through P are secants and exactly one is tangent.

**Theorem C.** Let S be a size-q cap of AG(2,q), q even, q ≥ 4. Then u(S) ≠ 1.

*Proof.* Suppose u(S) = 1 with undetermined direction d₁ and ∞₁ ∈ ℓ_∞ its point at infinity. Consider S̄ = S ∪ {∞₁}. Lines through ∞₁ other than ℓ_∞ (affine lines of direction d₁) meet S̄ in ∞₁ plus ≤ 1 point of S (d₁ undetermined); since q points of S lie on the q lines of direction d₁ with ≤ 1 each, every such line carries exactly one point of S, so each is a secant of S̄. ℓ_∞ meets S̄ only in ∞₁ (other infinity points are not in S̄). Any other line with 3 points of S̄ would give 3 collinear points of S. So S̄ is a (q+1)-arc, i.e. an oval, and its unique tangent at ∞₁ is ℓ_∞ (all other lines through ∞₁ are secants).

By the nucleus theorem the q+1 tangents of S̄ are concurrent at a nucleus n, and n lies on the tangent at ∞₁, i.e. n ∈ ℓ_∞. Moreover n ∉ S̄ (a nucleus is not on the oval), so n = ∞₂ is the point at infinity of a second direction d₂ ≠ d₁. Every line through n is one of the q+1 tangents of S̄ (there are exactly q+1 lines through n, all concurrent tangents). In particular every affine line of direction d₂ (these are exactly the lines through n = ∞₂ other than ℓ_∞) is a tangent of S̄: it meets S̄ in exactly one point, which is not an infinity point (the only infinity point on it, n itself, is not in S̄). Hence every line of direction d₂ meets S in exactly one point, so d₂ is undetermined — contradicting u(S) = 1. □

*Corroboration (not part of the proof):* the exhaustive censuses below find u = 1 exactly zero times among all q-caps of AG(2,4) and AG(2,8).

## 5. Corollary D [PROVEN]: the dichotomy, and the hyperoval correspondence

**Corollary D (dichotomy).** For every size-q cap S of AG(2,q), q ≥ 4: u(S) ∈ {0, 2}. If u(S) = 2 then S is complete and D(S) = q − 1 (exactly the two directions of the added infinity points are undetermined).

**Corollary E (hyperoval secant-section correspondence) [PROVEN].**
(a) If u(S) = 2 then S̄ = S ∪ {∞₁, ∞₂} is a hyperoval of PG(2,q) and ℓ_∞ is a secant of S̄ meeting it exactly in {∞₁, ∞₂}; S = S̄ ∖ ℓ_∞.
(b) Conversely, let H be any hyperoval of PG(2,q) and let ℓ be a secant of H (every line meets H in 0 or 2 by L1; secants exist, e.g. any 2 points of H). In AG = PG ∖ ℓ, the section S = H ∖ ℓ has size q, is a cap, and has u(S) = 2 with undetermined directions exactly those of the two points of ℓ ∩ H; hence S is complete with D = q − 1 (Theorem B).
*Proof of (b).* S is a cap. Let ℓ ∩ H = {A, B}, playing the role of infinity points of directions d_A, d_B. A line of direction d_A (a PG line through A, ≠ ℓ) meets H in 0 or 2 points by L1; it contains A ∈ H, hence exactly 2, and its second H-point is off ℓ (the only H-points on ℓ are A, B, and a line through A other than ℓ meets ℓ only in A), i.e. in S. So every d_A-line meets S in exactly one point: d_A undetermined; likewise d_B. For any other direction d′ with infinity point Z ∈ ℓ ∖ {A, B} (so Z ∉ H) and any P ∈ S, the line PZ meets H in 0 or 2 points, contains P ∈ H, hence contains a second point Q ∈ H; Q ∉ ℓ (PZ ∩ ℓ = Z ∉ H), so Q ∈ S and PZ is a secant of S of direction d′: d′ determined. Hence u(S) = 2, D(S) = q − 1, and completeness follows from Theorem B. □

This is the secant-line companion of K1419's exterior-line section theorem (K1419 uses an external line, obtaining a (q+2)-cap covering all q+1 directions; here a secant line yields a q-cap covering exactly q − 1 directions). Both are sections of the same object class (hyperovals).

**Proposition F (reduction of the open half) [PROVEN].** If S is a complete size-q cap of AG(2,q) with u(S) = 0, then S is a complete q-arc of PG(2,q) (every point of PG(2,q) outside S lies on a secant of S). Conversely a complete q-arc of PG(2,q) contained in AG (with ℓ_∞ a 0-secant... if additionally no secant of S equals... ) — in particular, K1418 open problem (a) ("every complete size-q cap of AG(2,q) has exactly 2 undetermined directions") is equivalent to: **PG(2,q), q even, admits no complete q-arc whose secants cover all affine points and all infinity points**; the cleanest open form: *does PG(2,q), q even, admit a complete arc of size q?* For q odd the answer is no by Segre's theorem (every q-arc of PG(2,q), q odd, lies in a conic, hence is incomplete); for q even this is open here.
*Proof.* u(S) = 0 means every direction is determined, i.e. every point ∞_d ∈ ℓ_∞ lies on an affine secant of S, hence is covered. Completeness in AG covers all affine points. So all PG points outside S are covered: S is a complete arc of PG(2,q). (The converse direction is immediate: a complete arc of PG contained in AG ∪ (secants covering ℓ_∞) has u = 0 and is AG-complete.) □

## 6. What is proven, what is finite, what is open — claim types

- [PROVEN, universal, elementary] L1, Theorem A, Theorem B, Corollaries D, E; [PROVEN, classical-cited] Theorem C (Segre nucleus theorem cited, rest elementary); [PROVEN] Proposition F (reduction).
- NOT proven: u(S) = 0 ⟹ S incomplete. The dichotomy leaves both u = 0 (necessarily incomplete — for q = 4, 8 by exhaustion) and u = 2 (complete) possible; completeness for u = 0 remains open for q ≥ 16 (Proposition F reduces it to nonexistence of complete q-arcs in PG(2,q), q even).
- [EXHAUSTIVE] q = 4: all 1,792 caps enumerated; among the 840 caps of size 4: u-histogram [720, 0, 120, 0, ...], joint (u, complete) = u=0: 720 incomplete / 0 complete; u=2: 0 incomplete / 120 complete. Zero u = 1, zero u ≥ 3 (Theorems A/C verified exhaustively), **complete ⟺ u = 2 among size-4 caps**. Calibration: per-k cap/complete counts identical to K1418/K1408 (16/120/480/840·120/336·0/16·0 etc., complete {4:120, 6:48}).
- [EXHAUSTIVE] q = 8: all 9,136,800 caps enumerated; among the 584,640 caps of size 8: u-histogram [564480, 0, 20160, 0, ...], joint (u, complete): u=0: 564,480 incomplete / 0 complete; u=2: 0 incomplete / 20,160 complete. Zero u = 1, zero u ≥ 3, **complete ⟺ u = 2 among size-8 caps**. Calibration: complete counts per k identical to K1418 (k=6: 959,616; k=8: 20,160; k=10: 12,544).
- [HEURISTIC, sampling] q = 16: 6,000 uniform random size-16 caps (seeds 2, 7; rejection rate disclosed in out/): u-histogram [4593, 0, 1407, 0, ...]; all 1,407 u = 2 caps complete, zero u = 2 incomplete; zero u = 1, zero u ≥ 3. q = 32: 100 random size-32 caps (seed 3): u-histogram [76, 0, 24, 0, ...], all 24 u = 2 complete, zero u = 2 incomplete.
- [HEURISTIC, SA landscape] maximizing u by simulated annealing over size-16 caps: from a u = 0 init (400,000 iters, seed 5) the best u ever reached is 0 (never leaves the u = 0 basin); from a u = 2 complete cap init (2,000,000 iters, seed 5) no swap is ever accepted (swap-frozen local maximum). Consistent with Theorems A/C; reported as observation, not proof.

## 7. Open problems (this experiment)

(a) u(S) = 0 ⟹ incomplete (equivalently: complete size-q cap ⟹ u = 2, i.e. K1418 (a) in full); by Proposition F equivalent to: PG(2,q), q even, has no complete q-arc. For q odd, Segre's q-arc-in-a-conic theorem gives the analogue; for q even, unknown here (exhaustively confirmed q = 4, 8; sampling q = 16, 32).
(b) Structure of u = 0 size-q caps: by Corollary E they are exactly the non-hyperoval-section caps. Is there a canonical family (e.g. graphs of permutation-like functions)?
(c) Odd-q analogue of the dichotomy: u ≤ 2 (Theorem A) uses only L1-free counting? — note L1 fails for q odd ((q+1)-arcs = ovals have tangents); Theorems A/B/C as stated use evenness in several places. A separate statement for odd q is open here.

## 8. Verification summary (details in README.md and out/verify_dich.log)

Two independent implementations: `scripts/capdich.js` (Node, table-free bitwise GF) produces all outputs; `scripts/verify_dich.py` (Python, digit-wise GF(2)[t] arithmetic, no shared code) re-derives: the full q = 4 census over all 2^16 subsets (joint (u, complete) histogram), witness checks (cap, u, completeness, S̄ is a (q+2)-arc via projective 3×3 determinants, S̄ line census 0/2 only) for q = 4, 8, 16, 32 witnesses, and both SA terminal states. All checks PASS (43/43). Fresh run after publication regenerates every output byte-identically (FRESH-RUN-OK).
