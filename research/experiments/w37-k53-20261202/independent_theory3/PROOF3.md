# The `q²+q−1` conjecture for odd `q`: why counting cannot prove it

Independent theory note #3, experiment `w37-k53-20261202`, round of 2026-12-02.
Companion to `../independent_theory/PROOF.md` (**R1**) and
`../independent_theory2/PROOF2.md` (**R2**), and to
`research/knowledge/items/K1483, K1510, K1511, K1515`.

Labels: **PROVED** = proof below; **VERIFIED** = exact finite computation in this
directory (script `ghost.py`, output `ghost.json`); **FAILED** = the approach is
refuted, with the reason.

Notation: `W(3,q)` = GQ(q,q); `v = q³+q²+q+1` points, `(q+1)(q²+1)` lines,
`q+1` points on a line, `q+1` lines through a point; `⊥` is the symplectic
polarity, `perp(x) = {y : B(x,y)=0}` (a plane of `q²+q+1` points);
`C` is a **blocking set** (meets every line), `K = |C|`, `k_L = |C∩L|`,
`j_L = k_L − 1 ≥ 0`, `X = Σ_L j_L`, `E = Σ_L C(k_L,2)`,
`e_p = Σ_{L∋p} j_L`, `T = Σ_p C(e_p,2)`;
`m := K − q² − 1`, so `K = q²+1+m`; **`m₀ := q−2`**, the extremal value
(`K = q²+q−1`, the double-pencil value of K1483).

---

## 0. Results at a glance

| # | claim | status |
|---|---|---|
| 1 | **Index correction.** `K = q²+1+m` gives `X = m(q+1)` exactly. The double-pencil value `q²+q−1` is **`m = q−2`**, so the conjecture "`τ = q²+q−1`" is exactly the statement **"no blocking set with `m ≤ q−3`"**. The range `m ≤ q−2` used in the task list would give `τ ≥ q²+q`, which is false by the K1483 construction. | **PROVED** |
| 2 | **Exact excess-design form.** Blocking + cap (`R2` Thm 1) ⟺ `0 ≤ j_L ≤ m`, `Σ_L j_L = m(q+1)`, `Σ_{L∈Σ} j_L = m` for **every** spread. Closed-form window `X ≤ E ≤ (m+1)X/2`; `E = X ⟺` all `k_L ≤ 2`; `E = (m+1)X/2 ⟺` all `j_L ∈ {0,m}`. Also `e_p ≤ m(q+1)` for every point. | **PROVED** + **VERIFIED** |
| 3 | **Ghost theorem.** The weights `j_L = m` on the `q+1` lines through a fixed point `p`, `0` elsewhere, satisfy (c), (d) **and the K1511 moment identity exactly, identically in `q` and `m`** (symbolic check). The ghost has the maximal `E` and the maximal point degree. | **PROVED** + **VERIFIED** |
| 4 | **Obstruction (decisive).** At `m = 0` the ghost is the ovoid, and the whole constraint system of item 2 is *satisfiable* at `m=0` (and is satisfied by a **real ovoid at even `q`**). The target's `m=0` instance is exactly "`W(3,q)` has no ovoid for odd `q`" — true for odd `q`, false for even `q` — while the constraint data at `m=0` is **identical for both parities**. Hence **no argument from these constraints can prove the target**: any such argument would also refute the ovoids that exist at even `q`. | **PROVED** |
| 5 | **The ghost is not artificial.** At `q=3`, `m=1=q−2`, the ghost is *realised* by the actual extremal 11-point set (verified: `4` concurrent `2`-lines, `E = X = 4`, the upper end). So the ghost is the exact linear shadow of the true extremum; it keeps existing for `m ≤ q−3` and every odd `q`, where the true extremum does not. | **VERIFIED** |
| 6 | `τ(W(3,q)) ≥ q²+q−1` for odd `q` is **NOT proved here**. What is proved is that it cannot be proved from the cap bound, the spread-partition, and the moment identity. | honest |

