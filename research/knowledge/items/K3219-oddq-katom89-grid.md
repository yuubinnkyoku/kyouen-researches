---
id: K3219
title: "K_atom(q=89) = [15,6,6] は 5×3 グリッド積符号 E_5 × E_3 と明示的に同型 (computed・構成的): x_{(i,j)} = a_i ⊕ b_j (a∈E_5, b∈E_3)。重量 12 語 5 個のゼロ集合 (3 点組) と重量 10 語 3 個のゼロ集合 (5 点組) がともに 15 座標を分割し、各組の交わりが常に 1 点 → 15 座標は 5×3 グリッド。φ(i,j)=T_i∩Q_j の一意元で relabel すると 64 語すべて集合一致。【2215z 訂正】当初併記した否定的中間結果「cyclic [15,6] とは同型でない」は定義集合の列挙漏れにより誤り — cyclic [15,6] は {C0,C1,C3}≅{C0,C3,C7} と {C0,C1,C7} の 2 同値類で、K_atom は後者 (Melas 偶重量符号) と構成的に同型 (K3220)。グリッド構造と cyclic 構造は CRT (Z_5×Z_3≅Z_15) で同一符号の 2 座標系。K_atom 分類は 31 例外すべてが同型レベルで確定"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, product-code, grid, isomorphism, cyclic-code, crt, q89
aliases: [q89 K_atom grid isomorphism, E5 x E3 product code, K_atom classification complete, q89 grid-cyclic CRT unification]
relations:
  - type: strengthens
    target: K3213
    note: "2100z キットで [15,6,6] と重量分布同定どまりだった q=89 の K_atom を明示的同型写像つきで確定。K_atom 分類の最後の重量分布どまりが解消"
  - type: related
    target: K3216
    note: "QR_17 同型証明 (q=373) と対をなす構成的同型確定。これで K_atom 分類は 31 例外すべて同型レベル"
  - type: related
    target: K3215
    note: "m=15 の 2 例外が 15=5·3 の 2 つの実現: q=89 はグリッド (E_5×E_3)・q=269 はブロック ((E_5)³)。(E_3)⁵ は q≤550 で未出現"
artifacts:
  - path: research/experiments/oddq-light-census-2100z-20261224/scripts/verify_katom89_grid.py
    role: verifier
    note: "T_i/Q_j 分割検証 → グリッド性質 (|T_i∩Q_j|=1) → φ で relabel → C_grid == K_atom (64 語集合一致) → S_5×S_3 の 720 置換全保存"
  - path: research/experiments/oddq-light-census-2100z-20261224/outputs/katom89_grid.log
    role: data
    note: "実行出力 (T_i・Q_j の明示・[1]-[5] ALL True・720/720)"
  - path: research/experiments/oddq-light-census-2100z-20261224/notes/notes-2100z-addendum.md
    role: log
    note: "発見の経緯 (cyclic 候補の否定 → グリッド発見) と構造の意味。否定の根拠となった cyclic 列挙は {C0,C1,C3} のみで {C0,C1,C7} を取り逃していた (K3220 で訂正)"
date: 2026-12-24
---

# K_atom(q=89) のグリッド積符号としての構成的同型確定

## 主張 (computed・構成的)

q=89 の K_atom ⊂ GF(2)^15 (dim 6・重量分布 1+25x⁶+30x⁸+3x¹⁰+5x¹²)
は 5×3 グリッド積符号と明示的に同型である:

1. 重量 12 の語は 5 個。そのゼロ集合 T_1..T_5 (各 3 点) は 15 座標を
   分割する。
2. 重量 10 の語は 3 個。そのゼロ集合 Q_1..Q_3 (各 5 点) も 15 座標を
   分割する。
3. |T_i ∩ Q_j| = 1 (15 対すべて) → φ(i,j) = T_i ∩ Q_j の一意元は
   Z_5×Z_3 → 15 座標の全単射。
4. この relabel で **K_atom = { x_{(i,j)} = a_i ⊕ b_j : a ∈ E_5,
   b ∈ E_3 }** (64 語すべて集合として完全一致)。ここで E_n は
   長さ n の偶重量符号。dim = 4+2 = 6。
5. S_5 × S_3 の 720 個のグリッド置換がすべて K_atom を保存
   (全語検証)。

## 中間結果 (2215z 訂正済み)

当初は「K_atom(q=89) はいかなる cyclic [15,6] 符号とも同型でない」
と結論した (根拠: 「長さ 15・dim 6 の cyclic 符号の生成多項式は
C0·C1·C3 (次数 9) の一通り」)。**この根拠は列挙漏れにより誤り**:

- 次数和 9 の定義集合は {C0,C1,C3}・{C0,C1,C7}・{C0,C3,C7} の 3 個
  (乗法子 ×7 で第 1 と第 3 は同値)。cyclic [15,6] は **2 同値類**。
- K_atom の重量分布は第 2 の類 {C0,C1,C7} (= Melas 型 [15,7] の
  偶重量部分符号・生成多項式 (x+1)(x⁴+x+1)(x⁴+x³+1)) と厳密一致し、
  K3220 が 3 経路で構成的同型を確定した。
- {C0,C1,C3} (= BCH(15,7,5) 偶重量部分符号・W = 1+30x⁶+15x⁸+18x¹⁰)
  との非同型は重量分布により**正しいまま**。
- **CRT 統一**: Z_5×Z_3 ≅ Z_15 (t = 6i+10j mod 15)。対角シフト
  (i,j) ↦ (i+1,j+1) は 15-cycle でグリッド積符号を保存するため、
  グリッド積符号は CRT 座標で cyclic そのもの。グリッド構造と
  cyclic 構造は同一符号の 2 つの座標系であり矛盾しない。

## 構造の意味 (観察)

- **K_atom 分類は 31 例外すべて同型レベルで確定**: E_3 (17)・
  (E_3)² (5)・E_5 (3)・E_7 (1)・E_9 (2)・(E_5)³ (1)・QR_17^⊥ (1)・
  E_5×E_3 grid (1)。
- m=15 の 2 例外 {89, 269} が 15=5·3 の 2 つの実現 (グリッド vs
  ブロック和)。(E_3)⁵ は未出現。
- **Aut(K_atom(q=89)) ≅ S_5×S_3** (位数 720・点安定化群 S_4×S_2
  (48)・15-cycle は (5-cycle)×(3-cycle) の対角型 48 個・
  C15⋊U(15) (120) を含む)。2215z の独立 Aut 全列挙 (K3220) と
  位数・15-cycle 数・安定化群・軌道構造が完全に一致。

## エピステミック状態

有限対象の明示的同型 (computed・決定的・全語検証)。cyclic 排除の
否定的中間結果は 2215z に訂正された (K3220)。全称主張なし。
