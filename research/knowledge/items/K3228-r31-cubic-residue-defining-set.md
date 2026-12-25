---
id: K3228
title: K_atom(929) の [31,10,10] 因子 R31 の定義集合は立方剰余構造 — T_R = {0}∪H∪9H (抽出側代表 {1,5,11,15})・乗法子同値代表 {1,3,7,15} は {0}∪H∪3H・非根は単一の立方 cyclotomic 類 (3H または 9H)・R31^⊥ は [31,21] で dim = (2p+1)/3・重量 10 語は (31,10,3) 差集合ではない (f(g) スペクトル {2,3,4}×10)
kind: proposition
status: computed
topics: oddq, cyclic-code, cubic-residue, defining-set, difference-set
aliases: [R31 cubic structure, K_atom 929 factor]
relations:
  - type: related
    target: K3226
    note: "929 因子 C ≅ cyclic [31,10,10] (代表 {1,3,7,15}) の構造の精密同定・重量分布 W の再確認"
  - type: related
    target: K3227
    note: "E_3 ⊠ R31 の定義集合 (93 クラス reps {0,1,5,7,9,11,15,17,21,23,33}) が補題 A の特殊化 S = units ∪ ({0}×T_R) と集合一致することの T_R 側データ (本項目の T_R がその入力)"
artifacts:
  - path: research/experiments/oddq-r31-cubic-residue-embox-defset-0050z-20261225/scripts/crt_product_lemma.py
    role: verifier
    note: "T_R の立方剰余分解 4 条件・H = <27>・非根の単一類性・f(g) スペクトル・差集合非該当・S(93) と出版 reps の一致を検証。ALL PASS・exit 0"
  - path: research/experiments/oddq-r31-cubic-residue-embox-defset-0050z-20261225/outputs/crt_product_lemma.json
    role: data
    note: "R31 W = {10:31,12:155,14:310,16:217,18:155,20:155}・H・T_R・f(g) = {2:10,3:10,4:10}・判定一式"
---

## 命題 (有限計算による確定)

R31 = 長さ 31 の二元 cyclic 符号 (K_atom(929) の [31,10,10] 因子・
0030z 出版の定義 coset 代表 {1,3,7,15}、および乗法子 3 で同値な
抽出側代表 {1,5,11,15})。H = ⟨27⟩ ⊂ Z_31* (位数 10・立方剰余類)
とすると (2 ∈ H・−1 ∈ H):

1. **T_R({1,5,11,15}) = {0} ∪ H ∪ 9H** (定義集合 21 元)、
   非根 (生成元が根にしない要素の補集合) は **3H ちょうど**。
2. **T_R({1,3,7,15}) = {0} ∪ H ∪ 3H**、非根は **9H ちょうど**。
   どちらの代表でも定義集合は「0 と立方剰余類 H と非自明立方類
   1 個」で、**非根は単一の立方 cyclotomic 類**。
3. −1 ∈ H より T_R は符号化 (t ↦ −t) で不変。
4. **R31^⊥ = [31,21]** でその定義集合は非根 (3H または 9H・10 元)。
   dim 21 = (2p+1)/3 は p = 31 ≡ 1 mod 3 (2 は立方剰余) の
   古典的な cubic residue code の次元パターン。
5. R31 の**重量 10 語は 31 個で単一シフト軌道** {D+g}。交差
   スペクトル f(g) = |D ∩ (D+g)| (g = 1..30) は **{2:10, 3:10, 4:10}**
   (各値ちょうど 10 回)。よって最小語の軌道は **(31,10,3) 差集合では
   ない** (差集合なら f ≡ 3)。R31 は差集合生成符号
   (QR 型等) とは別の、立方剰余型の構造。
6. K3227 補題 A の E 因子特殊化から 93 クラスの定義集合は
   S = units(93) ∪ ({0}×T_R) = 60+21 = 81 元で、0030z 出版の
   クラス reps {0,1,5,7,9,11,15,17,21,23,33} の coset 和と
   集合として一致 (検証済み)。

## 手法

crt_product_lemma.py: R31 を gen_from_cosets (GF(2^10) 上の
coset 和生成元) で構成し、T_R を生成元の根評価で計算、
H = ⟨27⟩ との集合等式 4 条件を検証。f(g) は重量 10 語の
シフトとの AND popcount。S(93) は reps の coset 和と
公式 S の集合比較。

## エピステミック状態

computed (全判定は有限の明示計算・ALL PASS・exit 0)。
「(2p+1)/3 パターン・cubic residue code との関係」は次元と
定義集合の観察による位置づけで、特定の古典符号との形式的同一視は
主張しない。K 番号は仮番号扱い (AGENTS.md)。
