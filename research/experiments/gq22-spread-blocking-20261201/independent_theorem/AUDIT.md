# AUDIT — K1298 parity characterisation of Kyouen Grundy values

**Target.** `research/knowledge/items/K1298-parity-graded-grundy.md`
(title: *parity-graded 共演ゲーム — Grundy 値が {0,1} に限ることは極大安全集合のパリティ一様と同値*,
`kind: proposition`, `status: proved`).

**Question.** State the theorem precisely, enumerate its hidden hypotheses, and stress-test
its **localised** form on the doily `GQ(2,2)` with `s = 2`. The doily is a *globally
parity-mixed* board (maximal sizes `6, 8, 9, 10`) whose full position poset is small enough to
enumerate exactly — so the local hypothesis can be checked at **every** position, which the
large mixed boards cited in K1298 (`PG(2,9) s=2`, `AG(2,5) s=2`) do not allow.

**Short answer.** The localised form survives: **3433** parity-uniform positions, **0**
failures; the complementary direction (**mixed ⇒ some upper position has Grundy ≥ 2**) also
survives with **0** failures. The theorem's own scope note is confirmed: **2592** mixed
positions have `Grundy(S) ≤ 1`, so the per-position converse is genuinely false.

> 要旨: K1298 の局所形は doily（GQ(2,2), s=2, 全 2^15 部分集合・安全局面 7945）で違反 0。
> ただし「極大」であって「最大」ではないこと、`p` はサイズではなくパリティであることが本質的で、
> 取り違えると 2346 件が反例になる。

---

## 1. The statement as it exists in the repo

### 1.1 Primary item — K1298 (quoted verbatim)

`research/knowledge/items/K1298-parity-graded-grundy.md`, lines 60–71:

> 有限な盤（点集合 `V` とブロック族）上の共演ゲーム（局面 = 各ブロックと高々 `s` 点で
> 交わる集合、手 = 1 点追加、通常プレイ）について、次は同値:
>
> - **(a)** すべての局面の Grundy 値が `0` か `1`。
> - **(b)** すべての極大安全集合のサイズのパリティが一様。
> - **(c)** 任意の局面 `S` について、`S` の極大拡大のサイズのパリティがすべて一様。
>
> さらに (b) が成り立ち、共通パリティを `p` とすると
>
> ```
> Grundy(S) = (p − |S|) mod 2,      misère 勝利 ⟺ (p − |S|) が偶数.
> ```

Same content in the frontmatter `evidence:` field (line 53), opening
`"定理: 次の 3 条件は同値。(a) すべての局面の Grundy 値が 0 か 1。(b) すべての極大安全集合の
サイズのパリティが一様。(c) 任意の局面 S について、S の極大拡大のサイズのパリティがすべて一様。
さらに (b) が成り立つとき共通パリティ p で Grundy(S)=(p−|S|) mod 2、misère は (p−|S|) が
偶数なら勝ち。…"`.

The item also carries the **localised corollary** (line 91–92) that is the real subject of
this audit:

> **系（局所形）**: 局面 `S` 以下の部分ゲームの Grundy 値がすべて `{0,1}` に限ることは、
> `S` の極大拡大のパリティが一様であることと同値（S を固定した残余ゲームに同じ帰納を適用する。
> 残余容量 s−|S∩B| は一様でないが、定理の証明は容量の一様性を使わない）。

and the scope warning that makes the localisation delicate (lines 94–98):

> **注意（S 自身の Grundy ではない）**: 系は「S の上（S を含む局面全体）」についての主張であり、
> `Grundy(S) ≤ 1` とは同値でない。小盤の探索では、S の極大拡大がパリティ混在でも
> `Grundy(S) ≤ 1` となる例が 20,539 個中 6,757 個あった…

plus (lines 161–165):

> - 仮定は「盤全体で極大サイズのパリティが一様」であり、サイズ一様ではない
>   （`AG(2,4)` s=2 は 4 と 6 の 2 種類）。
> - misère の公式は (b) の下でのみ成立する。

