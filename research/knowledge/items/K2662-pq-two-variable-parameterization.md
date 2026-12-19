---
id: K2662
title: "定理 TPQ1（PQ族 m=pq の rung 構造: |B| = 18・rung 5 本 {0, x1..x4} の陽パラメータ化・u 一般化 (m=pqu)・手証明+機械検証 210/210・拡張 10731 単位）+ 定理 TPQ2（2変数還元: 正規化座標 (xi/m, Hi/m) = (sin θi, |cos θi|)、θ ∈ {0, 2φ1, 2φ2, 2φ1+2φ2, |2φ1−2φ2|}・W/m, D/m は (t1,t2)=(A/B,C/D) のみの有理関数・t↔1/t 不変）+ 定理 W（span_rot(S) ≥ span(S) の点ごと成立・R0 の強化・等号は複合45°楔）+ 予想 C(PQ)（failure ⟺ 対称ペア部分集合 S(a,4), a=1,2,3 のいずれかが witness・210+500+14280+10731 点で反例なし）+ failure 領域境界曲線の特定（E1: tan(2φmax)=3tan(2φmin) ⟺ 2x4=x3・E2: 2x_min=x_max+x4・E3: 2x_min=x3・E2/E3 切替点 s1x=0.689017 (t²=(3+8√6)/25)・帯 tip 0.838921・コーナー 2x3=x_max・rung 0 を含まない最初の winner アーキタイプ {(x1,h1),(x2,h2),(±x3,h3),(x4,h4)}）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
- pq-family
relations:
- type: depends_on
  target: K2645
  note: PQ 族の予備観察（n=18・rung 5 本・27/210 failure）と記号（W/D/gap/failure・rung・R0）を引用。本項はそのパラメータ化・判定予想・領域構造の昇格
- type: related
  target: K2623
  note: failure ⟹ W ≡ 0 mod 8 の必要条件は PQ 族でも支持（拡張 census 1635 failure すべて W ≡ 0 mod 8・mod 16 は {0: 805, 8: 830} で k=3 と同じく mod 16 強化は拡張しない）
- type: related
  target: K2646
  note: C3 の全称機械証明（セル完全列挙）が PQ 族の C(PQ) 全称証明の手法モデル。PQ は 2 変数 (t1,t2) なので証明空間は 2 次元セル分割になる
artifacts:
- path: research/experiments/pq-param-0930z-20261219/proof.md
  role: proof
  note: TPQ1（Z[i] 分解の骨格+機械検証への委譲）・TPQ2・定理 W・rung 順序補題・C(PQ) と領域構造の定式化と検証状況
- path: research/experiments/pq-param-0930z-20261219/scripts/spanmin.py
  role: enumeration
  note: 高速 exact min-span（extreme-pair + y-window・自己テスト内蔵・brute force と 360 ケース一致）
- path: research/experiments/pq-param-0930z-20261219/scripts/pqkit.py
  role: verification
  note: 統合検証（census 210 + TPQ1 独立列挙一致 + u=3,7,21 + TPQ2 厳密 210/210 + C(PQ) 210+500+14280 + 拡張 census 10731・決定的約23秒）
- path: research/experiments/pq-param-0930z-20261219/scripts/pqedge.py
  role: verification
  note: 境界曲線特定（二分 ~1e-12 + E1/E2/E3/コーナーの閉形式一致・切替点・tip）
- path: research/experiments/pq-param-0930z-20261219/outputs/pqcensus.jsonl
  role: data
  note: census 210 単位の厳密レコード（W/D/gap/failure/meta(t1,t2)/tpq1/winner）
- path: research/experiments/pq-param-0930z-20261219/outputs/pqkit.log
  role: data
  note: 統合検証ログ（PQKIT OK）
- path: research/experiments/pq-param-0930z-20261219/outputs/pqedge.log
  role: data
  note: 境界特定ログ（17+4 スライスの閉形式一致表）
- path: research/log/2026-12-19-pq-param-0930z.md
  role: log
  note: セッション記録（t≥1 正規化バグの発見と修正・環境リセット再構築で全数値再現・次回レジューム）
---

# K2662: PQ族 (m = pq) の2変数パラメータ化・予想 C(PQ)・failure 領域の境界曲線

## 主張

**定理 TPQ1（全称・手証明+機械検証）**: m = pq（p, q は異なる 1 mod 4 素数、
p = A²+B²、q = C²+D²、A>B≥1, C>D≥1、各ペア偶奇逆）のとき
|B(m)| = 18 で、rung はちょうど 5 本 {0, x₁, x₂, x₃, x₄}（各列 2 点）:
c1 = A²−B²（奇）, d1 = 2AB（≡0 mod 4）, c2 = C²−D², d2 = 2CD として

- x₁ = d1·q（H₁ = c1·q）、x₂ = d2·p（H₂ = c2·p）
- x₃ = c1d2 + d1c2（H₃ = |c1c2 − d1d2|）
- x₄ = |d1c2 − c1d2|（H₄ = c1c2 + d1d2）
- x = 0（H₀ = pq）

