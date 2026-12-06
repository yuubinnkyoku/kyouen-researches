---
id: K1723
title: "4×m 盤の接線 7 点円は全 m で存在しない（全称証明）— 接線円の行構造は 2 つの局所障害に帰着: 隣接行の符号障害（L1: 行 k±1 がともに 2 点行なら H>1 かつ H<−1 で矛盾）と距離 1・3 行の mod 3 障害（L2: u₃²=3(u₁²−2) は u₁²≡2 mod 3 を強制）。4 行ストリップの接線 7 点構成は 4 ケース全てが L1/L2 で死滅。系として 4×m の 7 点円は全 m でクリップ円のみ（q7 カタログの接線成分は空・K1721 の有限判定を全称昇格・K1722 のカタログ閉包から接線の有限依存を除去）。高さ w≥4 の接線 (2w−1) 点円も非存在、w=3 は Pell 族 u₁²−2v²=1 の存在境界"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-tangent-seven-point-universal-20261205/
topics: [geometry, rectangles, verification]
aliases:
- universal tangent seven-point circle nonexistence on four-row strips
- tangent row local obstructions: adjacent-line sign (L1) and distance-1-and-3 mod-3 (L2)
- every seven-point circle of a 4xm board is clipped (universal)
- tangent (2w-1)-point circles absent for strip height w>=4; w=3 Pell family boundary
relations:
- type: extends
  target: K1721
  note: "K1721 の接線 7 点円非存在（w≤50000 の有限完全探索・接線解 0）を全 m の全称証明に昇格。K1721 が指摘した有望路線（接線は全 w 同一パリティを強制→w/2 縮小系での非解）そのもの: 縮小系 u_j²=j(H−j) において j=1,3 の組が mod 3 で必ず非解になる"
- type: related
  target: K1722
  note: "K1722 のカタログ閉包（12≤m≤50001）の接線依存（K1721 w≤50000）を全称に置き換え、q7 カタログの残る有限依存は 8 点円分類（K0317）のみとなった。系 C1（7 点円=クリップ円・全 m）は K1722 の補正カタログ構造（fam2/fam3 クリップ+満点）の全称的な裏付け"
- type: related
  target: K0467
  note: "接線行パラメータ化 (x−x₀)²=j(H−j) と単一点行=水平接線補題は K0467 §1–2 と同一（本項は独立に再導出）。K0467 の容量上界 P(w)≤2T(w) は w=4 を除外しており（P(4)=8>7 で 7 点接線円を排除できない）、本項がこの隙間を閉じる。w≥5 の接線 (2w−1) 点非存在は K0467 の P(w) 値からも従うが本項は K0467 に依存しない直接証明"
- type: related
  target: K0479
  note: "w=3 境界の接線 5 点 Pell 族（最小 (x−4)²+(y−5)²=25・3×9・接線行は外側行のみ）は本項証明の正の対照。K0479 は 3 列×3 行盤の 5 点円分類であり設定が異なる"
artifacts:
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/README.md
  role: proof
  note: "L1/L2 補題・T4 定理・系 C1/C2・w=3 境界の完全証明と検証スタック・範囲と限界"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/reduced_system.js
  role: verifier
  note: "縮小系の全列挙（4 行: u₁≤2×10⁶ で 0 解・3(u₁²−2) は非平方、3 行: Pell 族の特定と円方程式整数検証、6 行: 60 設定の探索プローブ）"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/catalog_enum.js
  role: verifier
  note: "2 系統: A=三点完全列挙（BigInt 有理数・4×m m≤30 で 7 点円 0・C_t のみ個数 m−3・3×m m≤16 で接線 5 点=2(m−8)）、B=σ/w パラメータ化カタログ（m≤200 で C8・クリップ公式を完全再現・接線 0）"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/scripts/independent_python.py
  role: verifier
  note: "Python/Fraction 独立第 2 実装（V1..V5・Node 出力との交差照合全一致）"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/output/param4.json
  role: data
  note: "System B: m=4..200 のカタログ計数（C8 公式・K1722 クリップ公式と全一致・接線 0・形状は C_t+fam2+鏡像のみ）"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/output/python_independent.json
  role: data
  note: "独立検証 V1..V5 全 PASS・Node 交差照合 PASS"
- path: research/experiments/four-row-tangent-seven-point-universal-20261205/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本（自ファイルを除く 11 ファイル）"
status: proved
---

# 4 行ストリップの接線 7 点円の全称非存在と接線円の局所障害

## 主張

1. **補題 L1（隣接行の符号障害・全称）**: 円が行 k に（格子点で）
   接するとき、行 k−1 と k+1 の両方で 2 つの格子点を持つことは
   できない。パラメータ化 (x−x₀)² = j(H−j)（H = 2(h−k)・接点
   (x₀,k)・x₀ ∈ ℤ）で j=±1 の正性が H>1 と H<−1 を同時に要求し
   矛盾。