Declared `scope:` (line 52): *有限ハイパーグラフ盤（点集合 + ブロック族）上の共演ゲーム。
局面は各ブロックと高々 s 点で交わる点集合、手は 1 点追加、通常プレイ（打てない方が負ける）。
s は固定（s=2,3,4 など）。*

### 1.2 The "parity table" items — K1357, K1358

| item | path | content |
|---|---|---|
| K1357 | `research/knowledge/items/K1357-s3-maximal-parity-table.md` | `s=3` boards only: PG(2,3) `7 (234), 9 (13)` odd-uniform → `{0,1}`; PG(2,4) `7 (360), 9 (11,480)` odd-uniform → `{0,1}`; AG(2,4) `8 (120), 9 (1,120)` mixed → max 2; AG(2,5) and PG(2,5) `9,10,11` mixed → max 4 |
| K1358 | `research/knowledge/items/K1358-all-s-maximal-parity-table.md` | all `s=2..7` computed boards, 14 rows; "**パリティ一様な盤は最大 Grundy 1**（K1298 の十分条件）。**混在盤は最大 2 以上**（定理の必要性）。上限は盤依存（2, 3, 4）" |

K1357 line 50 asserts the per-position consequence for the two odd-uniform boards —
"局所系より `G=(k+1) mod 2`（全局面 2 値）" — i.e. `p = 1`, `G = (9 − k) mod 2`, which is
exactly the formula tested below. K1358 line 46 adds two caveats that belong in the ambiguity
list: "「一様 ⇒ 最大 1」は非退化盤での主張（自明盤は最大 0）" and "「混在 ⇒ 最大 2 以上」は
盤全体の主張（根についてではない）".

### 1.3 Relatives (for lineage, not re-audited)

- **K1058 §6** — the proven *same-size* version (`Grundy(S) = (T − |S|) mod 2` when every
  maximal safe set has size `T`). K1298 `generalizes` it.
- **K1293** — design boards where all maximal safe sets have one common size (`graded`), the
  special case K1298 cross-references as "本定理の特別な場合".
- **K1253** — inversive plane `M(q)` boards (`kind: computation`): K1298's relation cites them
  as the concrete case where maximal sizes mix in parity and `G ≥ 2` appears.

K1298 is `status: proved`; the finite computations cited in it (8,360 small boards,
PG(2,5) `s=3` with 7,906,892 positions) are stated as verification, not as the proof. This
audit is likewise a **finite verification of the localised corollary on one board**, not a proof.

---

## 2. Precise restatement

### 2.0 Setup

Let `V` be a finite point set and `𝓑 ⊆ 2^V` a block family; fix `s ∈ ℕ`. The **safe**
family is `𝓢 = {S ⊆ V : |S ∩ B| ≤ s for all B ∈ 𝓑}`. It is hereditary (`S ∈ 𝓢, T ⊆ S ⇒ T ∈ 𝓢`).
The Kyouen game on `𝓢`: position `S`, moves `S ↦ S ∪ {x}` with `x ∉ S` and `S ∪ {x} ∈ 𝓢`,
terminal positions = inclusion-maximal elements of `𝓢`; normal play (no move loses).
`G : 𝓢 → ℕ` is the ordinary Sprague–Grundy function, `G(S) = mex{ G(S ∪ {x}) }`, `G(S) = 0`
iff `S` maximal.

For `S ∈ 𝓢` write `E(S) = { |T| : T ∈ 𝓢, T ⊇ S, T maximal in 𝓢 }` (the set of sizes of
maximal safe supersets of `S`). `E(S) ≠ ∅` for every `S` because `V` is finite.

### 2.1 (a) Exact hypothesis

K1298 is an **equivalence**, so "(a) hypothesis" is best read as three equivalent conditions:

