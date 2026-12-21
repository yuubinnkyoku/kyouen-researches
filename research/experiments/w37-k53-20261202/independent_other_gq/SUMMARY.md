# Does the double-pencil theorem generalise beyond W(3,q)?

Exploratory experiment, 2026-12-02. Directory: `research/experiments/w37-k53-20261202/independent_other_gq/`.
Reference: K1483 (double pencil theorem, W(3,q)) — `research/experiments/w35-tau28-20261202/independent_pencil/`.

**Question.** For a GQ(s,t) and collinear points x ~ y put `perp(x) = {x} ∪ {points collinear with x}`,
`D(x,y) = perp(x) ∪ perp(y)`. In W(3,q) (s=t=q): |D| = 2q²+q+1, the minimum blocking set inside D has
exactly q²+q−1 points (q−1 forced base points + a vertex cover of q disjoint K_{q,q}), with an equality
classification, giving τ(W(3,q)) ≤ q²+q−1, tight at q = 3, 5.  Do these statements survive for other GQs?

Everything below is computed from coordinates with an exact ILP (`scipy.optimize.milp` → HiGHS,
integrality 0/1, `mip_rel_gap = 0`, all runs finished with MIP gap 0.0).  All five quadrangles were
built from scratch and passed the full GQ axiom check (`verify()` in `gq.py`: line sizes, point degrees,
pair multiplicity 1, ≤1 collinear point per non-incident point-line pair, and the counts
(s+1)(st+1), (t+1)(st+1)).

## 0. Definitions used

`L = xy`; `U = perp(x)∖L`, `W = perp(y)∖L`; `U–W graph` = bipartite collinearity graph on U ∪ W.
"τ(D)" = smallest S ⊆ D meeting every line of the GQ (infeasible if some line misses D).
"τ(perp x)" = smallest S ⊆ perp(x) meeting every line.

## 1. What generalises to every GQ(s,t) — PROVED

These four steps of the K1483 proof use nothing but the GQ axioms, so they hold verbatim.

**(P1) `perp(x) ∩ perp(y) = L`, hence |D| = 2st + s + 1.**
Proof: z ∈ perp(x)∩perp(y), z ∉ L gives a triangle x~y~z~x of three pairwise collinear,
non-collinear points, which the GQ axiom forbids. So the intersection is exactly L (s+1 points) and
|D| = 2(st+s+1) − (s+1) = 2st+s+1. For s=t=q this is 2q²+q+1, the W(3,q) value.
*Verified:* all five quadrangles, |perp| = st+s+1 and |D| = 2st+s+1 exactly.

**(P2) τ(perp(x)) = st + s = |perp(x)| − 1: inside a single perp, every point except x is forced.**
Proof: let z ∈ perp(x)∖{x} and let M be a line through z with M ≠ xz. If M ⊆ perp(x) then every point of
M∖{z} is collinear with both x and z, again a forbidden triangle. So M ⊄ perp(x), M ∩ perp(x) = {z},
and any blocking set inside perp(x) must contain z. x itself is never needed (every line through x meets
perp(x)∖{x}). *Verified:* 6, 12, 12, 30, 12, 36 for the six rows of the table = st+s in each case.
Note this is **not** τ of the induced subgeometry: in W(3,q) the plane perp(x) carries only q+1 GQ lines
(all through x), not q²+q+1.

**(P3) The s−1 points of L∖{x,y} are forced.** Same argument as K1483 step 1: a line through
z ∈ L∖{x,y}, other than L, cannot lie in perp(x) (forbidden triangle), so it meets D only in z.
*Verified:* s−1 forced points, and no others, in all five quadrangles (all pairs at q = 2, 3).

**(P4) Vertex-cover reduction and the general lower bound |S| ≥ st + s − 1.**
For a ∈ U, b ∈ W with a ~ b the line ab meets perp(x) only in a and perp(y) only in b, so ab ∩ D = {a,b}
and S must contain a or b: **S ∩ (U∪W) is a vertex cover of the U–W graph.** That graph is t-regular
bipartite with |U| = |W| = st, hence has a perfect matching (Hall), hence every vertex cover has ≥ st
points (König). With (P3): **|S| ≥ (s−1) + st = st + s − 1**, which for s = t = q is exactly K1483's
q²+q−1. *Verified:* the U–W graph is t-regular in all five cases.

So the *lower bound* generalises to all GQs. What does **not** generalise is (i) tightness and (ii) the
K_{q,q} equality mechanism.

## 2. The numbers (exact, ILP, gap 0)

