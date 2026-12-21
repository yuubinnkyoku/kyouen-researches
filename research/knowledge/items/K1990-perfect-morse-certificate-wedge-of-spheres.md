---
id: K1990
title: "完全な acyclic matching（discrete Morse）は homotopy type を証明する — doily の cap 複体 Δ は ∨₁₀S²、最大 cap 複体 M は ∨₁₀S¹"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- perfect Morse certificate for the cap complex
- the doily cap complex is a wedge of ten 2-spheres
- M of the doily is a wedge of ten circles, by a matching
relations:
- type: depends_on
  target: K1899
  note: M ≃ N ≃ K₆ という nerve lemma による別経路を与える（本項目の matching 証明とは独立）
- type: depends_on
  target: K1900
  note: Δ と M の Betti 数（4 盤）を照合対象として使う
- type: extends
  target: K1899
  note: ホモロジーの一致を homotopy type の証明へ強化する（次数シフトを wedge の本数として確定）
artifacts:
- path: research/experiments/cap-complex-morse-20261210/morse.py
  role: solver
  note: matching の構成（default facet・repair・augmentation）と acyclicity 判定、Euler/Morse ゲート
- path: research/experiments/cap-complex-morse-20261210/test_morse.py
  role: verifier
  note: 定義レベルの V-path 列挙を独立オラクルとする 31 テスト（手計算複体・保存済み証明の再検査を含む）
- path: research/experiments/cap-complex-morse-20261210/output/morse.json
  role: certificate
  note: doily の Δ（90 対）と M（80 対）の matching を全対 hex で収録。sha256 cb8d8787…
- path: research/experiments/cap-complex-morse-20261210/README.md
  role: proof
  note: 定理・系・構成法・結果表と限界
---

## 命題

有限単体複体 `K` の matching を、各面を高々一度だけ使う codimension 1 の対
`(σ, τ)`（`σ` は `τ` の facet）の集合とする。V-path を

    σ₁ < τ₁ > σ₂ < τ₂ > …

（各 `(σᵢ, τᵢ)` が matching の対）で定義し、閉 V-path が自明なものしかないとき
matching を **acyclic** と呼ぶ。どの対にも入らない面を **critical** と呼ぶ。

> **定理（Morse certificate; Forman の discrete Morse theory の標準結果）.** `K` が
> 次元 `i` に `cᵢ` 個の critical cell を持つ acyclic matching を持つなら、`K` は次元 `i`
> に `cᵢ` 個の cell を持つ CW 複体 `X` にホモトピー同値で、その cellular chain complex
> は Morse 複体に一致する。
>
> **系（wedge certificate）.** critical cell が正の次数を高々 1 個 `d` しか占めないなら
> `K ≃ ⋁_{c_d} S^d`（および `c₀` 個の離散点）。

系の根拠は cell の次元だけ: `X` は次数 0 と `d` にしか cell を持たないので、各 `d`-cell は
離散的な 0-skeleton に貼られ、接着写像は `d ≥ 2` で定値、`d = 1` では graph になる。
**微分が消えることは使っていない。**

実際それは足りない。`S²` に Hopf 写像で 4-cell を貼ると cellular 微分は 0 で Betti 数は
`(1, 0, 1, 0, 1)` だが `π₃(S²) = Z` なので `S² ∨ S⁴` ではない。matching の水準でも
反例がある: 三角形分割した torus は critical vector `(1, 2, 1)` が Betti vector に一致する
acyclic matching を持つが、`T²` は `S¹ ∨ S¹ ∨ S²` ではない（`π₁ = Z²`）。
「`c = β` だから wedge」は仮説なしには偽である。

したがって完全性 `cᵢ = βᵢ` は matching の**検査**であって証明の機構ではない
（matching がホモロジーの許す最小まで縮んだことを言う）。ここで使う `βᵢ` は `K1900` の
`F₂` Betti 数なので、`cᵢ = βᵢ` が強制するのは `F₂` 上の Morse 微分の消滅である。
doily では整係数ホモロジーも torsion-free で同じ階数を持つ。
`wedge_condition` が単一次数の判定を実装し、artifact が行ごとに記録する。

## 適用結果（doily, W(3,2), 15 点）

| 複体 | f-vector | 対の数 | critical vector | β | 判定 |
|---|---|---:|---|---|---|
| `Δ`（cap 複体） | 15, 60, 80, 30, 6 | 90 | **1, 0, 10, 0, 0** | 1, 0, 10, 0, 0 | 完全 |
| `M`（最大 cap が生成） | 15, 60, 60, 30, 6 | 80 | **1, 10, 0, 0, 0** | 1, 10, 0, 0, 0 | 完全 |

したがって

    Δ ≃ ∨₁₀ S²,        M ≃ ∨₁₀ S¹.

`K1900` は `β₂(Δ) = 10` までしか述べておらず、`Z¹⁰` は 2-sphere の wedge とも
homology 2-sphere とも両立する。本項目はその曖昧さを消す。`M` については
`K1899` の nerve lemma による `M ≃ N ≅ K₆ ≃ ∨₁₀S¹` と、matching による証明が
独立に一致する（nerve は matching の構成に一切使っていない）。M のこの主張自体は
`K1899` に既にあるので、本項目の新規性は証明の独立経路と Δ 側の wedge 決定にある。

## 証明の構成

1. **default facet**: coface `τ` を「`τ` から最大の頂点を除いた facet」と対にする。
   頂点のラベル付けに依存するため、この規則単独では acyclic にならない。
2. **repair**: V-path digraph に有向閉路がある限り、その上の対を 1 つ削除する。
   削除は critical 数を増やす方向にしか働かず、対の妥当性を壊さない。
3. **augmentation**: 未被覆の面の間で対を追加し、追加ごとに acyclicity を再検査する。

doily では Δ が削除 0 対、M が削除 1 対で acyclic になり、その後どちらも
`c = β` に到達した。証明は「対の集合」という有限対象で、`verify_certificate` が
face list だけから妥当性・acyclicity・critical 数・Euler 恒等式を再導出する。
両証明は artifact に全対収録してある。

## 検証

- `cᵢ ≥ βᵢ`（Morse 不等式）と `Σ(-1)ⁱcᵢ = Σ(-1)ⁱfᵢ`（Euler 恒等式）を構成時に assert。
- 独立オラクル: 定義に沿って V-path を閉路探索する別実装と、mask レベルの
  `acyclic` が 60 個のランダム matching で一致（`test_morse.py`）。
- 手計算複体（三角形の境界 = S¹、四面体の境界 = S²、円錐 = 一点、孤立 2 点）で
  critical vector が期待どおりになることを確認。
- 頂点のラベル替え（60 通り）でも、acyclic になったものは全て同じゲートを満たす。

## 限界

- 証明されているのは doily の 2 複体のみ。他 3 盤 6 複体は完全 matching が
  見つかっておらず、`K1991` に上界として記録した。
- repair/augmentation は探索であり最適性を主張しない。完全 matching が存在しない
  とは言えない。
- 本項目は集合としての cap については何も述べない。`K1899` が構成した複体の
  トポロジーを精密化しただけである。