- **(a)** `G(S) ∈ {0,1}` for **every** `S ∈ 𝓢`;
- **(b)** `{ |M| mod 2 : M ∈ 𝓢 maximal }` is a singleton — *every maximal safe set of the
  whole board has the same parity*; equivalently `E(∅)` lies in one parity class;
- **(c)** for **every** `S ∈ 𝓢`, `E(S)` lies in one parity class.

`(a) ⇔ (b)` is the theorem proper. `(b) ⇒ (c)` is the substantive direction (the formula
argument of §2.3); `(c) ⇒ (b)` is `(c)` applied at `S = ∅` (quoted: "(c)⇒(b) は空盤で自明").

### 2.2 (b) Which Grundy values occur

Under `(a)/(b)/(c)`: **`G(S) ∈ {0,1}` for all `S`**, with `G(S) = 0` exactly when
`|S| ≡ p (mod 2)` and `1` otherwise; both values occur as soon as the board has one non-maximal
position and one maximal position of the appropriate parities. `G(∅) = p mod 2`.

If `(b)` fails, the theorem gives only `∃S : G(S) ≥ 2` (the negation of (a)); it gives **no
upper bound** — K1358 records ceilings 2, 3, 4 that are board-dependent.

### 2.3 (c) The formula and the meaning of `p`

`p` is **the common parity**, i.e. an element of `{0,1} ≅ ℤ/2`, defined by
`∀ maximal M : |M| ≡ p (mod 2)`. It is **not** the common maximal size, **not** the maximum
size, **not** `|V|`. Because only `(M − |S|) mod 2` is used, the statement is equivalent to

> for **every** `M ∈ E(S)`: `G(S) = (M − |S|) mod 2`,

which is well posed precisely because all `M ∈ E(S)` share the parity `p`. Replacing `p` by any
integer congruent to `p` modulo 2 — in particular by any `M ∈ E(S)` — changes nothing.

Proof of the formula (the argument K1298 gives for `(b) ⇒ (a)`, generalised): if every maximal
element above `S` has size `≡ p`, then for every `T ⊇ S` the same holds (a maximal safe superset
of `T ⊇ S` is a maximal safe superset of `S`), and by induction on the height of the upset of `S`
all children of `T` have Grundy `1 − ((p − |T|) mod 2)`; the mex of a singleton (or of `∅` at a
terminal, where `|T| ≡ p`) is `(p − |T|) mod 2`. ∎

Misère: with the convention "the player unable to move wins", every play from `S` has length
`≡ p − |S|`, so the player to move wins iff `p − |S|` is even. This is an **outcome** statement,
not a misère Grundy value, and it is claimed **only** under `(b)`.

### 2.4 (d) Extra hypotheses (explicit or implicit)

1. **`V` finite** ("有限な盤"). Needed so that `E(S) ≠ ∅` and the induction terminates.
2. **`𝓢` is hereditary (a down-set)** — otherwise "positions = safe sets" is not a simplicial
   complex and the move/terminal description is not the Kyouen game. The two proofs themselves
   only use finiteness of the position poset and "maximal = inclusion-maximal".
3. **Every position extends to a maximal one** — automatic in a finite poset; the theorem would
   need noetherianity on an infinite board.
4. **Normal play** for `(a)-(c)`; misère is a separate, `(b)`-conditional addendum.
5. **The empty set is automatically a position** (`|∅ ∩ B| = 0 ≤ s` for every block), so the base
   case of `(c) ⇒ (b)` is never in doubt. The genuine degenerate case is the opposite one: if
   every block has `≤ s` points the constraint is vacuous, `𝓢 = 2^V`, the only maximal set is `V`,
   `(b)` holds trivially and `G(S) = (|V| − |S|) mod 2`. No K1298 board is of this kind.
6. **`s` fixed**, but **no uniformity of the hypergraph is required**. Quoted: "残余容量
   s−|S∩B| は一様でないが、定理の証明は容量の一様性を使わない". So this is *not* a
   `t`-design / graded-board theorem; it applies to arbitrary hereditary families.
