---
id: K1761
title: "PG(4,q) のどの平面も Q(4,q) と交わる（Witt index 2 の 5 次元空間に異方的 3 次元部分空間は無い）ので、超平面切断の ovoid は 2 つとも交わり、「互いに素な古典的 ovoid の和で Q(4,q) の全 m を作る」という pencil 構成は不可能である"
kind: proposition
status: proved
topics: [geometry, verification, provenance]
aliases:
- "no plane of PG(4,q) is disjoint from Q(4,q) for odd q"
- "a five-dimensional non-degenerate quadratic space of Witt index 2 has no anisotropic three-dimensional subspace"
- "any two hyperplane sections of Q(4,q) meet, so two classical ovoids of Q(4,q) are never disjoint"
- "the pencil of elliptic quadrics does not exist: it cannot produce the m-ovoids of Q(4,q)"
relations:
- type: related
  target: K1717
  note: "K1717 は W(3,7) の 2-cover が「互いに素な 2 本の spread の和ではない」ことを検査で示した。本項はその理由を構造的に与える: spread of W(3,q) は ovoid of Q(4,q) であり（双対辞書）、古典的 ovoid は 2 つとも交わるので、古典的な spread 2 本は決して互いに素にならない。K1717 の 2-cover が分割できないのは偶然ではない。"
- type: related
  target: K1692
  note: "双対辞書（m-cover of W(3,q) = m-ovoid of Q(4,q)）を m=3 の実物で両方向に検証した項。本項の系はその辞書を通して W 側の spread の言葉にも翻訳できる。"
- type: related
  target: K1691
  note: "BLT Table 1 が Q(4,q) の m-ovoid の表であることを確定した項。本項は、その表の空欄が「自明な構成」で埋まらない理由を与える: 超平面切断の pencil は存在しないので、互いに素な ovoid を並べて m を作る道は q によらず閉じている。"
- type: related
  target: K1733
  note: "Q(4,q) の直接構成と双対性の検証。本項は Q(4,q) を x0x1 + x2x3 + x4^2 の 2 次形式で扱い、平面（3 次元部分空間）の全数を Gauss 二項係数と突き合わせる。"
- type: related
  target: K1519
  note: "m-ovoid の障害の状況をまとめた項。本項は「構成的な障害」を 1 つ加える（算術でもスペクトルでもなく、ambient 幾何の Witt index による）。"
artifacts:
- path: research/experiments/w37-involution-classes-20261207/plane_check.py
  role: verifier
  note: "PG(4,q) の全 3 次元部分空間を被約階段形で 1 回ずつ列挙し（個数を [5 choose 3]_q と assert）、各平面が等方ベクトルを持つことを全数検査する。q=3,5 では等方点数のプロファイルも厳密に数える。"
- path: research/experiments/w37-involution-classes-20261207/output/plane_check.json
  role: data
  note: "q=3: 1210 平面・異方 0・等方点数 {1:120, 4:850, 7:240}。q=5: 20306 平面・異方 0・{1:1560, 6:16406, 11:2340}。q=7: 140050 平面・異方 0。"
- path: research/experiments/w37-involution-classes-20261207/output/plane_check.log
  role: log
  note: "上の 3 行の生ログ。"
---

## 主張

`q` を奇素数冪とし、`V = F_q^5`、`Q(x) = x0x1 + x2x3 + x4^2`（`Q(4,q)` の非退化 2 次形式、Witt index 2）とする。

**(1) 補題.** `V` の 3 次元部分空間で `Q` が異方的（零ベクトル以外で `Q = 0` を持たない）なものは存在しない。

**(2) 系 1.** `PG(4,q)` のどの平面も `Q(4,q)` と交わる。

**(3) 系 2.** `Q(4,q)` の任意の 2 つの超平面切断は交わる。とくに 2 つの「古典的」ovoid（超平面切断として得られる `q^2+1` 点の ovoid）は決して互いに素でなく、`t ≥ 2` 個の互いに素な古典的 ovoid の和が `t`-ovoid になることはない。

**(4) したがって pencil 構成は存在しない.** 「平面 `P` で `P ∩ Q = ∅` を取り、`P` を通る `q+1` 個の超平面の切断を並べる」という構成（本巡が最初に試した道）は、そもそも最初の 1 歩で失敗する。`P ∩ Q = ∅` なる平面が無いからである。

## 論法

1. **(1) の証明.** `U ≤ V` を 3 次元で異方的とする。`v ∈ U ∩ U^⊥` なら `B(v,v) = 0`、`char ≠ 2` より `2Q(v) = B(v,v) = 0` なので `Q(v) = 0`、異方性から `v = 0`。よって `U ∩ U^⊥ = 0` で `V = U ⊥ U^⊥`。Witt index は直交和で加法的なので `2 = W(V) = W(U) + W(U^⊥) = 0 + W(U^⊥)`。しかし `U^⊥` は 2 次元なので `W(U^⊥) ≤ 1`、矛盾。
2. **(2) は (1) の言い換え**（平面 = 3 次元部分空間、`P ∩ Q = ∅` ⟺ `Q|P` が異方的）。
3. **(3):** 2 つの超平面 `H1 ≠ H2` に対し `H1 ∩ H2` は 3 次元（`4 + 4 - 5 = 3`）、すなわち平面である。(2) より `Q ∩ H1 ∩ H2 ≠ ∅` なので `(Q ∩ H1) ∩ (Q ∩ H2) ≠ ∅`。
4. **(4):** 超平面 `H ⊇ P` の切断 `O_H = Q ∩ H` が ovoid になるか以前に、`P ∩ Q = ∅` なる `P` が存在しない。

## 検算

`plane_check.py` が全平面を列挙して検査する（サンプルではなく全数）。

```text
q=3: 1210 planes, anisotropic 0, #isotropic points per plane {1: 120, 4: 850, 7: 240}
q=5: 20306 planes, anisotropic 0, #isotropic points per plane {1: 1560, 6: 16406, 11: 2340}
q=7: 140050 planes, anisotropic 0
```

- 平面の個数は `[5 choose 3]_q` に一致する（1210 / 20306 / 140050）。被約階段形で列挙するとき、 pivot より左の自由列は 0 でなければならないという制約を落とすと個数が `10 q^6` に膨らむ（q=3 で 7290）。その罠は実装時に踏んで修正した。
- 等方点数のプロファイルは `{1, q+1, 2q+1}` で、q=3 と q=5 で一致する（1 点で接する平面・円錐曲線・直線対）。異方平面は 0 個。
- この検査は (1) の証明の確認であって証明の代用ではない。

## 範囲と限界

- **「古典的」= 超平面切断に限る。** `Q(4,q)` の ovoid がすべて超平面切断であることは本項では主張しない（q 奇数の場合に文献にあるが、ここでは offline で確認していない）。したがって「`W(3,q)` に互いに素な 2 本の spread が存在しない」とは主張しない。主張するのは「古典的な spread 2 本は決して互いに素でない」である。
- 本項は Q9.1 について何も主張しない。`W(3,7)` の点側の 3-ovoid は依然として未決である。
- この項目は本巡で実際に試して失敗した構成の記録を含む。同じ道を再度試さないための負の結果である。

