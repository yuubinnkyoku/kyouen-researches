# 2026-12-31 1132z fast lane: f=2 系フロンティア mult の whale 全アンカー一般化 (min-cost demotion) + scan_10@1e18 宣言 (publish-then-execute)

publish-then-execute 慣行に従い、実行前にスコープを宣言する。
1000z レーン (e68e5917) が「対象外・今後の課題」として記録した mult 105/140/147/189/99 を、
cap を 1e20+ でなく 1e18/1e17 に抑えることで min-cost demotion で実行可能にして引き継ぐ。

## スコープ A: whale2 (全 split アンカー一般化 + min-cost demotion)

対象: mult 105, 140, 147 @ Smax=1e18、mult 189 @ Smax=1e17。
いずれも現行 ladder_table で absent<=1e15 (scan_6@1e15)。

方法: 出版済み whale6_patterns.js (17 アンカー固定、K8283 系) を一般化した whale2_patterns.js:

- アンカー: 17 に限らず、各 S=0 パターンの e ∈ {6..9} エントリごとに全 split 素数
  p <= pbound(e) = iroot(Smax^2+8, e)。partA 脚 (p ∈ [41,1e4]) は per-anchor パターン列挙、
  gap 脚 (p ∈ (1e4, pbound]) は列挙 + s0 チェックのみ (A = p^e·Πq^f >> Smax で歩行ゼロ)。
- 列挙素数は 17 を含む (アンカー ≠ 17 のとき)。Rmin はアンカーを除く最小 split 素数積。
- min-cost demotion: f>=2 エントリの列挙レベルを、推定コスト
  cost = tuples·TUPLE_US + walks·WALK_US
  (walks = 2^(1+k)·Smax/(p^e)·Π_{f∈enum} S_f, S_f = Σ_{q split, q≠p} q^{-f})
  が最小のレベルで選択。実行不可能 (コスト過大) ケースは per-case 開示。
- 因数分解は factorSBig (BigInt, D-cap 401, RHO_CAP 2e7) に切替 (1e18 > 2^53 のため)。
  walk 候補の cofactor は列挙 bound B <= ~3.4e23 以下に抑えられ、rho cap 内で完結する見込み。
- 189@1e17 の (1,2,2,2,6) {2,2} 列挙は sieve 上限 q2 <= 1.42e9 → ビット篩 (195MB)。

被覆 (absence@1e18 / @1e17 の全称主張の構成):
- S=0 側 max split exp ∈ {6..9}: whale2 が全アンカーで網羅。
- S=0 側 max split exp >= 10: scan_10 (105/140/147/99/110/154/165/198 は自前 scan_10@1e18、
  189 は出版済み scan_10@1e17 を引用)。
- S=1 側: pell60 (mult 集 {0,1,4,13,22,40,121,364,1093,9841} に対象 9 mult はいずれも不含、
  s_60 = 1.2e46 > 1e18 なので k<=60 で S=1 側は全域)。

## スコープ B: scan_10@1e18 (出版 ladder_scan.js 不改変)

対象: mult 99, 110, 154, 165, 198 の不在 1e17 → 1e18 (現行 absent<=1e17)。
pbound = (1e36+8)^(1/10) ≈ 3981 < TRIAL_BOUND 1e5 なので engine は不改変。
候補 ~1400、各候補 n <= 1e36 で p^10 除去後 cofactor <= 5e23、rho cap 内。
55/77 (1000z レーンの宣言行) は ladder_table 行を更新しない。
副産物ヒット (他 mult の maxf>=10 初出など) があれば README/log にのみ記録。

## ゲート計画

- 正コントロール (whale2): {21}@1.5e10 → 14749565021、{42}@2e11 → 158512925985、
  {126}@1e14 → whale6_hits_1e14_verified.txt の 3 スパン完全一致、
  {126,35,70}@1e15 → hits_1e15_all.txt の 22 行 (126×17, 70×3, 35×2) と完全一致
  (全アンカー一般化でも過剰ヒットが出ないことが出版 scan_6@1e15 との整合で確認される)。
- 負コントロール: {105,140,147,189}@1e15 → 0 ヒット (出版 scan_6@1e15 の不在と整合)。
- scan_10@1e18: ladder_scan 自身の G1-G4 ゲート + 出版済み hits_10@1e17 全行包含 (G7 単調性)
  + 再実行 byte-identical。
- ヒット検証: combo_verify_big.js (構成的 Z[√2] コンボ検証) + 独立因数分解 (Python)
  + 閉形式 mult 照合 + 再実行 byte-identical。

## 他レーンとの排他性

- 1000z (e68e5917): 同レーンが対象外として記録した mult 105/140/147/189/99 を本宣言で引き継ぐ。
  宣言済み mult {49,98,196,55,77,65,175,91} と scan_16@1e25 / scan_18@1e27 は触れない。
- 1100z caps レーン (K8289-K8292): caps m=4 行。disjoint。
- 0830z/0930z/0950z: scan_22+ 系 / scan_4 系。disjoint。
- 長期レーン n11 battery 群: 無関係。
- ladder_table.txt 行更新対象: 105, 140, 147, 189, 99, 110, 154, 165, 198 のみ。
  (他レーンが宣言した行は更新しない。)

## 仮番号

K8293 (whale2 全アンカー一般化 + f=2 系 mult 不在拡張)、K8294 (scan_10@1e18)。
K8289-K8292 は 1100z caps レーンが使用済み。push 直前に items 一覧で再確認し、
衝突時は無理せず次番号へ再採番する。

## 生成領域

README.md / research/knowledge/generated/ は編集しない。
check.py / build.py は未実行 (PC到達不可、標準開示)。