7. **No draws** — automatic (finite, strictly increasing positions).

---

## 3. Ambiguities and easy-to-miss hypotheses

Each item is either (i) a genuine gap between the prose and the formal claim, or (ii) a reading
that changes the truth value. The doily numbers are from §4.

1. **`p` is a parity, not a size.** The prose says "共通パリティを `p` とすると", and the word
   *parity* is load-bearing. Reading `p` as *the common maximal size* is vacuous whenever sizes
   differ, and reading it as *the maximum size* is simply false: on the doily that reading
   mispredicts **2346** of 7945 positions. `p ∈ {0,1}` only.

2. **"極大" (maximal) ≠ "最大" (maximum).** `(b)` and `E(S)` quantify **inclusion-maximal**
   safe sets. On the doily the maximal sizes are `{6, 8, 9, 10}` while the maximum safe size is
   `10`; the 10 maximal 6-sets are terminal but nowhere near maximum. Substituting
   "maximum-cardinality extensions" (always a singleton `E`) makes the hypothesis nearly
   automatic and the theorem false. K1358's column "極大サイズ" is the set of *maximal* sizes,
   not the maximum.

3. **Global `(b)` versus local `(c)`.** `(b)` is a statement about **all** maximal safe sets of
   the **whole board**. The 系 localises to the maximal extensions of a fixed `S`, and the
   theorem's equivalence only returns to `(b)` through `(c)` at `S = ∅`. Hence a board may fail
   `(b)` globally while a large locus of positions satisfies the local hypothesis — where the
   formula is nevertheless valid. This audit is exactly that situation (3433 uniform positions on
   a globally mixed board, 0 failures); conversely `E(∅)` mixed says nothing about `G(S)` for
   large `S`.

4. **The 系 quantifies over the *upset* of `S`, not over `G(S)`.** The wording "`S` 以下の部分
   ゲーム" is a trap for Japanese readers: in the containment order it means `{T : T ⊇ S}`
   ("`S` の上"), which K1298 disambiguates in the following 注意. It is explicitly **not**
   equivalent to `Grundy(S) ≤ 1`. Doily: **2592** of the 4512 mixed positions have `G(S) ≤ 1`
   (witness `S = {12,13,14,15,16,23}`, `E(S) = {8,9}`, `G(S) = 0`).

5. **Implication directions at a fixed `S`.** Four statements must be kept apart:
   - `E(S)` uniform ⇒ `G(S) = (p − |S|) mod 2` — **tested, 0 failures** (§4, L1);
   - `E(S)` uniform ⇒ `G(T) ∈ {0,1}` for all `T ⊇ S` — **0 failures** (L2);
   - `E(S)` mixed ⇒ `∃T ⊇ S : G(T) ≥ 2` — **0 failures** (L3);
   - `E(S)` mixed ⇒ `G(S) ≥ 2` — **FALSE**, 2592 counterexamples.

   The correct per-position form of the slogan "Grundy 2 以上の出現は…パリティ混在とちょうど同値"
   (K1298 line 102) is therefore the contrapositive `G(S) ≥ 2 ⇒ E(S) mixed`, which holds
   (it follows from L1 and is confirmed: all 1920 doily positions with `G ≥ 2` are mixed).

6. **Differing sizes with a shared parity are fine (the "7 and 9" case).** The hypothesis is
   parity-uniform, **not** size-uniform: AG(2,4) `s=2` has maximal sizes `4, 6`; PG(2,3) and
   PG(2,4) at `s=3` have `7, 9` (K1357); the doily supplies `{6,8}`, `{8,10}`, `{6,8,10}`
   locally. Nothing in the formula or the proof uses a common size — only that every terminal
   sits at parity distance `p − |S|` from `S`. What breaks the theorem is *mixing parities*,
   never *mixing sizes*.

