---
id: K2102
title: "最大 cap 複体の完全 Morse 証明書 — M(GQ(2,4)) は 190 個の 3 次元球の楔にホモトピー同値で、doily の 2 盤も同じ構成で再現される。Δ(GQ(2,4)) は完全証明書が見つからず、残る critical は 3 次 1 個と 4 次 1 個"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "M(GQ(2,4)) is homotopy equivalent to a wedge of 190 3-spheres"
- "a perfect discrete Morse certificate for the GQ(2,4) maximum-cap complex"
- "the maximum-cap complex of GQ(2,4) has the homotopy type of a wedge of spheres"
- "Delta(GQ(2,4)) is not perfected by the same search: one critical 3-cell and one critical 4-cell survive"
- GQ(2,4) 最大 cap 複体のホモトピー型
- 完全 Morse 証明書による楔型
relations:
- type: extends
  target: K1990
  note: "K1990 は doily の 2 盤について matching の直接構成で wedge certificate を与え、系（正次数が 1 つだけなら楔）を定理として書いた。本項はその系を GQ(2,4) の最大 cap 複体に適用し、critical ベクトル [1,0,0,190,0,0] の完全証明書を構成する。証明書の構成法は K2103 が持ち、本項は結果と境界を持つ"
- type: depends_on
  target: K1900
  note: "Betti ベクトル（M は 3 次に 190、Δ は 4 次に 26）を照合対象として使う。完全証明書は Betti 数と一致したときにだけ完全と呼ぶ"
- type: related
  target: K2098
  note: "同じ M(GQ(2,4)) を欠損次数の完全列で見る。K2098 は rank の式、本項はホモトピー型で、共有するのは round 78 の Betti 数だけ"
- type: related
  target: K2100
  note: "H_3(M(GQ(2,4))) の指標は 190 次元で ⟨χ,χ⟩ = 4。本項の証書が与えるのはホモトピー型であって加群構造ではない（楔の球は置換されうるが、その作用は本項では決めない）"
- type: related
  target: K2105
  note: "round 84 の単位ピボット崩壊は、本項が『見つからなかった』とした Δ(GQ(2,4)) を最小複体 [1,0,0,0,26,0] まで落とす。本項の境界の記述はその範囲で訂正済み"
artifacts:
- path: research/experiments/w33-perfect-morse-20261211/run.py
  role: solver
  note: "4 盤（doily の M/Δ、GQ(2,4) の M/Δ）について、round 65 の matching を作り、回転で cancellation し、最終証明書を round 65 の検証器で再検査する。seed は明示的に固定し、試した全 seed と全 trial を artifact に残す"
- path: research/experiments/w33-perfect-morse-20261211/output/perfect.json
  role: certificate
  note: "各盤の critical ベクトル・対の sha256・試行表・制御。sha256 80c489d153bc1dbe16940784bafa5286e0091a209eb1e4cf609c24f307ec7113（2 回の実行で byte 一致）。証明書そのもの（対の列）は再生成可能で、artifact には digest と個数だけを置く"
- path: research/experiments/w33-perfect-morse-20261211/test_perfect.py
  role: verifier
  note: "20 テスト。GQ(2,4)/M の完全性、doily の K1990 との一致（較正）、Δ が完全でないこと、RP² と誤った目標の拒否、flip が critical 数を変えないこと、回転が被覆面を保つこと"
---

## 設定

`M` を最大 cap 複体、`Δ` を cap 複体とする（K1899）。round 65 (K1990) の
matching の言語で、対 `(σ, τ)` は `σ` が `τ` の facet であるような
codimension 1 の面の組で、どの面も高々 1 回しか使わない。**critical** は
どの対にも入らない面。matching が acyclic（閉 V-path を持たない）なら
discrete Morse 関数であり、次元 `i` に `cᵢ` 個の critical cell を持つ CW 複体に
ホモトピー同値で、その cellular chain complex は Morse 複体に一致する（K1990 の定理）。

> **系（K1990）.** critical cell が正の次数を高々 1 個 `d` しか占めないなら
> `K ≃ ⋁_{c_d} S^d`。

本項は `c = β` となる証明書（**完全証明書**）を 4 盤で探し、見つかった盤について
系を適用する。

## 結果

| 盤 | critical | β | 完全 | 主張 |
|---|---|---|---|---|
| doily / M | `[1,10,0,0,0]` | 同じ | yes | `≃ ∨₁₀ S¹`（K1990 と一致） |
| doily / Δ | `[1,0,10,0,0]` | 同じ | yes | `≃ ∨₁₀ S²`（K1990 と一致） |
| **GQ(2,4) / M** | **`[1,0,0,190,0,0]`** | 同じ | **yes** | **`≃ ∨₁₉₀ S³`** |
| GQ(2,4) / Δ | `[1,0,1,1,26,0]`（5 seed の最良） | `[1,0,0,0,26,0]` | no | 主張しない |

`M(GQ(2,4))` の証明書は round 65 の matching（critical `[1,1,5,194,0,0]`）から
5 回の回転で得られる。最終証明書は round 65 の検証器（対の有効性・被覆の重複なし・
acyclicity・Euler 一致）を通し、critical が Betti ベクトルに一致することを確認している。

**doily の 2 盤が同じ構成で K1990 の値に着くこと**が道具の較正である。K1990 は
matching を直接構成し、本 round はパリティ二部マッチング + 回転で構成する。
独立な構成が同じ critical ベクトルを与えるので、探索が「答えを知っている」わけではない。

## 境界（届かなかった盤）

- `Δ(GQ(2,4))`: 5 つの seed（7, 3, 5, 11, 20261211）で最良 `[1,0,1,1,26,0]`。
  残るのは 3 次 1 個と 4 次 1 個。**見つからないことは非存在の証明ではない。**
  1 対だけ残る形は Hopf 型の貼り合わせ（`S² ∪_η e⁴`、K1990 が「微分が消えても楔でない」
  例として挙げる）と同じ形だが、これは観察であって主張ではない。
  **round 84 による訂正**: K2104 の単位ピボット崩壊は同じ複体を `[1,0,0,0,26,0]`
  まで落とす（K2105）。つまり「1 対残る」は複体の性質ではなく、この round の
  探索（完全 *combinatorial* matching）が届かなかったという方法の性質である。
  Hopf 型という読みは取り下げる。
- `M(H(3,4))`: 既定 matching の critical は `[1,31,474,3281,1527,582,97,0,0]`、
  200 回の回転で `[1,31,474,3281,1424,382,0,0,0]`。予算外として記録し、主張しない。
  完全証明書が出れば `≃ ∨₁₇₉₆S³` かつ整数 Betti が 1796 で torsion なし、
  すなわち round 78 が SNF 予算で飛ばした盤の整数ホモロジーが埋まる。
- `W(3,3)` の 2 盤: 正次数が 3 つあるので、完全証明書が出ても系は適用できない。

## 何を主張しないか

- 楔の**作用**は決めない。`H_3(M(GQ(2,4)))` は 190 次元で、楔の球の置換としての
  構造は本項の対象外（K2100 は指標が `⟨χ,χ⟩ = 4` であることまでを主張している）。
- `Δ(GQ(2,4))` が楔でないとは主張しない。
- 完全証明書の存在は一意でも必須でもない。Morse 複体が自明でない方法で
  同じホモロジーを持つ complex はあり得る（K1990 の Hopf の例）。