---

## 1. Index correction (**PROVED**)

**Lemma 1.** Let `C` be blocking, `K = q²+1+m`, `j_L = k_L−1 ≥ 0`. Then
(i) `Σ_L j_L = (q+1)m`, i.e. **`X = m(q+1)`**;
(ii) `k_L ≤ m+1` for every line (R2 Thm 1);
(iii) for every spread `Σ`, `Σ_{L∈Σ} j_L = m`, so **the excess multiset `{j_L}` is a partition of `m` on every spread**.

*Proof.* `Σ_L k_L = (q+1)K` (each point on `q+1` lines) and the number of lines is `(q+1)(q²+1)`, so `X = (q+1)K − (q+1)(q²+1) = (q+1)(K − q² − 1) = (q+1)m`. (ii) is R2 Thm 1 (`k_L ≤ K − q²`). (iii) a spread partitions the `v` points into `q²+1` lines, so `Σ_{L∈Σ} k_L = K`, and `Σ_{L∈Σ} j_L = K − (q²+1) = m`. ∎

**Corollary.** `τ(W(3,q)) = q²+q−1` ⟺ no blocking set with `m ≤ q−3`.
Indeed `q²+q−1 = q²+1+(q−2)`, so `m₀ = q−2` is attained by K1483, and the
conjecture is that `m₀` is minimal. The task list's range "`m ≤ q−2`" is one too
large: it would assert `τ ≥ q²+q`, contradicting K1483 for every `q`.

---

## 2. The excess design, in closed form (**PROVED**)

**Theorem 2.** Let `C` be blocking with `K = q²+1+m`. Then

```
(a)  0 ≤ j_L ≤ m                        for all lines L
(b)  Σ_L j_L = m(q+1)
(c)  Σ_{L∈Σ} j_L = m                    for every spread Σ
(d)  e_p = Σ_{L∋p} j_L,   0 ≤ e_p ≤ m(q+1),   Σ_p e_p = m(q+1)²
(e)  Σ_{p∈C} e_p = 2E,    Σ_{p∉C} e_p = m(q+1)² − 2E ≥ m(q+1)(q−m)
(f)  E − X = Σ_L j_L(j_L−1)/2 ≥ 0,  so  X ≤ E ≤ (m+1)X/2
(g)  E = X  ⟺  k_L ≤ 2 for every line
(h)  E = (m+1)X/2  ⟺  j_L ∈ {0,m} for every line
     (equivalently: exactly q+1 lines carry j = m, and they partition the excess)
```

*Proof.* (a),(b),(c) are Lemma 1. (d) `e_p ≤ (q+1)m` because there are `q+1` lines through `p` and each has `j ≤ m`; `Σ_p e_p = Σ_L (q+1) j_L = (q+1)m(q+1)`. (e) `e_p = |C∩perp(p)| − 1` for `p ∈ C` and `= |C∩perp(p)| − (q+1)` for `p ∉ C` (R2 §3.3), so `Σ_{p∈C} e_p` counts `(x,y) ∈ C²` with `x ~ y` twice, i.e. `2E`; hence `Σ_{p∉C} e_p = m(q+1)² − 2E ≥ m(q+1)² − (m+1)m(q+1) = m(q+1)(q−m)`, using (d) and (f). (f) `C(k_L,2) = j_L + j_L(j_L−1)/2`; the last term is `≥0` because `j_L ∈ {0,…,m}`. (g),(h) that term vanishes iff `j_L ∈ {0,1}`, resp. equals its maximum `(m−1)j_L/2` iff `j_L ∈ {0,m}`; in the second case `Σ j_L = m(q+1)` forces exactly `q+1` lines with `j_L = m`. ∎

