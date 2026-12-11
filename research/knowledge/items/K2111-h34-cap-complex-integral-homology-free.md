---
id: K2111
title: "H(3,4) の最大 cap 複体 M の整数ホモロジーは H_3 = Z^1796 のみ、cap 複体 Δ は H_4 = Z^387・H_5 = Z^24・H_6 = Z で、どちらも torsion は無い。8 複体すべてが 2 つのスケジュールのどちらでも最小複体まで崩壊し、Smith 標準形を一度も使わない"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the integral homology of the H(3,4) cap complex and maximum-cap complex is free"
- "H_3(M(H(3,4));Z) = Z^1796 and H_4(Delta;Z) = Z^387, H_5 = Z^24, H_6 = Z"
- "all eight cap complexes collapse to their Betti vector, so none has torsion"
- "round 66's prime scan at 2,3,5,7,11 is closed: no torsion at any prime"
- H(3,4) の cap 複体の整数ホモロジー
- 最後の盤の torsion は無い
relations:
- type: extends
  target: K2094
  note: "K2094 は 6 複体（doily・GQ(2,4)・W(3,3) の Δ と M）を Morse 圧縮 + SNF で整数係数に対角化し torsion 無しとした。本項は同じ 6 行を別方式で再現したうえで、SNF の予算で落としていた H(3,4) の 2 行を埋める。6 行の一致は実行時に K2094 の artifact と照合している"
- type: depends_on
  target: K2110
  note: "単位ピボット崩壊と『零微分 survivor は torsion なし』の系。本項の主張はその系の適用結果で、数値自体は有限計算"
- type: depends_on
  target: K1900
  note: "4 盤 8 複体の Betti 数（F_2）。本項の整数ホモロジーはこの Betti ベクトルに一致し、一致自体をゲートにしている。K1900 の『H(3,4) は 30,240 捕捉に対し相対次元 2,208』という読みも本項の M の値と整合する"
- type: related
  target: K2091
  note: "同じ対象を Morse 圧縮 + Smith 標準形で読む方式。K2091 の artifact は H(3,4) を SNF 予算外として飛ばしており、本項はそこを埋める。方式が違うので独立な検査になっている"
- type: related
  target: K2102
  note: "GQ(2,4) の行は K2102 の wedge の主張（≃ ⋁₁₉₀S³）と両立する。本項が与えるのは群であってホモトピー型ではない"
- type: related
  target: K1895
  note: "同じ最大層を F_2 符号と整数格子として見た K1895。本項は複体のホモロジーで、対象が違う"
artifacts:
- path: research/experiments/w3q-effective-homology-20261211/output/effective.json
  role: data
  note: "8 複体の f-vector・survivor・Betti・torsion・d²・Euler・2 スケジュールの一致。sha256 5796fa87c1447f21d0da131125db73089a02808e263b3a3300a7350a8563206d（2 回の実行で byte 一致）。round 66 と round 78 の artifact の sha256 も pin している"
- path: research/experiments/w3q-effective-homology-20261211/run.py
  role: solver
  note: "4 盤 8 複体を top-down と bottom-up の 2 スケジュールで崩壊させ、ホモロジー一致・d² = 0・Euler 保存・負の Betti 無し・torsion 無し・最小複体到達をゲートし、公開 artifact と照合する"
- path: research/experiments/w3q-effective-homology-20261211/test_effective.py
  role: verifier
  note: "28 テスト。8 盤の値、H(3,4)/Δ の survivor が最小でないスケジュールでも SNF が [1,1,1] で torsion を出さないこと、artifact と live 再計算の一致"
---

## 設定

`M` を最大 cap 複体、`Δ` を cap 複体とする（K1899）。盤は doily・GQ(2,4)・W(3,3)・H(3,4)。
本項は K2110 の単位ピボット崩壊を 8 複体に適用し、残った微分が零になることを確かめる。

## 結果

