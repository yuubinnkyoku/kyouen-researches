---
id: K3220
title: "K_atom(q=89) は cyclic [15,6,6] と明示的に同型 (computed・構成的・3 経路): 定義集合 {0}∪C1∪C7 (= Melas 型 [15,7] の偶重量部分符号 Y・生成多項式 (x+1)(x⁴+x+1)(x⁴+x³+1))。K3219 の否定的中間結果「いかなる cyclic [15,6] とも同型でない」を訂正 — cyclic [15,6] は {C0,C1,C3}≅{C0,C3,C7} と {C0,C1,C7} の 2 同値類で後者が K_atom。2330z グリッド積符号 E_5×E_3 と CRT (Z_5×Z_3≅Z_15) で同一符号: 対角シフト (i,j)↦(i+1,j+1) が 15-cycle で積符号を保存し、CRT relabel 後の 64 語は Y と word-by-word 一致。Aut(K_atom) ≅ S_5×S_3 (位数 720・15-cycle 48 個 = (5-cycle)×(3-cycle) の 24×2・点安定化群 S_4×S_2・C15⋊U(15) を含む)"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, cyclic-code, melas-code, crt, product-code, grid, isomorphism, automorphism-group, q89, correction
aliases: [q89 K_atom cyclic isomorphism, Melas even code length 15, defining set C0C1C7, cyclic 15,6 two classes, grid-cyclic CRT unification, Aut q89 = S5xS3, K3219 correction]
relations:
  - type: extends
    target: K3219
    note: "2330z のグリッド積符号 E_5×E_3 (正しい・独立再現済み) に cyclic 構造を追加し統一。K3219 の否定的中間結果 (cyclic 排除) は定義集合の列挙漏れ ({C0,C1,C7} を取り逃し・「cyclic [15,6] は一通り」が誤り) により誤り — 本項で訂正。グリッドと cyclic は CRT で同一符号の 2 座標系"
  - type: verifies
    target: K3219
    note: "q89_grid_cyclic.py が 2330z のグリッド同型を発表文のみから独立再現 (T_i/Q_j 分割・|T_i∩Q_j|=1・φ relabel・64 語一致・S_5×S_3 の 720 置換全保存)。2330z のデータファイルは不使用"
  - type: related
    target: K3216
    note: "q=373 QR_17^⊥ (17-cycle) と q=89 Melas-even (15-cycle) で同じ cyclic 化手法 (Aut から素数サイクルを探して relabel)。K_atom の cyclic 古典符号同定は m=15, 17 の両例外で成立"
  - type: related
    target: K3215
    note: "K_atom 分類 25 例外表の q=89 [15,6,6] の同型レベル確定 (K3219 グリッド + 本項 cyclic の二重確定)。m=15 の 2 例外 {89, 269} は 15=5·3 の 2 実現 (グリッド E_5×E_3 / ブロック和 (E_5)³)"
artifacts:
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/scripts/q89_cyclic.py
    role: verifier
    note: "Aut 全列挙 (位数 720・15-cycle 48 個) → π で relabel → cyclic 化 → 3 つの cyclic [15,6] の構成と重量分布比較 → Y と word-by-word 一致"
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/scripts/q89_cyclic_verify.py
    role: verifier
    note: "独立検証: 定義集合を語から直接計算・Melas 偶重量符号の 2^15 全列挙構成・π(A)=A 直接検証・安定化群解析"
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/scripts/q89_grid_cyclic.py
    role: verifier
    note: "2330z グリッド結果の独立再現 + CRT 統一 (対角シフトの 15-cycle 性・CRT relabel 後 == Y・定義集合 {0}∪C1∪C7) + cyclic [15,6] 2 同値類の列挙 + Aut = S_5×S_3 解析 (π のグリッド座標 = (5-cycle, 3-cycle))"
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/outputs/q89_cyclic.json
    role: data
    note: "π・relabel 表・3 cyclic 符号の重量分布・relabel 後 == Y の集合一致"
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/outputs/q89_grid_cyclic.json
    role: data
    note: "T_i/Q_j・グリッド一致・CRT cyclic 化・定義集合・Aut 解析の全結果"
  - path: research/experiments/oddq-q89-cyclic-isomorphism-2215z-20261224/notes/notes-2215z.md
    role: log
    note: "発見の経緯・CRT 統一の証明骨子・Aut ≅ S_5×S_3 の同定・未解決の更新"
date: 2026-12-24
---

# K_atom(q=89) の cyclic 同型と K3219 訂正・グリッド統一

## 主張 (computed・構成的)

