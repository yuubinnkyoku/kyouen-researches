# 33m capacity curve (m=1..19) — 真の安定化長 m\*(3,3) = 15 の確定

Date: 2026-12-11 (fast lane session, 22:33Z–)
Game: q=4 曲線ゲーム on B(3,3,m) = {0,1,2}²×{0..m−1}（9縦列・列容量3・箱容量27）。
4点の共円または共線を禁止。capacity(3,3,m) = 安全集合の最大サイズ。

## 主結果

**capacity(3,3,m) = 27 ⟺ m ≥ 15。真の安定化長 m\*(3,3) = 15。**

完全な容量曲線（全ての値が確定・上限と下限の両方に根拠付き）:

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15+ |
|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|-----|
| capacity | 5 | 8 | 10 | 13 | 15 | 16 | 18 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

閉形式: **m ≥ 8 で capacity(3,3,m) = min(27, m+12)**。m=1..7 は例外
（5,8,10,13,15,16,18）。m=4 の値 13 は K1922 の出版値と一致（較正）。

## 上限の構造（ペア和予算補題・全称・紙証明）

**補題（任意の安全集合 S ⊆ B(a,b,m)）**: 同一列内の石の順序対から高さ和
z₁+z₂ への写像は単射で、値は [1, 2m−3] に収まる。よって
**Σᵢ C(kᵢ,2) ≤ 2m−3**（kᵢ = 列 i の石数）。

証明: 和が等しい2つの相異なるペアについて、(i) 同一列内なら4個の相異なる
石が同一縦直線上に乗る（4点共線・禁止）。(ii) 異なる列 c₁≠c₂ なら、
2本の平行縦線は常に共面で、|AC|² = d²+(z₃−z₁)² = d²+(z₄−z₂)² = |BD|²
（z₁+z₂=z₃+z₄ より z₄−z₂=z₁−z₃）で二等辺台形、ゆえに4点共円（禁止）。
和の範囲は min = 0+1 = 1、max = (m−2)+(m−1) = 2m−3。

**系（飽和閾値の閉形式）**: 列数 C = ab、各列容量 3（4点縦共線のため
q=4では常に3）の箱で、列満杯 3ab 点には 3ab 個の相異なるペア和が必要:
**m_sat ≥ ceil((3ab+3)/2)**。
- (2,2): ceil(15/2) = 8 — K1928 の容量12飽和閾値 m≥8 と厳密一致
- (2,3): ceil(21/2) = 11 — K1744 の min(m+7,18) の飽和点 m=11 と厳密一致
- (3,3): ceil(30/2) = 15 — 本キットの m\* = 15 と厳密一致（下限は証人）

**m=8..15 では予算が厳密にタイト**: 最適証人は 2m−3 個のペア和値を
ちょうどすべて1回ずつ使用する（budget-perfect）。m=1..7 では予算上界
（9,10,11,14,16,18,19）は達成されず、ギャップは完全列挙で閉じた。

## 下限（証人19個・全て独立検証済み）

output/witnesses/w{m}_{N}.json（m=1..19、N=capacity）。各証人について
全 C(N,4) 組を2つの独立幾何述語で完全検査し違反0:
(a) Ptolemy 等号（二乗距離の BigInt 厳密演算、共円⟺共線の次元非依存判定）
(b) 有理数外心 + 共面性（3点円の Cramer 解・有理数厳密比較）
→ output/witness_verification.log

## UNSAT（m=1..7 の上限）の方法と較正

capsearch2（output/../scripts/capsearch2.js）: 列プロファイル
(k₀..k₈, Σkᵢ=N, kᵢ≤3) の全列挙 × 各プロファイル内の高さ割当の完全探索。
刈り: P1 ペア和衝突（bitmask）、P2 quad 違反（max列インデックス）、
P3 前方 ban 伝播、P4 ペア和数予算、S3 可用高さ数、D4 列対称性による
プロファイル重複排除（SAT・UNSAT 両方で sound: 軌道の lex-min 代表のみ
探索すれば十分）。

較正と交差検証:
- m=2..5: capsearch2 = capsearch v1（独立実装）= bb_points（点単位 B&B 第3手法）
  = K1922 出版値 (3,3,4)=13
- m=1: capsearch2 = bb_points = 5
- v1 による UNSAT 交差確認: m=4 N=14・m=5 N=16・m=6 N=18・m=7 N=20
- 有理数述語 quads による end-to-end 再実行: m=6 N=17・m=7 N=19・m=7 N=20
  （ノード数完全一致 = quad 集合の同一性を再確認）
- quadgen の禁止組数は K1936 出版表と m=3..20 の全18値で一致

探索器のバグ履歴（全て発見・修正・文書化済み・output/search_log.json）:
bug1 P3 undo が ban をゼロクリア（過小制約・偽証人）、bug2 同列複数 undo
の順方向復元（過剰制約・見逃し。独立検証済み証人の DFS リプレイ計装で
発見）、bug3 m=1 で 2m−3=−1（P4 が全域刈り。bb_points の不一致で発見）。

## 再現手順

```sh
node scripts/quadgen.js <m> quads_<m>.json ptolemy   # 禁止組生成（~秒）
node scripts/capsearch2.js capacity <m> <maxsec>     # 容量探索（UNSATレベル込み）
node scripts/capsearch2.js single <m> <N> <sec> out.json
node scripts/verify_witness.js <m> out.json          # 両述語による全組検証
node scripts/bb_points.js <m>                        # 独立第3手法（m≤4に実用）
node scripts/capsearch.js single <m> <N> <sec>        # v1 参照実装
```

## 証明と有限計算の区別

- ペア和予算補題・飽和閾値の系・m≥8 の上限: **紙証明（全称）**。
- m=8..15 の下限: 明示証人の有限全検査（C(N,4)×2述語・違反0）。
- m=1..7 の上限: **有限完全列挙**（プロファイル全列挙+高さ割当完全探索。
  全実行 timeout なしで完走、探索ログは search_log.json）。
- m=16..19 の 27: 上限は自明（プロファイル最大 9×3）、下限は証人検証済み。
  m≥20 は K1942 定理1（本結果により ∀m≥15 に強化）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。

## ファイル

- scripts/: quadgen.js, capsearch2.js, capsearch.js (v1), verify_witness.js, bb_points.js
- output/capacity_curve.json: 機械可読な全結果（各値の上限・下限の出所付き）
- output/search_log.json: 全探索実行・交差検証・バグ履歴
- output/witness_verification.log: 19証人の検証結果
- output/witnesses/: w1_5.json .. w19_27.json
- MANIFEST-sha256.txt