7. **Finiteness / well-foundedness is a hypothesis, not decoration.** `E(S) ≠ ∅`,
   "every position extends to a maximal one", and the height induction all presuppose it.
   Every board in K1298 and the doily is finite; on an infinite board the game need not
   terminate and Sprague–Grundy values need not exist, so the statement would require an
   explicit noetherianity hypothesis instead.

8. **Heredity is part of the *definition* of the game.** The theorems never use more than
   finiteness plus "maximal = inclusion-maximal", but the object being discussed — "positions
   are the sets meeting each block in ≤ s points, moves add one point" — only is a Kyouen game
   because `𝓢` is subset-closed. Any generalisation (e.g. a matroid or an arbitrary antichain)
   is a different theorem.

9. **The hypothesis is `s`-relative, not a property of the geometry.** The safe family, and hence
   the maximal sets, depend on `s`; the same board can be uniform at one `s` and mixed at another.
   PG(2,4) is odd-uniform at `s=3` (maximal `7, 9`, K1357) but mixed at `s=4` (maximal
   `12, 13, 14, 16`, K1358). "This board is parity-graded" is therefore always shorthand for
   "at this `s`".

10. **Normal play versus misère.** `(a)-(c)` and the Grundy formula are normal-play. The misère
    clause is an outcome formula valid **only under `(b)`** ("misère の公式は (b) の下でのみ成立
    する"), and it is not a misère Grundy value. It also inherits the convention that the player
    unable to move **wins** (K1300).

11. **`mod 2` on a possibly negative argument.** `p − |S| ∈ {−|S|, 1−|S|}`, frequently negative;
    the intended value is the residue in `{0,1}`. A C implementation using truncating `%` will
    return `−1` for `(0 − 5) % 2`; Python's floor `%` is safe. (All checks below use the
    non-negative residue.)

12. **"すべての局面" is not restricted by reachability.** Every safe `S` is reachable from `∅`
    by adding its points, so no strength is lost — but a reader who takes "position" to mean
    "reachable in optimal play" would weaken `(a)` and break the equivalence.

13. **Degenerate boards.** K1358 already warns "「一様 ⇒ 最大 1」は非退化盤での主張（自明盤は
    最大 0）". For the empty point set `V = ∅` the only maximal safe set is `∅`, the maximal
    sizes are `{0}`, `(b)` holds, `G ≡ 0`, and "both values occur" fails. The formula itself
    remains correct (`G(∅) = 0 = p mod 2`).

14. **The theorem says nothing about *where* `G ≥ 2` occurs, nor about a ceiling.** K1358 shows
    ceilings 2/3/4 on mixed boards; the doily reaches `G = 3` (at 960 positions of size 6) while
    2592 mixed positions are `G ≤ 1`. Any use of "mixed ⇒ complex" as a per-position statement
    is an over-reading.

---

## 4. Doily verification (`GQ(2,2)`, `s = 2`)

### 4.1 Board and method

- Points: the 15 two-element subsets `{i,j} ⊂ {1..6}`.
- Lines: the 15 partitions of `{1..6}` into three pairs (1-factors of `K_6`), 3 points each.
- Verified: 15 points / 15 lines; every line has 3 points; every point is on 3 lines; any two
  points lie on at most one common line. Parameter `s = 2`, so `S` is safe iff no line is fully
  contained in `S`.
- `G` by memoised recursion over all `2^15` subsets (mex over safe one-point extensions);
  `E(S)` by DP over supersets; `max{G(T) : T ⊇ S}` by a second DP. Script:
  `verify_local_parity.py`, output `result.json`.

**Board is globally parity-mixed**: maximal safe sets have sizes `6 (10), 8 (60), 9 (15),
10 (6)` — parity classes `{0,1}` — so `(b)` fails and K1298 predicts `G ≥ 2` somewhere.
Indeed the spectrum is `{0, 1, 2, 3}`, with `G = 3` attained on 960 positions of size 6.

7945 safe sets of 32768 subsets; `G = 0` exactly on losing positions (checked against an
independent win/lose recursion: 3017 = 3017, 0 mismatches).

### 4.2 Per-size audit table