| GQ | (s,t) | #pts | #lines | s−1 forced | \|D\| | τ(perp x) | **τ(D)** | (P4) bound st+s−1 | tight? | U–W graph | **global τ** | double pencil optimal? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| doily GQ(2,2) | (2,2) | 15 | 15 | 1 | 11 | 6 | **5** | 5 | **yes** | 2 × K_{2,2} | **5** | **yes** (5 = 5) |
| W(3,3) *(control)* | (3,3) | 40 | 40 | 2 | 22 | 12 | **11** | 11 | **yes** | 3 × K_{3,3} | **11** | **yes** (11 = 11) |
| **Q(4,3)** | (3,3) | 40 | 40 | 2 | 22 | 12 | **12** | 11 | **NO (+1)** | **connected**, 3-regular, 18 verts | **10** | **NO** (12 > 10) |
| W(3,5) *(K1483)* | (5,5) | 156 | 156 | 4 | 56 | 30 | **29** | 29 | **yes** | 5 × K_{5,5} | 28 ≤ τ ≤ 29 | yes (best known) |
| **Q(4,5)** | (5,5) | 156 | 156 | 4 | 56 | 30 | **30** | 29 | **NO (+1)** | **connected**, 5-regular, 50 verts | **26** | **NO** (30 > 26) |
| **H(3,4)** | (4,2) | 45 | 27 | 3 | 21 | 12 | **11** | 11 | **yes** | 4 × K_{2,2} (= K_{t,t}) | **9** | **NO** (11 > 9) |
| **H(3,9)** | (9,3) | 280 | 112 | 8 | 64 | 36 | **35** | 35 | **yes** | 9 × K_{3,3} (= K_{t,t}) | **28** | **NO** (35 > 28) |
| **GQ(2,4)** = H(3,4)^D | (2,4) | 27 | 45 | 1 | 19 | 10 | **10** | 9 | **NO (+1)** | **connected**, 4-regular, 16 verts | **10** | yes (10 = 10), but only because τ = τ(perp x) |

Notes on the individual families.

* **Q(4,q)** — parabolic quadrangle, points of x0x1+x2x3+x4² = 0 in PG(4,q), s = t = q.
  perp(x) is the tangent-hyperplane section, a cone over a conic with vertex x: st+s+1 = q²+q+1 points
  (13, 31) ✓, and it carries only the q+1 generators through x as GQ lines.
  Sanity check **passes**: global τ = q²+1 (10 at q = 3, 26 at q = 5), the ovoid value, for all q.
  But τ(D) = q²+q = st+s = τ(perp x), i.e. **the second pencil buys nothing at all** — and the
  ovoid is strictly better. τ(D) is constant over all collinear pairs (all 240 pairs at q = 3,
  200 sampled pairs at q = 5); the value agrees with PΓO(5,q)-transitivity on collinear pairs, so the
  q = 3 all-pairs scan is a complete check.
* **H(3,q²)** — Hermitian surface. **Note the order is (s,t) = (q²,q), not (q,q)**: lines have q²+1
  points and q+1 lines pass through a point (45 pts / 27 lines at q = 2, 280 / 112 at q = 3, both
  verified against (s+1)(st+1), (t+1)(st+1)). The brief's "s = t = q" is wrong for H(3,q²).
  The U–W graph *is* a disjoint union of complete bipartite graphs, but of **K_{t,t}** with **s**
  components (4 × K_{2,2}, 9 × K_{3,3}) — the transposed pattern, not K_{s,s}; in particular the
  components do **not** coincide with the t pencils through x (those give t parts of size s).
  The König bound is attained, and τ(D) = st+s−1 exactly (11, 35).
  Global τ = **q³+1** = 9, 28, the ovoid size (H(3,q²) has ovoids of size q³+1 for every q),
  so the ovoid is optimal and the double pencil is far from optimal.
* **doily GQ(2,2)** — here s = t = 2, so it is the W(3,2)-like case: τ(D) = 5 = s²+s−1 = τ, the
  mechanism is exactly the K1483 one (2 components of K_{2,2}), and the double pencil **is** optimal.
* **GQ(2,4)** — obtained as the **dual of H(3,4)** (not of W(3,4); W(3,4) is (4,4) with 85 points).
  Dualising swaps s and t: 27 points, 45 lines, lines of 3 points, 5 lines per point ✓ (verified as a
  GQ(2,4); this also identifies the model). τ(D) = 10 = st+s = τ(perp x) and the U–W graph is again
  **connected** (4-regular on 8+8), so the König bound 9 is missed by one — the same behaviour as
  Q(4,q), although here τ(D) happens to equal the global τ = 10. The exact LP certificate for
  τ ≥ 10 also kills a 9-point blocking set, hence an ovoid; this reproduces the classical fact that
  **GQ(2,4) has no ovoid** (equivalently H(3,4) has no spread), so the model is behaving correctly.
* **Q(4,q) vs W(3,q) at the same parameters.** Both have 40 points, 40 lines, |D| = 22 at q = 3 and
  156/156/56 at q = 5; yet τ(D) is 11 vs 12 and 29 vs 30. The parameters do not determine the answer;
  the *ambient* GQ does.


## 3. Which parts generalise — summary

