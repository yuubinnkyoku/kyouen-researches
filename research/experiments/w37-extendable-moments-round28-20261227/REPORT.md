# Round 28 — extendable partial-spread moments (task-133), independent check

Scratch only; no tracked edits. Exact finite-field script: `certificate.py`; machine output: `certificate.json`.

## 1. Verdict

* **The unqualified statement “every extendable partial spread/trade side has size divisible by 7” is FALSE.** The tracked spread-pack witness **index 231 (0-based; 232 if 1-based)** is
  `base24 ∪ extra26`, where
  `base24 = [1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]`,
  `extra26 = [12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]`.
  It is a valid 50-line spread, `base24` is a partial spread (192 distinct points) and `7 ∤ 24`.
  **But `base24` is only a partial spread, not a trade side.** It is the spread-completion positive control; there is no incidence-matching partner asserted for it. Hence this is not a counterexample to the restricted trade theorem below.
* **Restricted theorem (valid, high confidence, paper proof + exact finite audit):** let `S0` be the standard Desarguesian spread in `W(3,7)` (the graphs `y=t x`, `t∈F49`, together with the vertical line). Let `R⊂S0`, `|R|=a`, and choose `L0,L∞∈S0\R`. Let `A` be a partial spread of `a` isotropic lines, disjoint from `R`, with the same point-incidence vector as `R`. Then **`7 | a`**.
  Moreover the proof gives stronger necessary conditions: with `n_s = #{i : b_i=s}` for the unique (up to harmless choices of `L0,L∞` and coordinates) graph representations `L_{a_i,b_i}(x)=a_i x+b_i x^7`, one has
  `n_0=0`, `n_s≡0 (mod 7)` for every `s∈F7^*`, and the intermediate moment identities below.
  Consequently **no such trade exists for `a=25,26,27,29,30,31,32,33,34,36,…`** inside `S0`. `a=28` is not settled; it reduces to `C(9,5)=126` possible `b`-histograms before the further moment/geometry constraints.
* Scope warning: this is a theorem about **trades with `R⊂S0`**, not about arbitrary partial spreads in arbitrary spreads. The tracked explicit `a=24` trade sides are not contained in **any** of the 1176 tracked spreads (certificate below), so they do not meet the hypothesis and do not refute it. We did **not** prove the analogous statement for every other orbit/type of spread, nor a global “all trades/extensions have `7|a`” statement.

## 2. Exact model and counts (independently computed)

`F49 = F7[w]/(w^2-3)`, `3` nonsquare mod 7; Frobenius is `(x0,x1)^7=(x0,-x1)` and `Tr(r+ws)=2r`.
The norm-one subgroup `μ8={u:u^8=1}` has 8 elements
`[(0,3),(0,4),(1,0),(2,1),(2,6),(5,1),(5,6),(6,0)] = {x^6:x∈F49^*}`.
On `V=F49²` use `β((x,y),(x',y'))=Tr(xy'-x'y)`. It is alternating, nondegenerate and `F7`-bilinear; in the tracked `wplane` coordinates the symplectic similitude is `T(x,y)=((2x0,6x1),(y0,y1))`.

For two fixed skew isotropic lines `L0={y=0}`, `L∞={x=0}`, a line skew to both is a graph `y=φ(x)` with `φ` an invertible `F7`-linear self-adjoint map. The self-adjoint maps are exactly
`φ_{a,b}(x)=a x+b x^7`, `a∈F49`, `b∈F7` (343 maps, including the zero map whose graph is `L0`).
Independently checked by exact matrix determinants over F7:

* total maps `343`;
* nonsingular `294 = 48` (`b=0,a≠0`) `+ 6·41` (`b≠0`);
* singular `49 =` zero map `+ 48` nonzero singular maps; nonsingular maps are exactly the `294` tracked lines skew to both `L0,L∞`;
* for `b≠0`, singular `⇔ a≠0 and -a/b∈μ8` (equivalently `a/b∈μ8`, since `-1∈μ8`); for `b=0`, singular `⇔ a=0`;
* `b=0` maps give exactly `S0\{L∞}` (the zero map gives `L0`; the 48 nonzero ones give `S0\{L0,L∞}`); the 48 nonzero singular maps are exactly the tracked lines meeting `L0` but not `L∞`;
* the standard `S0` found in the tracked pack is **index 8** (0-based), the same list as `pack["spreads"][8]`; the line census is `294` skew to both `+48` meeting `L0` only `+48` meeting `L∞` only `+8` meeting both `+2` the pair itself `=400`.

Tracked geometry has 400 points and 400 lines, confirmed by the script (lines hash in `certificate.json`).

## 3. Restricted theorem — detailed proof

Let `R={L_t : t∈T}⊂S0\{L0,L∞}`, `|T|=a`, and enumerate `A={N_i : i=1..a}`.
Since `a≤48` and `L0,L∞∉R`, the support of `R` avoids every point of `L0∪L∞`. Equal incidence therefore forces every `N_i` to avoid `L0∪L∞`; otherwise `N_i` would contribute a point on `L0` or `L∞` where `R` has incidence 0. Thus every `N_i` is the graph of an invertible self-adjoint map:
`N_i={(x,φ_i(x)):x∈F49}`, `φ_i=φ_{a_i,b_i}`, `b_i∈F7`,
and it has a unique meaning for every `x∈F49^*`.