`E(S)` all even / all odd = **uniform-parity**; `E(S)` mixed = both parities occur.

| k | safe `S` | `E(S)` all even | `E(S)` all odd | `E(S)` mixed | **L1 failures** | L2 failures | L3 failures | mixed but `G(S) ≤ 1` | max-size reading failures |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 1 | **0** | 0 | 0 | 1 | 0 |
| 1 | 15 | 0 | 0 | 15 | **0** | 0 | 0 | 15 | 0 |
| 2 | 105 | 0 | 0 | 105 | **0** | 0 | 0 | 105 | 0 |
| 3 | 440 | 0 | 0 | 440 | **0** | 0 | 0 | 440 | 0 |
| 4 | 1185 | 60 | 0 | 1125 | **0** | 0 | 0 | 1125 | 150 |
| 5 | 2058 | 492 | 0 | 1566 | **0** | 0 | 0 | 846 | 936 |
| 6 | 2215 | 1015 | 180 | 1020 | **0** | 0 | 0 | 60 | 1020 |
| 7 | 1380 | 840 | 300 | 240 | **0** | 0 | 0 | 0 | 240 |
| 8 | 465 | 330 | 135 | 0 | **0** | 0 | 0 | 0 | 0 |
| 9 | 75 | 60 | 15 | 0 | **0** | 0 | 0 | 0 | 0 |
| 10 | 6 | 6 | 0 | 0 | **0** | 0 | 0 | 0 | 0 |
| ≥11 | 0 | 0 | 0 | 0 | **0** | 0 | 0 | 0 | 0 |
| **Σ** | **7945** | **2803** | **630** | **4512** | **0** | **0** | **0** | **2592** | **2346** |

- **Uniform-parity `S`: 3433** (2803 even + 630 odd). **Mixed: 4512.**
- **L1 failures: 0** over all 3433 uniform positions — for every such `S` and **every**
  `M ∈ E(S)`, `G(S) = (M − |S|) mod 2` (checked per-`M`, not just once per parity).
- **L2 failures: 0** — the whole upset above a uniform `S` is `{0,1}`-valued.
- **L3 failures: 0** — every mixed `S` has some `T ⊇ S` with `G(T) ≥ 2`.
- **L4: 2592** mixed positions with `G(S) ≤ 1`, i.e. the per-position converse fails, as K1298
  warns (its own count: 6,757 of 20,539).
- Right-most column: the **wrong** reading `p := max E(S)` mispredicts 2346 positions.

### 4.3 Same-parity, differing-size positions (the "7 and 9" question in doily form)

| `E(S)` | count |
|---|---:|
| `{6,8}` | 60 |
| `{6,8,10}` | 60 |
| `{8,10}` | 855 |

975 uniform-parity positions have **more than one** maximal size and all obey the formula.
Witnesses:

- `S = {12,15,23,24,34}` (points `{1,2},{1,5},{2,3},{2,4},{3,4}`), `|S| = 5`, `E(S) = {8,10}`,
  `G(S) = 1 = (8−5) mod 2 = (10−5) mod 2`.
- `S = {15,23,24,34}`, `|S| = 4`, `E(S) = {6,8,10}`, `G(S) = 0 = (6−4) mod 2`.
- Odd-parity counterpart: the 135 size-8 positions with `E(S) = {9}` have `G(S) = 1`
  (`p = 1`, `(9 − 8) mod 2`), and the 15 maximal size-9 positions have `G(S) = 0`.

Mixed-parity witnesses, for contrast:

- `S = {12,13,14,15,16,23}`, `E(S) = {8,9}`, `G(S) = 0` (the 注意 phenomenon: mixed extensions,
  yet the position itself is a P-position).
- `S = {12,13,14,15,23,24}`, `E(S) = {8,9,10}`, `G(S) = 3` (mixed and genuinely hard).

### 4.4 Grundy spectrum (for the record)