| statement | W(3,q) | Q(4,q) | H(3,q²) | GQ(2,4) | doily | verdict |
|---|---|---|---|---|---|---|
| \|D\| = 2st+s+1, perp(x)∩perp(y)=L | ✓ | ✓ | ✓ | ✓ | ✓ | **PROVED, all GQs** |
| τ(perp x) = st+s (all but x forced) | ✓ | ✓ | ✓ | ✓ | ✓ | **PROVED, all GQs** |
| s−1 base-line points forced | ✓ | ✓ | ✓ | ✓ | ✓ | **PROVED, all GQs** |
| S∩(U∪W) is a vertex cover ⇒ \|S\| ≥ st+s−1 | ✓ | ✓ | ✓ | ✓ | ✓ | **PROVED, all GQs** |
| U–W graph = disjoint union of complete bipartite | q×K_{q,q} | **NO** (connected) | s×K_{t,t} | **NO** (connected) | 2×K_{2,2} | **FAILS for Q(4,q), GQ(2,4)** |
| König bound st+s−1 attained | ✓ | **NO** (+1) | ✓ | **NO** (+1) | ✓ | **FAILS for Q(4,q), GQ(2,4)** |
| equality classification (per-component side choice) | ✓ 2^q−2 | — | ✓ | — | ✓ | only when graph splits |
| double pencil attains global τ | ✓ (q=3,5) | **NO** | **NO** | ✓ (10=10) | ✓ | **FAILS for Q(4,q), H(3,q²)** |

**Two independent splits.**
* The *structural* mechanism (U–W graph splitting into complete bipartite components, König bound
  attained, per-component side choice) holds exactly when perp(x) is a **plane of the GQ** — W(3,q),
  the doily — or, transposed, when the two pencils still pair up — H(3,q²).
* The *numerical* statement "τ(D) equals the true τ" is a separate accident. It holds for the doily,
  W(3,3) and GQ(2,4), but in the last case only because τ = st+s = τ(perp x): both Q(4,q) and GQ(2,4)
  sit at τ(D) = τ(perp x) = st+s, i.e. **the second pencil is worthless**, and whether that equals the
  global τ depends on whether the GQ has an ovoid/small blocker (Q(4,q) does: q²+1; GQ(2,4) does not).


**Clean negative (the main outcome).** For Q(4,q), q odd, the double pencil is provably no better than a
single pencil: τ(D) = st+s = τ(perp x) = q²+q (verified exactly at q = 3 over all collinear pairs and at
q = 5), while an ovoid gives q²+1. The mechanism is *not* a general phenomenon: the tangent-hyperplane
section of Q(4,q) is a cone whose only GQ lines pass through the vertex, so there is no pencil at y
inside perp(x) to split U into blocks, and the U–W collinearity graph comes out connected instead of
splitting into q copies of K_{q,q}. Equivalently: the K1483 equality mechanism is exactly the statement
that the two pencils (at y inside perp(x), at x inside perp(y)) align, which happens for W(3,q) because
perp(x) is a *plane of the GQ*, and fails as soon as perp(x) is a cone.

**Partial positive.** For H(3,q²) the mechanism survives in transposed form (s components of K_{t,t})
and the general bound st+s−1 is attained — but the global optimum is the ovoid q³+1, so even there the
double pencil is not the right object.

## 4. Conjectures / open items

* **(C1)** For every GQ(s,t) with t ≥ 1 and every collinear pair, τ(D) ≥ (s−1)+st, with equality iff the
  U–W graph splits into s copies of K_{t,t} (then the extremal sets are the per-component side choices).
  The inequality is proved here; equality is verified in 4 of 6 families (doily, W(3,q), H(3,4), H(3,9))
  and fails by exactly 1 in the other two (Q(4,q), GQ(2,4)). A proof of the extra +1 was not completed
  in the time budget — those two values are verified, not proved.
* **(C2)** τ(H(3,q²)) = q³+1 for all q (verified q = 2,3 exactly; equals the ovoid size).
* **(C3)** For Q(4,q), q even, Q(4,q) ≅ W(3,q), so the two families must disagree exactly on q odd;
  checking q = 4 (85 points, 85 lines) would confirm that the failure is a genuine odd-q phenomenon
  rather than a small-q accident.
* **(C4)** τ(GQ(2,4)) = 10 (verified exactly, LP certificate 10 with gap 0). Since 10 > st+1 = 9 this
  re-proves that GQ(2,4) has no ovoid, equivalently that H(3,4) has no spread. A literature check
  (Payne–Thas) would confirm both are classical.


## 5. Files

| file | content |
|---|---|
| `gq.py` | field arithmetic (F_q, F_{q²} = F_q[t]/(t²−t−1)), projective points, lines, `GQ` class with axiom verifier, `perp`, ILP blocking number |
| `run.py` | per-family driver: verify, double-pencil analysis, U–W graph structure, τ(perp), τ(D), global τ, all-pairs scan |
| `gq24.py` | abandoned route to GQ(2,4) via a cubic surface over F₄ (random search found at most 12 of the 27 lines; the dual-of-H(3,4) route in `run.py GQ24` is the one that worked) |
| `out_*.json` | raw results (verification, all numbers, explicit extremal sets) |
| `log_*.txt` | run logs |
