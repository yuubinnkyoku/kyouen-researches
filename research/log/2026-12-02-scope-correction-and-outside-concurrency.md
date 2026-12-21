# 2026-12-02 (8) — スコープの訂正（Q(4,7) の 3-ovoid = W(3,7) の 3-cover）、p0 レバーの空振り、3-ovoid 探索の続報

前ラウンドでモーメント階層の退化を示した。今回は (a) 文献で**スコープの誤り**を発見して訂正、
(b) k=53 掃引に使えるはずだった対称性レバーが空振りだったことの確認、
(c) 3-ovoid の新しい構造ハンドル（outside concurrency）と W(3,9) への拡張、を行った。

## 1. 最重要: スコープの訂正（K1474 / K1519 / K1521 に追記）

**`Q(4,7)` には 3-ovoid が存在する**（BLP 2009, Example 5:
"For q = 7, let Q^- be a 3-dimensional elliptic quadric embedded in Q(4,7) ... The union of a
particular choice of orbits on points of this subgroup of lengths 6, 24, 24, 48, 48 is a 3-ovoid
of Q(4,7)."、Table 1 は q=7 で Known m = {1,3,4,5,7}）。

`W(3,q)` の m-ovoid は `Q(4,q)` の m-cover と双対なので、
**`W(3,7)` には published な 3-cover（150 本の直線が各点とちょうど 3 回交わる）が存在する**。

→ 我々の主張は必ず「`W(3,7)` の**点集合**としての 3-ovoid」に限定する。
「order 7 の GQ に 3-object が無い」「GQ(7,7) に 3-ovoid が無い」は**偽**。
これは以前の blocking set / cover の双対混同と同じ種類の罠で、文献で実際に踏みかけた。

その他:
- BLP Q9.1 の原文を確認（"Is there a 3-ovoid of W(3,q) for q an odd prime power greater than 5?"
  + "We conjecture that 3-ovoids of W(3,q) do not exist in larger characteristic."）。
  我々は**提示された未解決問題に答えようとしている**立場なので、必ず引用する。
- `W(3,5)` の 3-ovoid 8192 個（`2^13`、polarity-paired spreads から）は CCEM 2008 が既に報告。
  我々の 605,800,000 は「その族を含む完全列挙」として提示する。
- TGQ ↔ translation plane の対応（m-ovoid ↔ 平面の blocking set 等）は**文献に存在しない**。
  この路線は閉じている。
- 未読の重要文献: Bamberg–Kelly–Law–Penttila JCTA 114 (2007)（tight sets と m-ovoids、field reduction）、
  arXiv:2606.13836（2026、generalized ovoids と TGQ）。

## 2. k=53 掃引の「p0 ∈ C」レバーは空振り（K1513 追記）

- 点推移性（`Sp(4,7)` は 400 点に推移、位数 276,595,200、点安定化群 691,488）は正しいが、
  **86 個の軌道代表はすべて点 0 を extra として含む**ので `x_0 = 1` は全インスタンスで含意済み。
  明示的に足しても節が 1 個増えるだけで速度は変わらない（全 86 軌道で確認）。
- **健全性の注意**: extra 集合 `E` 固定の軌道分解ではモデル集合は `Stab(E) ∩ Stab(spread)` でしか
  不変でない。`q ∉ E` に unit clause `x_q = 1` を足すと **UNSAT は軌道の証明にならない**（SAT は本物）。
- 群の位数の訂正: `|Sp(4,7)| = 276,595,200`、`|PSp(4,7)| = 138,297,600`（q=5 の 9,360,000 を
  流用した記述は誤りだった）。

## 3. 3-ovoid: outside-concurrency ハンドル

- 証明: 3-ovoid `S` と `p ∈ S` に対し `S' = S∖{p}` は 149 点 3-safe で、**欠損 8 本は `p`（外側）で
  交わる**。逆に 149 点 3-safe の欠損 8 本が外側の 1 点 `p` で交われば `S'∪{p}` は 3-ovoid。
  このハンドルを q=5（3-ovoid が存在）で検証し、q=7 では `p` を固定した探索を実行。
- **結果: witness なし**（ヒューリスティック。排除ではない）。

## 4. その他

- W(3,9) の 3-ovoid 探索も witness なし（ヒューリスティック）。
- `n_j` の 2 次モーメントの `N` の定義（`N = |S| = m(q²+1)`）を K1520 に明記。
- 「(5,3),(9,5) で整数・(7,3) で非整数になる量が見つからない」は**恒真**（全て整数値多項式）と注記。

## 反省

- **双対の混同**を文献で発見できたのは大きい。`Q(4,q)` と `W(3,q)` は双対で、
  m-ovoid ↔ m-cover が入れ替わる。過去にも blocking set / cover で同じ罠を踏んでいる。
  **q=7 の 3-object と言うときは必ず「点集合か直線集合か」を明記する**規律が必要。
- 15 時間の中断があり、サブエージェントの一部は完走前に落ちた（audit104 と w39_m3 は未完）。
  中断をまたぐ依頼は、結果を小さなファイルに逐次書かせるべき。

## 次にやること

- BLP Q9.1（`W(3,7)` の点集合としての 3-ovoid）: 残るのは配置依存のデータ（`K₄`、`D`、`M M^T`）。
- `τ(W(3,7)) ∈ [53,55]`、`K(1) ∈ [33,43]` は依然未決。
- 未読文献（BKLP 2007、arXiv:2606.13836）の確認。