| k | G=0 | G=1 | G=2 | G=3 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 15 | 0 | 0 |
| 2 | 105 | 0 | 0 | 0 |
| 3 | 0 | 440 | 0 | 0 |
| 4 | 1185 | 0 | 0 | 0 |
| 5 | 0 | 1338 | 720 | 0 |
| 6 | 1075 | 180 | 0 | 960 |
| 7 | 300 | 840 | 240 | 0 |
| 8 | 330 | 135 | 0 | 0 |
| 9 | 15 | 60 | 0 | 0 |
| 10 | 6 | 0 | 0 | 0 |

This table and the per-size parity columns agree entry-for-entry with the separately produced
`../independent_s2/SUMMARY.md` (7945 safe sets; maximal `6:10, 8:60, 9:15, 10:6`; same
`M[k][g]` matrix), which is an implementation-level cross-check, not a second theorem.

---

## 5. Verdict

| claim | status |
|---|---|
| K1298 `(a) ⇔ (b) ⇔ (c)`, formula `Grundy(S) = (p−|S|) mod 2`, misère outcome | `status: proved` in K1298; **not** re-proved here |
| Localised sufficient direction: `E(S)` uniform ⇒ `G(S) = (M−|S|) mod 2` ∀`M ∈ E(S)` | **checked on the doily: 3433 uniform positions, 0 failures** |
| Localised version with `G(T) ∈ {0,1}` for all `T ⊇ S` | 0 failures |
| Localised necessary direction: `E(S)` mixed ⇒ some `T ⊇ S` has `G ≥ 2` | **0 failures** |
| Per-position converse `E(S)` mixed ⇒ `G(S) ≥ 2` | **false**, 2592 counterexamples (as K1298 states) |
| `p` = maximum size reading | **false**, 2346 counterexamples |
| Board-level `(b)` | fails on the doily (`{6,8,9,10}`), consistent with `G ∈ {0,1,2,3}` |

The theorem as stated is internally consistent. The two readings that most easily creep in are
the two the doily separates cleanly: replacing "maximal" by "maximum" (or equivalently reading
`p` as a maximum size) is refuted by **2346** positions, while reading the hypothesis as
*size*-uniform instead of *parity*-uniform merely understates the theorem — the **975**
uniform-parity positions with several maximal sizes (`{6,8}`, `{8,10}`, `{6,8,10}`) all satisfy
the formula, and the parity-uniform boards cited in K1298/K1357 (`4,6` and `7,9`) are exactly
that situation. The localised form — the only form available when the maximal sets above a
position cannot be enumerated board-wide — is verified on all 3433 positions where it applies,
with no counterexample, and its necessary direction is verified on all 4512 mixed positions.
The doily is a good stress case precisely because it is globally mixed: the theorem's global
hypothesis fails, yet the localised hypothesis holds on 43% of the position poset.

**Caveat (AGENTS.md).** This is a finite computation on one board. It corroborates the proof in
K1298; it does not replace it, and it does not extend the theorem to any board not enumerated here.

---

## 6. Files

| file | role |
|---|---|
| `research/experiments/gq22-spread-blocking-20261201/independent_theorem/verify_local_parity.py` | verifier: board from the definition, exact Grundy, `E(S)`, upsweep maxima, L1–L4 + consistency check |
| `research/experiments/gq22-spread-blocking-20261201/independent_theorem/result.json` | machine-readable certificate (board, per-size counts, `E(S)` profile, witnesses) |
| `research/experiments/gq22-spread-blocking-20261201/independent_theorem/inspect_examples.py` | read-only view: `E(S)` profile and named witness positions |
| `research/experiments/gq22-spread-blocking-20261201/independent_theorem/run.log` | captured stdout of the final verifier run |
| `research/experiments/gq22-spread-blocking-20261201/independent_theorem/AUDIT.md` | this note |

Reproduce: `python verify_local_parity.py` then `python inspect_examples.py`
(standard library only, no shared code with `../scripts/`, `../independent_s1/`, `../independent_s2/`).