Items (f)–(h) are the closed-form version of K1515's numerical interval
`24 ≤ E ≤ 48` at `q=7, K=53` (`m=3`): indeed `X = 24` and
`(m+1)X/2 = 48`. **VERIFIED** (`ghost.py`, `T2_*`): the identity
`E − X = Σ j(j−1)/2` on 360 random point sets at `q=3,5,7`; the window on
600 random weight vectors `j ∈ [0,m]^lines` for `q = 2,3,5,7` with no violation;
and on the three extremal double-pencil sets built from K1483's coordinates:

| `q` | `|C|` | `m` | `X` | `E` | window | histogram |
|---:|---:|---:|---:|---:|---|---|
| 3 | 11 | 1 | 4 | 4 | `[4,4]` | `{1:36, 2:4}` |
| 5 | 29 | 3 | 18 | 26 | `[18,36]` | `{1:145, 2:5, 3:5, 4:1}` |
| 7 | 55 | 5 | 40 | 78 | `[40,120]` | `{1:385, 3:7, 4:7, 6:1}` |

(The `q=3` set sits at the **lower** end `E = X` — all lines are `1` or `2`. The
`q=5,7` sets sit strictly inside. Neither sits at the upper end, which is what
the ghost attains; see §3.)

---

## 3. The ghost theorem (**PROVED**)

Fix a point `p`. Put

```
j_L = m  if p ∈ L ,        j_L = 0  otherwise .
```

**Theorem 3 (ghost).** For every `q ≥ 2` and every integer `m ≥ 0` the weight
vector `j` above satisfies (a),(b),(c) of Theorem 2 for `K = q²+1+m`, has point
degrees

```
e_p = m(q+1),    e_u = m  for the q(q+1) points u ∈ perp(p) ∖ {p},    e_u = 0 otherwise,
```

attains the upper end of (f), and satisfies the K1511 moment identity

```
T = (q+1)C(K,2) − C(q+1,2)(v−K) − (q+1)²X + 2qE
```

**exactly** (an identity of polynomials in `q` and `m`).

*Proof.*
1. *(c) holds.* The `q+1` lines through `p` are pairwise meeting only in `p` and cover `perp(p)` exactly — **VERIFIED** on the board at `q = 3,5,7` (`pencil_partition_ok`). A spread partitions all points into lines, so exactly **one** of its lines passes through `p`; hence `Σ_{L∈Σ} j_L = m`. In particular (b) follows by summing over a spread family: `Σ_L j_L = (q+1)m`.
2. *(a) holds* since `m ≥ 0`; `j_L ∈ {0,m}` so *(h)* gives `E = (m+1)X/2 = (q+1)m(m+1)/2`.
3. *degrees.* `e_p = Σ_{L∋p} j_L = (q+1)m`. If `u ∈ perp(p) ∖ {p}`, exactly one line through `u` passes through `p` (`pu`), and it carries weight `m`; the other `q` lines through `u` miss `p`, so `e_u = m`. If `u ∉ perp(p)`, no line through `u` meets `p` (a line meeting `p` lies in `perp(p)`), so `e_u = 0`. Hence `T = C(m(q+1),2) + q(q+1)C(m,2)`, and the degree counts sum to `1 + q(q+1) + rest = v`.
4. *moment identity.* Substituting `K = q²+1+m`, `X = m(q+1)`, `E = (q+1)m(m+1)/2`, `T = C(m(q+1),2) + q(q+1)C(m,2)` the difference of the two sides is **identically zero**: computed symbolically with `sympy` (`sp.factor(sp.simplify(T − rhs)) = 0`, exact rational arithmetic in `q,m`), and checked numerically for all `q ∈ [2,13]`, `m ∈ [0,11]` (`ghost.py`, `T3_ghost_algebra`), and **on the board** for `q = 3,5,7`, `m = 0…q+1` (`T3_ghost_board`: both sides recomputed from the incidence structure of `W(3,q)`, all equal). ∎

| `q` | `m` | `X` | `E` | `T` (board) | `rhs` | identity |
|---:|---:|---:|---:|---:|---:|---|
| 5 | 2 | 12 | 18 | 96 | 96 | ✓ |
| 7 | 3 | 24 | 48 | 444 | 444 | ✓ |
| 7 | 4 | 32 | 80 | 832 | 832 | ✓ |