**K_atom(q=89) ≅ Y** — 二元 cyclic [15,6,6] 符号・定義集合
{0,1,2,4,7,8,11,13,14} = {0}∪C1∪C7・零点 1, α, α^{-1}・生成多項式
g(x) = (x+1)(x⁴+x+1)(x⁴+x³+1)。Y は長さ 15 の Melas 型符号
(零点 {α, α^{-1}}・[15,7]・d=3) の偶重量部分符号。最小距離 6・
W = {0:1, 6:25, 8:30, 10:3, 12:5}。

3 つの独立経路で word-by-word 一致を検証:
(a) 生成多項式の shift 6 本の張る空間と、Aut の 15-cycle
π = [7,9,12,6,3,1,13,8,11,0,14,4,10,2,5] で relabel した K_atom。
(b) relabel 後の 64 語から c(α^i)=0 を直接評価して定義集合を計算
(生成多項式不使用) → {0}∪C1∪C7。
(c) 零点条件 c(1)=c(α)=c(α⁷)=0 の 2^15 全列挙で構成した Melas 偶
重量符号。

## K3219 の否定的中間結果の訂正

2330z (K3219) は「長さ 15・dim 6 の cyclic 符号の生成多項式は
C0·C1·C3 (次数 9) の一通り → K_atom はいかなる cyclic [15,6] とも
同型でない」と結論した。**誤り** (列挙漏れ):

- x^15−1 の 2-cyclotomic coset: C0 (次1)・C1 (4)・C3 (4)・C5 (2)・
  C7 (4)。次数和 9 の定義集合は {C0,C1,C3}・{C0,C1,C7}・{C0,C3,C7}
  の 3 個。乗法子 ×7 は C1↔C7・C3→C3 なので {C0,C1,C3} ≅
  {C0,C3,C7}。**cyclic [15,6] はちょうど 2 同値類**。
- K3219 が排除した {C0,C1,C3} (= BCH(15,7,5) 偶重量部分符号・
  W = {0:1, 6:30, 8:15, 10:18}) との非同型は重量分布により正しい。
  しかし第 2 の類 {C0,C1,C7} (W = K_atom と厳密一致) が取り逃された
  主体であり、これが構成的同型の相手。

## グリッド積符号との CRT 統一

2330z のグリッド積符号 C_grid = {x_{(i,j)} = a_i ⊕ b_j : a ∈ E_5,
b ∈ E_3} (Z_5×Z_3 上・dim 6・64 語) は **CRT で cyclic である**:

- CRT: t = (6i+10j) mod 15 (t ≡ i mod 5, t ≡ j mod 3) は
  Z_5×Z_3 → Z_15 の全単射。
- 対角シフト D: (i,j) ↦ (i+1, j+1) は 15-cycle で、
  D(x)_{(i,j)} = a_{i+1} ⊕ b_{j+1} = shift(a)_i ⊕ shift(b)_j ∈
  C_grid (E_5・E_3 は cyclic)。よって C_grid は D 不変 = CRT 座標で
  shift 不変 (cyclic)。
- CRT relabel 後の 64 語は Y と word-by-word 一致・語からの定義集合
  計算も {0}∪C1∪C7 (q89_grid_cyclic.py で全語検証)。

**グリッド構造と cyclic 構造は矛盾しない — 同一符号の 2 つの座標系**
(2330z の「グリッド ⟹ 非 cyclic」は CRT の見落とし)。

## Aut ≅ S_5 × S_3 (computed)

- 2215z: MacWilliams 線形等距写像定理で Aut を全列挙 → 位数 720・
  15 点推移的・15-cycle 48 個・点安定化群 48 (残り 14 点への軌道
  {2,4,8})・C15⋊U(15) (120) を含む。
- 2330z: S_5×S_3 の 720 グリッド置換がすべて K_atom を保存。
- 両者は一致: |S_5×S_3| = 720・安定化群 S_4×S_2 (48)・15-cycle は
  (5-cycle σ)×(3-cycle τ) の対角型 24×2 = 48 個。2215z の π を
  グリッド座標に移すと (5-cycle, 3-cycle)。
- U(15) ≅ U(5)×U(3) により C15⋊U(15) ⊆ S_5×S_3。
- 2215z の未解決「位数 720 で 15-cycle を持つ推移群の同型類」は
  **S_5×S_3 に確定**。

## エピステミック状態

有限対象の明示的同型 (computed・決定的・3 経路 + グリッド再現 +
CRT 統一・全語検証)。cyclic [15,6] の 2 同値類は x^15−1 の
cyclotomic coset の次数計算による有限列挙。全称主張なし。
