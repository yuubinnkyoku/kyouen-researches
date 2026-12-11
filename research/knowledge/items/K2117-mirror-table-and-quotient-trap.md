---
id: K2117
title: "8 複体 32 行の鏡の表 — 無符号の幾何学的商は 23 行で複体にならず、複体になる 9 行のうち 5 行で階数対称を破り、独立に組み直した 0 次 torsion は round 86 の 24 行と完全一致する"
kind: computation
status: computed
topics: [verification, geometry]
aliases:
- "the unsigned quotient C/H fails d^2=0 on 23 of 32 rows, with d^2 up to 36564 on H(3,4)/delta under Sylow 5"
- "on the 9 rows where C/H is a complex, rank symmetry against C^H fails on 5, e.g. b_2 = 1 versus 0 on the doily with its whole group"
- "an independent construction of d_1^H reproduces round 86's degree-0 torsion on all 24 Sylow rows"
- "every column of d_1^H meets at most two vertex orbits on all 24 Sylow rows, and the largest entry is 32"
- 無符号商は複体にならないことがある
- 幾何学的商は階数対称を破る
- 0 次 torsion の独立再計算が round 86 と一致
relations:
- type: depends_on
  target: K2116
  note: "無符号商が C_H でないこと、死んだ軌道が Z/2 であること、階数対称、0 次の重み付き接続行列が本項のゲートの内容"
- type: extends
  target: K2115
  note: "round 86 が固定した 0 次 torsion を、別実装の d_1^H から再現した。round 86 の値は書き換えない"
artifacts:
- path: research/experiments/w3q-coinvariant-lattice-20261211/output/quotient.json
  role: data
  note: "32 行（4 盤 × 2 面 × {全体群, Sylow-2, Sylow-3, Sylow-5}）。各行に軌道数・生存/死滅数・幾何学的商の H_*・d^2・階数対称の成否・0 次欠損（列の広さ・最大成分・torsion）。aggregate に集計。digest は elapsed_seconds を除いた内容の sha256"
- path: research/experiments/w3q-coinvariant-lattice-20261211/run.py
  role: solver
  note: "ゲート: 生存判定が round 86 と一致、無符号商の d^2、全軌道生存の行が無いことの明示、0 次 torsion が round 86 と一致、d_1^H の列が高々 2 行、自前 Smith 標準形と round 84 の圧縮エンジンの一致、自明部分群が round 84 の 8 行を再現"
---

# 結果（8 複体 × 2 面 × {全体群, Sylow-2, Sylow-3, Sylow-5} = 32 行）

## 無符号の幾何学的商 `C/H`

| 項目 | 値 |
|---|---|
| `d² = 0` になる行 | 9 / 32 |
| そのうち階数対称が成り立つ行 | 4 |
| そのうち階数対称が破れる行 | 5 |
| `d²` の最大値 | 36,564（`H(3,4)/Δ`, Sylow 5） |

破れの最小例は doily 全体群（`Δ`）で、`b(C/H) = [1,0,1,0,0]` に対し
`b(C^G) = [1,0,0,0,0]`。`GQ(2,4)` 全体群と `W(3,3)` 全体群でも破れる。

「全軌道生存 ⇒ 複体」は本 32 行では**空虚**（全軌道生存の行は 0）。artifact は
`all_live_implies_complex_tested_on: 0` として明示する。証拠に数えない。

## 0 次の欠損（`d_1^H`）

* 24 行（Sylow 部分群）で列の非零成分は高々 2（`widest_column_max=2`）。
* 成分の絶対値は 1〜32（`largest_entry_max=32`、`H(3,4)` の Sylow 2）。
* 独立実装（固定群の直接検査・全群不動点・参照セル読み）の余核 torsion が
  round 86 の `H_0` torsion と 24 行すべてで一致:

| 盤 | 面 | 部分群 | `H_0(C^H)` |
|---|---|---|---|
| doily | Δ, M | Sylow 2 | `Z/2, Z/4` |
| doily | Δ, M | Sylow 3 | `Z/3` |
| `GQ(2,4)` | Δ, M | Sylow 2 | `Z/2, Z/8` |
| `W(3,3)` | Δ, M | Sylow 2 | `Z/2` |
| `W(3,3)` | Δ, M | Sylow 3 | `Z/3, Z/9` |
| `H(3,4)` | Δ, M | Sylow 2 | `Z/4, Z/8` |
| `H(3,4)` | Δ, M | Sylow 3 | `(Z/3)²` |

`GQ(2,4)` の Sylow 3 行は生存 1-軌道が無く（`widest_column=0`）、`H_0` は自由。

## ゲート（すべて通過）

生存判定が round 86 と一致（32 行）／自前 Smith 標準形と round 84 の圧縮エンジンが
一致（大きい行では自前を省き、エンジンのみ）／自明部分群が round 84 の 8 行を厳密に
再現／0 次 torsion が round 86 と一致（24 行）／`d_1^H` の列が高々 2 行（24 行）。

## 範囲

有限計算である。上の表は 4 盤 8 複体 32 行に限る。「幾何学的商は一般に複体に
ならない」は本計算では 23 行の反例であって全称命題ではない。
`C_H` のホモロジーは本 round では完成していない（K2116 の範囲を参照）。