**Consequence 3.4.** *No linear combination of the cap bound `k_L ≤ m+1`, the
spread partition (c), and the moment identity can contradict any `m` — in
particular none can exclude `m ≤ q−3`.* The ghost is a certificate of
satisfiability for every `m` and every `q`.

**The task's own test case, explicitly.** At `q = 5`, `m = 2` (`K = 28 = q²+q−2`,
the value *K1484 proves impossible by exhaustive search*) the ghost supplies a
complete solution of every counting constraint: `X = 12`, `E = 18 = (m+1)X/2`,
`T = 96`, degrees `{0:125, 2:30, 12:1}`, moment identity `96 = 96`
(`T3_ghost_board`, `q=5`, `m=2`). So the counting constraints are **provably
unable** to see the impossibility at `K=28`; the exhaustive search is not
replaceable by this route.

**Consequence 3.5 (the ghost is extremal everywhere).** The ghost maximises
`E` (item (f), upper end) *and* the point degree (`e_p = m(q+1)`, the maximum
allowed by (d)). So it also kills any argument that tries to use an
*equality/near-equality* analysis of the moment inequalities: at the extremum
of every known inequality the ghost is exactly there.

---

## 4. The obstruction (**PROVED**): parity is invisible

The decisive instance is `m = 0`, i.e. `K = q²+1`.

**Theorem 4.** The constraint system of Theorem 2 at `m = 0` is
(i) *identical for every `q`* — namely `j_L = 0` for all `L`, `X = E = T = 0`, and the K1511 identity reads `0 = 0` — and
(ii) *satisfiable*, indeed **satisfied by an actual blocking set whenever `q` is even** (an ovoid), while (iii) for odd `q` **no** blocking set of size `q²+1` exists (Thas: `W(3,q)` has an ovoid iff `q` is even).

*Proof.* (i) At `m=0`, Lemma 1(a)+(c) force `j_L = 0` on every line; then `E = X = 0` and `T = Σ_p C(e_p,2) = 0`; the identity is `0 = 0` for every `q`. (ii) An ovoid meets every line exactly once, so `k_L = 1`, `j = 0`, `E = X = T = 0`; at `q = 2` such a set was found and checked (`T4_ovoid`: 5 points, blocking, `k ≡ 1`, `E = X = T = 0`, identity `0 = 0`). (iii) classical (Thas); it is the `m=0` case of the target itself. ∎

**Corollary 4.1 (why counting cannot work).** Suppose an argument `A` proved
"no blocking set with `K = q²+1`" for odd `q` using only the constraints of
Theorem 2 (cap, spread partition, moment identity — the complete list of
counting constraints available, R2 §3.3 and §6). By Theorem 4(i) the hypotheses
of `A` are literally the same for even `q`, so `A` would also prove "no ovoid of
`W(3,q)`" for even `q` — which is **false** (`q=2,4,…` have ovoids). Hence `A`
cannot exist. Since `m = 0` is a special case of the target (`m ≤ q−3`), **no
proof of the target can consist of these counting constraints**; a proof must
use an ingredient that distinguishes odd from even `q`.

This is not a claim that the conjecture is unprovable — it is a proof that the
*counting programme* (the one this task proposes, and the one R2 §7 item 5
already pointed at) is closed. The known proof of the `m=0` instance is not
counting: `W(3,q)` is self-polar iff `q` is even, and the ovoid non-existence
for odd `q` is an algebraic (polarity / quadratic-form) statement.