| 盤 | 面数 | 崩壊後のセル数 | 整数ホモロジー |
|---|---|---|---|
| doily / M | 171 | `[1,10,0,0,0]` | `Z`, `Z^10` |
| doily / Δ | 191 | `[1,0,10,0,0]` | `Z`, `Z^10` |
| GQ(2,4) / M | 2,547 | `[1,0,0,190,0,0]` | `Z`, `Z^190` |
| GQ(2,4) / Δ | 2,763 | `[1,0,0,0,26,0]` | `Z`, `Z^26` |
| W(3,3) / M | 39,964 | `[1,0,1,0,1,0,1]` | 0,2,4,6 次に `Z` |
| W(3,3) / Δ | 40,054 | `[1,0,0,89,1,0,1]` | `Z`, `Z^89`, `Z`, `Z` |
| **H(3,4) / M** | **71,885** | **`[1,0,0,1796,0,0,0,0,0]`** | **`Z`, `Z^1796`** |
| **H(3,4) / Δ** | **102,125** | **`[1,0,0,0,387,24,1,0,0]`** | **`Z`, `Z^387`, `Z^24`, `Z`** |

8 複体すべてで、**2 つのスケジュールのどちらも** Betti ベクトルそのものを残す。
残った微分は零なので `H_p = Z^{β_p}` が直ちに出て、**torsion は 1 つも無い**。
`invariant_factors` は一度も呼ばれず（artifact の `factors` はすべて空、
`residual` もすべて空）、Smith 標準形は走らない。

以前の版では `H(3,4)/Δ` の top-down が `[1,0,0,3,390,24,1]` で止まり、3×390 の
小行列（不変因子 `[1,1,1]`）を SNF で処理していた。原因はピボット選択が行の
最小番号の列しか見ていなかったことで、すべての列を試すように直したら
両スケジュールが最小複体に到達した。

## 何が新しいか

- round 78（K2094）は 6 複体を SNF で確定し、`H(3,4)` の 2 盤は「最大ブロック
  5,310 × 2,334 で予算外」として飛ばした。round 66 はその 2 盤の **rank** を
  分数消去で正確に出し、torsion は `p ∈ {2,3,5,7,11}` でしか検査できていなかった。
  本項はその 2 盤の torsion を全素数について確定する。
- 方式も新しい。matching を作らず、証明書の存在も仮定せず、鎖複体の初等変形だけで
  零微分まで到達している。到達しなかったとしても、残った小行列の SNF が答えになる。

## 較正

- 6 盤は round 78 の完全な Smith 標準形（`w33-cp3-homotopy-20261211/output/cp3.json`、
  sha256 `b605915d475b53a43ee4745abbc80aaaeb2d32411463c2af3b4ff3866c1a8cc4`）と一致。
- `H(3,4)` の 2 盤は round 66 の `betti_z`
  （`cap-complex-morse-compression-20261210/output/morse-complex.json`、
  sha256 `d2dc4909fd45c93e83d8fd4183ba160629323c34ee704fcdb71cfadfa62058ac`）と一致。
- 制御: 6 頂点 `RP²` は `H_1 = Z/2` を保ち（崩壊は torsion を消せない）、`RP²` の錐は
  `[1,0,0,0]` に落ち（消せるものは消える）、3×3 格子トーラスは `[1,2,1]`、抽象鎖複体で
  `Z/3` と Klein 模型 `Z + Z/2` を再現する。`d² ≠ 0` の偽複体は崩壊の `_cancel` ゲート
  （「削除で失う係数が 0 でない」）で拒否される。

## 限界

- 与えるのは群であってホモトピー型ではない。`M(H(3,4))` が楔であることも、
  `Δ(H(3,4))` の 3 つの正次数が何に由来するかも、本項の主張ではない。
- 「あるスケジュールが吸収した」は存在命題で、スケジュール依存の残セル数は
  artifact に全部記録してある。特定スケジュールの失敗を非存在と読まないこと。
- `H(3,4)` の Betti 数自体は K1900 の F_2 計算が先にある。本項の増分は torsion の判定で、
  rank の独立再計算は較正として一致したという位置づけ。