For `x≠0`, the `R` points above `x` are exactly `(x,t x)` for `t∈T`, while the `A` points above `x` are `(x,φ_i(x))`. Because `A` is a partial spread, the `φ_i(x)` are distinct. Equal point incidence gives the multiset equality
```
{ φ_i(x) : i=1..a } = { t x : t∈T }        for every x∈F49^*.        (1)
```
Taking `j`-th power sums in (1), for every integer `j≥1`,
```
Σ_i φ_i(x)^j = x^j p_j(T),     p_j(T)=Σ_{t∈T}t^j.                    (2)
```
Now fix `1≤j≤6` and expand, using `b_i∈F7` and `φ_i(x)=a_i x+b_i x^7`:
```
Σ_i φ_i(x)^j = Σ_{k=0}^j C(j,k) (Σ_i a_i^{j-k} b_i^k) x^{j+6k}.      (3)
```
For `1≤j≤6`, the exponents `j+6k`, `0≤k≤j`, lie in `[1,42]` and are distinct (`6|k-k'|≤36<48`). Hence
```
Q_j(x) := Σ_i φ_i(x)^j - p_j(T)x^j
```
has degree `≤max(7j,j)≤42` and vanishes at all `48` nonzero elements of `F49` by (2). A nonzero polynomial of degree `≤42` over a field has at most `42` roots, so `Q_j≡0`. Comparing coefficients in (3) yields, for all `1≤k≤j≤6`,
```
C(j,k) Σ_i a_i^{j-k} b_i^k = 0,      and       Σ_i a_i^j = p_j(T) for 1≤j≤6.   (4)
```
Since `C(j,k)≠0 mod7` for `1≤k≤j≤6`, and in particular for `k=j`:
```
Σ_{i=1}^a b_i^j = 0   in F7,   j=1,2,3,4,5,6.                           (5)
```
(More generally (4) also gives `Σ_i a_i^{j-k}b_i^k=0` for `1≤k≤j≤6`, including the mixed moments beyond (5); these are extra constraints not needed for divisibility.)

Let `n_s = #{i : b_i=s}` for `s∈F7`. Then `Σ_s n_s=a`, and (5) reads
```
Σ_{s∈F7^*} n_s s^j = 0 in F7,     j=1..6.                             (6)
```
The `6×6` matrix `(s^j)_{1≤j≤6, s∈F7^*}` has determinant `(∏_{s≠0}s)·∏_{s<s'}(s'-s) ≠0` (it is `diag(s)` times a Vandermonde matrix), so (6) gives
```
n_s ≡ 0 (mod 7)   for all s≠0.
```
Since `a=Σ_{s∈F7}n_s`, this is equivalently
```
n_0 ≡ a (mod 7).
```
Finally, a line `N_i` with `b_i=0` is `y=a_i x`: if `a_i≠0` it is the `S0`-line `L_{a_i}`, and if `a_i=0` it is `L0`. In either case `N_i∈S0`. It cannot belong to `R` because the trade sides are disjoint. Every other line of `S0` is skew to every line of `R` (spread property), so a point of `N_i` has `A`-incidence `1` and `R`-incidence `0`, contradicting equal incidence. Therefore `n_0=0`. Since `n_0≡a(mod7)`, **`7 | a`**. ∎

### Why `n0=0` is a genuine-trade hypothesis, and what remains at `a=28`
If one drops disjointness or incidence equality, `n_0=0` can fail and the congruence `n_0≡a (mod7)` is all that remains. With the trade definition used here (`R∩A=∅`, equal incidence), `n0=0` is automatic for `R⊂S0`. For `a=28`, the necessary conditions give `n0=0` and `n_s=7m_s` with `m_s≥0`, `Σ_{s≠0}m_s=4`: exactly `C(4+6−1,6−1)=126` histograms. Substituting them into (4) gives further moment constraints (e.g. `Σ_i a_i^j=p_j(T)`, and the mixed equations), but **does not settle existence/nonexistence at `a=28`**; that needs additional argument or search. The claim “a28 reduced to 126 patterns” is correct only as a count of histograms satisfying the first moment conditions, not as a complete classification of trades.

## 4. Tracked-data audit (`certificate.json`)

* All 1176 spreads loaded from tracked `w37-spread-pack-round6-20261226/exactcover_all.json` (each 50 lines).
* Witness 231 validation: `base24` has 192 distinct points, `extra26` has 208, disjoint supports, union equals `spreads[231]` exactly (231 is the only tracked spread containing `base24`).
* Containment of explicit trade sides in all 1176 tracked spreads:
  - `a24_normalized_hint.json` `A`,`R` and `a24_second_trade.json` `A`,`R`: both partial spreads, containment lists `[]`.
  - `min_trade_cpsat_seeded.json` `A`,`R`: partial spreads, containment lists `[]`.
  - `a25_normalized_hint.json` `P`,`N`: partial spreads, containment lists `[]`.
  - `a28_trade.json` `A`,`R`: flagged `partial_spread:false` by this line-order check and containment `[]`; not used as evidence here.
  These agree with tracked spread-completion round28: the genuine explicit `a=24` trade sides have no spread completion. They are not examples of `R⊂S0`.
* No counterexample to the restricted theorem was found in tracked data; the general unqualified extension statement is refuted by witness231/base24 as a partial spread only.

## 5. Confidence / caveats

* Algebra and restricted theorem: **high confidence** (~95% as scoped); every step is elementary, finite-field counts and mapping to tracked geometry were executed exactly by `certificate.py`. No SAT/DRAT or computer search is used for the theorem itself; only standard finite-field facts (`F49^*` cyclic, root bound).
* Unqualified “extendable partial spread ⇒ 7|a”: **false** (witness231/base24).
* `a=28` existence: **not decided**.
* Other spread orbits / non-Desarguesian spreads and trades without an `S0`-contained side: **outside scope**. The tracked pack's all-1176 data and choice of the standard `S0` were used only for finite checks; do not read this report as proving all spreads regular or all extendable trades divisible by 7.