**Corollary 4.2 (the ghost is the sharp linear shadow).** At `q=3`, `m=1=q−2`,
the ghost is **realised** by the extremal 11-point double-pencil set: its four
`2`-lines are concurrent in one point `p` (`p` = id 1), `E = X = 4` is the upper
end, and `e_p = m(q+1) = 4` (`T2_extremal_sets`, `is_ghost: true`). So at `q=3`
the relaxation is *tight* and the ghost *is* the truth. At `q = 5,7` the
double-pencil extremal sets are **not** ghosts (they have a single maximal line,
`E` strictly inside the window), yet the ghost goes on being feasible for every
`m` — including `m ≤ q−3`, where nothing is realised.

**Corollary 4.3 (what is missing is exactly ST).** By Corollary 4.1 the gap is
not an inequality but *realisability*: which weight vectors `j` arise as
`j_L = |C∩L|−1`. Equivalently K1510's structure theorem ST ("every blocking set
with `≤ q²+q−2` points lies in a double plane"), which K1510 proves is
*equivalent* to `τ = q²+q−1` and *false* for even `q ≥ 4`. Corollary 4.1
explains that failure: the ghost is the even-`q` phenomenon in disguise.

---

## 5. Answer to the task's specific ideas

1. **"Show that for `m ≤ q−2` some counting contradiction follows."** The range is wrong by one (§1) and no such contradiction exists: Theorem 3 gives an exact certificate of satisfiability for every `m`, for every `q`. **FAILED**, with proof, not with a failure to find one.
2. **"Then `τ ≥ q²+q−1` for all odd `q`."** Not reachable this way (Corollary 4.1). **FAILED.**
3. **"Excess design: `Σ (k_L−1) = m(q+1)`, `k_L ≤ m+1`, moment identity forces `E` up."** All of these are now in closed form (Theorem 2) and jointly satisfied by the ghost at *both* extreme ends of the `E`-window. **FAILED.**
4. **A clean statement of why counting cannot work.** §4, Corollary 4.1. This is the deliverable that replaces the conjecture.

---

## 6. Honest status

1. **`τ(W(3,q)) = q²+q−1` for odd `q` is not proved here**, and `τ(W(3,7)) ≥ 54` is not proved here.
2. **New and rigorous:** the index correction (§1: `m₀ = q−2`, target `m ≤ q−3`); the closed-form excess design with the exact `E`-window and both equality cases (§2, generalising K1515's `24 ≤ E ≤ 48`); the **ghost theorem** (§3) with its exact degree distribution and symbolic moment identity; the **parity obstruction** (§4) which *proves* that no counting argument of this family can decide the conjecture, using the fact that the `m=0` instance is the classical ovoid problem, whose answer differs between parities while the counting data does not.
3. **Consistency with earlier rounds:** R2 §3.3 proved the first-moment spread count is a tautology; the ghost explains *what the tautology is* (a non-realizable extremal weight vector). R2 §6.3 observed the spread ILP is feasible at `K=53,54`; Theorem 3 gives the closed-form witness for *all* `K`, and Corollary 4.1 says this is unavoidable.
4. **What a proof must contain:** a parity-sensitive algebraic ingredient (polarity / quadratic form / self-polarity of the GQ), i.e. an argument that does not factor through `(K, X, E, T)` and the spread partition. Any candidate should be tested first against `m = 0` (must reproduce Thas' theorem) and against `q=3, K=10` (must exclude a 10-point blocking set, which the counting constraints conspicuously allow).

---

## 7. Files

| file | content |
|---|---|
| `gq.py` | `W(3,q)` model, copied verbatim from `../independent_theory2/gq.py` (same point order) |
| `ghost.py` | T1–T5: moment identity on random sets, `E`-window algebra, extremal double-pencil sets built from K1483's coordinates, the ghost on the board, the ghost's closed forms, the `q=2` ovoid |
| `ghost.json` | machine-readable output; every `flags` entry is `true` |

Reproduce with

```sh
cd research/experiments/w37-k53-20261202/independent_theory3
python ghost.py       # writes ghost.json
```

(The symbolic step is a one-liner, reproduced in §3: `sp.factor(sp.simplify(T − rhs))` with `T` and `rhs` as in Theorem 3; it returns `0`.)