2. **補題 L2（距離 1・3 の mod 3 障害・全称）**: 同じ設定で、
   行 k+1 と k+3 の両方で 2 つの格子点を持つことはできない
   （k−1/k−3 も同様）。j=1 から H = u₁²+1 ∈ ℤ、j=3 から
   u₃² = 3(u₁²−2) → 3|u₃ → u₁² ≡ 2 (mod 3) で矛盾
   （平方数の mod 3 は {0,1}）。
3. **定理 T4**: 任意の m ≥ 1 に対し 4×m 盤に接線 7 点円は
   存在しない。7 点円の行分布 2+2+2+1 の sparse 行は接線
   （w=0・σ 偶数・接点盤上）かクリップ（第 2 交点が盤外）のみ。
   接線ケースは接線行 y₀ ∈ {0,1,2,3} の 4 ケースすべてが
   L1（y₀=1,2: 行 y₀±1 が 2 点行）または L2（y₀=0,3: 行
   y₀+1, y₀+3 が 2 点行）で矛盾。
4. **系 C1**: 4×m の 7 点円はすべてクリップ円（8 点ストリップ円
   の平行移動で 1 点盤外）。q7 カタログの接線成分は全 m で空で
   あり、カタログの完全性は全 m で 8 点ストリップ円分類
   （K0317・弦長 ≤200 万）に帰着。
5. **系 C2**: 高さ w ≥ 4 のストリップに接線 (2w−1) 点円は
   存在しない（内側接線行は L1、外側は行 1,3（w≥4）で L2）。
   w=5..16 は K0467 の P(w) 値からも従う。
6. **w=3 境界**: 高さ 3 では接線 5 点円が存在する。接線行は
   外側行のみで、縮小系は u₂² = 2(u₁²−1) ⟺ Pell u₁²−2v²=1
   （u₁ 奇数）。族 (3,2),(17,12),(99,70),… は円
   x²+y²−(u₁²+1)y=0 を与え、最小盤幅 2u₂+1 = 9,49,281,1633,…。
   3×m の接線 5 点円個数は 2(m−2u₂) の族和（m≤16 では
   2(m−8)・幾何全列挙と完全一致）。

## 根拠

手証明（実験 README の「証明」節・上記 1–6 の全称証明）に加え、
多系統検証（全 PASS）: 縮小系の全列挙（Node u₁≤2×10⁶・
Python u₁≤10⁶・交差照合）、3 行 Pell 正の対照（両実装が同一族を
特定・円方程式整数検証・3×m 幾何全列挙 m≤16 で個数 2(m−8) が
Pell 予測と完全一致）、4×m 幾何直接カタログ（三点完全列挙・
BigInt/Fraction・m≤30・仮定なし: 7 点円 0・C_t のみ個数 m−3・
C_t 構造生成との点集合完全一致）、σ/w パラメータ化カタログ
（m≤200: C8(m)=(m−3)+2(m−73)₊ と K1722 クリップ公式
4·min(5,m−68) を完全再現・接線 0・形状は C_t+fam2+鏡像のみ・
報告円はすべて有理円方程式で検証）、6 行探索プローブ
（60 設定・26 は L1/L2 で証明済み死滅・生存 2 設定の解
u=(3,4,5), H=10 は円 (x−5)²+(y−5)²=25〔6×11 で 7 点〕を与え
残りは探索範囲内で解なし〔計算事実〕）。

## 範囲と限界

- L1・L2・T4・C1・C2・w=3 解析は全称証明。数値検証は経験的
  確認であり証明の代替ではない。
- C1 の帰着先の 8 点ストリップ円分類は K0317 の有限範囲
  （弦長 ≤200 万）に依存するため、個別 m のカタログ計数の
  全称性は 8 点分類と同程度。K1722 の 12≤m≤50001 カタログ
  閉包のうち接線依存は本項で全称化され、残る有限依存は
  K0317 のみ。
- 6 行プローブの非生存設定の非存在は主張しない（u ≤ 10⁵ の
  計算事実）。6×m q7 カタログ生成では接線 7 点円（例: 6×11 の
  (x−5)²+(y−5)²=25）の寄与を含める必要があり、L1/L2 はその
  枝刈りに使える。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN。verdict 不消費。
## 事後進展: K1724 によるプローブ限界の解消（2026-12-06）

6行探索プローブの残32構成（search-dead）を K1724 が全称分類に昇格した:
18設定は法障害（M ∈ {7,8,9,16}）で全称死滅、{1,4,5} は因数分解で全称死滅、
{1,2,5} は Pell 交叉に帰着し u₁ ≤ 10⁴⁰ で唯一解 H=10（H=10 一意性は予想）。
帰結として 6×m の接線7点円は 11 ≤ m ≤ 4×10⁴⁰ でちょうど 2(m−10) 個。
本項の残課題「6行接線設定 {2,4,5} のPell交差系の非解証明または解の発見」は
K1724 で解決（mod 8 による全称死滅・主結果1の代表例）。
6×m の非接線7点円（行パターン 1222/2221）の分類は残課題として残る。
詳細: K1724 および research/experiments/six-row-tangent-seven-point-classification-20261206/