m = pqu（u は 3 mod 4 素数の積）でも全座標が u 倍になるだけで
rung 本数・正規化座標は不変（u = 3, 7, 21 で厳密検証）。

**定理 TPQ2（全称）**: 正規化すると
(xi/m, Hi/m) = (sin θi, |cos θi|)、
θ ∈ {0, 2φ1, 2φ2, 2φ1+2φ2, |2φ1−2φ2|}（φ1 = arg(A+iB), φ2 = arg(C+iD)）。
W/m, D/m は (t1, t2) = (A/B, C/D) のみの有理関数（sin2φ = 2t/(1+t²) 等）。
各変数独立の t ↔ 1/t は failure を保存（正準形は t ≥ 1）。

**定理 W（全称・任意点集合）**: u = x−y, v = x+y の回転座標で
span_rot(S) ≥ span(S) が任意の部分集合 S で点ごと成立（x = (u+v)/2,
y = (v−u)/2）。R0（gap = D−W ≥ 0）の強化。等号は複合45°楔条件。

**rung 順序補題**: x₄ < x₁ かつ x₄ < x₃ が常に成立（sin の単調性）。

**予想 C(PQ)（未証明・厳密検証済み）**: failure ⟺ 3つの対称部分集合
S(a,4) = {(0,1), (±xa, ha), (±x4, h4)}（a = 1,2,3）のいずれかが
span(S) = W かつ span_rot(S) = span(S) を満たす。
閉形式: span(S(a,b)) = max(2max(xa,xb), 1−min(ha,hb))、
span_rot(S(a,b)) = max(Pa,Pb) + max(Qa,Qb)（P = x+h, Q = x−h。
この形式では u-range = v-range が常に成立）。

**failure 領域の構造（(s1,s2) = (sin2φ1, sin2φ2) 単位正方形・s1↔s2 対称・2成分）**:

1. 比率バンド（s2/s1 ∈ 約 [1/3, 2/3] と鏡像・witness (2,4)/(1,4)）:
   - 下端 E1: tan(2φmax) = 3·tan(2φmin) ⟺ 2x₄ = x₃（17スライス9桁一致）
   - 上端: E2: 2x_min = x_max + x₄（s1 ≤ 0.689017・13スライス）→
     E3: 2x_min = x₃（0.689017 ≤ s1 ≲ 0.81・3スライス）→ killer 曲線
   - E2/E3 切替点: s1x = 0.689017…（t² = (3+8√6)/25・12桁数値一致）
   - 帯 tip: s1 = 0.838921（数値）。killer 部分集合
     {(x1,h1),(x2,h2),(±x3,h3),(x4,h4)} は rung 0 を含まない最初の
     winner アーキタイプ
2. コーナー楔（(1,1) 近傍・witness (3,4)）: 境界 2x₃ = x_max
   （4スライス9桁一致）・s2=1 辺と s1 = 2/√5 で接触
3. 小角漸近: 帯 ⟺ tan(2φ) 比 ∈ [3/2, 3]

**統計（拡張 census・p<q≤2000・10731 単位）**: failure 1635 件 (15.24%)、
すべて W ≡ 0 mod 8（mod 16 は 0: 805, 8: 830）。witness ペア分布
{3,4}: 612、{2,4}: 517、{1,4}: 506。

## 対象範囲

TPQ1/TPQ2/定理W/rung 補題はすべての PQ クラス（p, q, u 上限なし）について
全称（手証明）。C(PQ) は予想: 反例は 210（厳密整数 census）+ 500
（乱数有理点・うち63は brute-force 交叉検証）+ 14280（float grid）+ 10731
（拡張 census）点でなし。境界曲線の特定は数値的二分（~1e-12）と
閉形式の一致（9〜12桁）によるもので、曲線の代数的同値
（E1 ⟺ 2x₄=x₃ ⟺ tan比=3 など）は手計算で確認。

## 現在の根拠

- TPQ1: 手証明（m² の Z[i] 分解 (A±iB)²(C±iD)² の9クラス分類+単位回転の
  偶奇選択）+ 機械検証（p<q≤200 全210単位で独立 Gaussian 列挙と
  rung 表が厳密一致・u=3,7,21 のスケーリング 9/9）。
- TPQ2: 手証明（倍角公式）+ 機械検証（210/210 で W_model·m == W_census
  が厳密分数一致）。
- 定理 W: 手証明（座標の線形結合による不等式）。
- C(PQ): pqkit.py の 4 重検証（上記）。決定的・2回実行で byte 一致。
- 境界: pqedge.py（二分+閉形式）。E2/E3 切替点の闭形式 t² = (3+8√6)/25 は
  25t⁴−6t²−15 = 0 から導出し数値一致。

## 限界

- C(PQ) は未証明（winner アーキタイプ分類の一般証明が欠けている）。
  K2646 の C3 証明方式（2 変数セル完全列挙）が次段階の候補。
- killer 曲線（帯上端 s1 ≳ 0.81）と tip 0.838921 の代数的特徴づけは未完了。
- 境界曲線の等式は数値的一致（9〜12桁）で、Sturm 級の厳密認証は未実施
  （k7bounds/k8bounds 方式が適用可能）。
- Lean 形式化は未実施。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。
