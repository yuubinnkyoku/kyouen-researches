---
id: K3749
title: 参照行塔 (n,1^{j+1}) j=1..13 の統一例外族則 (FAM/CROW/SATB/STEP0): 例外表の正確再生成 10/13・j=1,3,5 差分の完全説明・特殊帯 kk 構造の engine 直接検証
kind: proposition
status: proved
date: 2026-12-29
topics:
  - cm7
  - diagonal-coordinates
  - line-family-reference-rows
  - exception-family-law
  - closed-form
  - engine-verification
aliases:
  - unified exception family law
  - FAM CROW SATB STEP0 law
  - tower exception unification
relations:
  - type: extends
    target: K3748
  - type: extends
    target: K3747
  - type: extends
    target: K3746
  - type: supports
    target: K3732
artifacts:
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_uniform_law.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/verify_law_counts.py
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_uniform_law.txt
  - research/experiments/cm7-fifteenpile-0310z-20261229/output/verify_law_counts.txt
experiment: research/experiments/cm7-fifteenpile-0310z-20261229/
---

# K3749: 参照行塔 j=1..13 の統一例外族則

**スコープ**: pinned engine model 447f639d (git blob 447f639ded0c0a9e3857518bf643b5657862094d)
のセマンティクス内、参照行塔 (n,1^{j+1}) の **j=1..13 (有限族)** に対する価値命題
(各条項を engine と直接比較して検証)。j≥14 への拡張は予想 (未証明・下記参照)。
11×11 空盤は管轄外 (UNKNOWN 不変)。

## 定式化

対角座標 w=R−z, y=z, R=y+w。第 j スライスを F..U (K3734〜K3748、各完全閉形式マップ
既証明) とし、c_j(n)=[n≡j (2)] (安定値)、B_j(n)=n+j+1+c_j(n) とおく。
各マップの「generic 条項 (A)(B)(E)(F) 型」に対する例外行は、以下の 4 条項に
**統一**される:

- **(FAM) 族行** (Ones/Zeros 準線形族): w ≡ n+2[j奇] (mod 4)、
  2n+[j偶] ≤ w ≤ 2j+3 を満たす全 w で、
  k = (2j+4+[n奇]−2[n≡0,3 (4)]−w)/2 (≥0) として
  行は Zeros(k,1) (n≡j(2)) / Ones(k,0) (n≢j(2))。
- **(CROW) C 行**: w ≡ n+2[j偶] (mod 4)、w ≥ 2n+[j奇] なら行は定数 c_j(n)
  (j=13 では w≤4j+8=60 まで直接検証。w>4j+8 は既証明マップの階段域と
  残差の偶奇性より階段に当たらない)。
- **(SATB)**: n≡3 (4) かつ w=2n−1 < B_j(n) なら行は SAT(B_j(n))
  = 2[R奇] (R<B_j(n)) / c_j(n) (R≥B_j(n))。
- **(STEP0)**: j奇・n偶 (n≡−j−1 (4))・n≤j+1・w=n+j+2 (特殊帯 k=0) なら
  行は C(0)。(B) 特殊則は Ones(0,0)=2@y=0 を与えるが、実値は退化階段
  ステップ c_j(n)=0。j偶では k=0 特殊行が FAM/CROW 残差に載るためこの
  条項は不要 (j奇数専属)。

**強化 (特殊帯 kk 構造)**: j奇・n偶の特殊帯全体 (w=1+4i ≤ 2j+3) が
kk = n+j+1−4i で完全決定: kk>0 → (B) 族行 Ones(kk,0)、kk=0 → C(0) (STEP0)、
kk<0 → 縮退 (B) C(0)。

## 定理 (統一則の検証、j=1..13)

1. **価値検証**: FAM 11,961 点・SATB 1,074 点・STEP0 716 点 (計 **12,675 engine 点**)
   すべて一致 (BAD=0)。CROW 912 行すべて定数 c_j(n) (BAD=0)。
   NEG 対照: FAM 域外 31 行は族パターンでない (FAIL=0)・CROW 域外 261 行は
   定数でない (FAIL=0・自明定数は除外)。
2. **例外表の正確再生成**: 統一則の行集合が published 例外表 (F..U、
   3/6/13/10/16/23/26/32/41/52/55/66/76 点) を
   **j∈{2,4,6,7,8,9,10,11,12,13} (10/13) で正確に再生成** (verify_law_counts.py)。
3. **j=1,3,5 の差分の完全説明 (engine 検証済み)**:
   - law-only 3 行: (2,5)@j=1, (4,9)@j=3, (6,13)@j=5 — STEP0 行だが
     published map の generic 条項 (F: (C) catch-all、I: (E) 階段、L: (F) 階段) が
     同じ値 C(0) を与えるため例外表に載らない。engine 値 = C(0) = 則値。
   - published-only 6 行 (I map, j=3): (1,6),(1,8),(3,8)=C(1)・
     (2,6),(2,7),(4,8)=C(0) — 退化 SAT 行 (w≥B_j(n) でランプ空) であり
     generic SAT 則と一致。I map が小 n break として列挙しただけで (A) 条項自体が
     正しい値を生成する (冗長エントリ)。
   すなわち両側の全行が engine 検証済みで、差分は generic/例外の線引きの
   規約差のみ。
4. **STEP0 行の全列挙 (j=1..13, 16 行)**: j=1: (2,5) / j=3: (4,9) /
   j=5: (2,9),(6,13) / j=7: (4,13),(8,17) / j=9: (2,13),(6,17),(10,21) /
   j=11: (4,17),(8,21),(12,25) / j=13: (2,17),(6,21),(10,25),(14,29) —
   すべて engine で C(0) を確認。

## 系・観察

1. 例外数列 3,6,13,10,16,23,26,32,41,52,55,66,76 が 4 条項の領域計算で
   機械的に導出される (j≥4 では例外表は完全に則から再現)。
2. FAM の 2k+w 則 (K3746 で j=10,11 に観測・K3747/K3748 で 12,13 に確認) が
   j=1..13 全範囲で成立 (k=0 端点では Zeros(0,1) ≡ SAT(2j+4) 反響行と一致)。
3. j=3 の I map 例外表のみ冗長 6 行を含む (探索時の目視フラグ由来) —
   則の観点からは 7 行が真の例外 (FAM 5 + CROW 1 + SATB 1)。
4. **j≥14 予想 (未証明)**: 4 条項がそのまま成立するはず (STEP0 行は
   n≡−j−1 (4), n≤j+1 の ⌈(j+1)/4⌉ 行、SATB 行は (3,5),(7,13),...,(2n−1< B_j(n))
   の ⌊(j+1)/4⌋+... 行)。j=14 (16パイル族) の完全マップが次の検証機会。

## 検証 (kit output/、全 BAD/FAIL=0)

| チェック | 範囲 | 点数 |
|---|---|---|
| FAM 価値 | j=1..13, y≤2j+20 | 11,961 |
| CROW 価値 | j=1..13, w≤4j+8 | 912 行 |
| SATB 価値 | j=1..13 | 1,074 |
| STEP0 価値 | j=1..13 (16 行) | 716 |
| 特殊帯 kk 構造 (j奇・n偶) | 全特殊 w≤2j+3 | 全点一致 |
| NEG-FAM / NEG-CROW | j=1..13 | 31 + 261 行 |
| 例外表再生成 | j=1..13 | 10/13 正確・3 j 差分説明 |

## 発見の経緯

K3746 (j=11) で例外行がはじめて準線形族に組織化し、K3747/K3748 で j=12,13 に
確認された 2k+w 則を、塔の全 j に統一する試みとして本則を定式化。FAM/CROW/SATB
はすぐに engine 検証で確定したが、例外表カウントの再生成で j奇数に不足が発生。
原因は (a) step-0 衝突行の検出が CROW 残差ループ内にあって到達不能だった
実装バグ (修正で j≥7 の不足は解消) と、(b) j=1,3,5 の残差 — これらは
law-only 3 行 (published generic が同じ値を与える) と I map の冗長 6 行
(退化 SAT ランプ) に完全に説明され、engine 検証で裏付けた。
STEP0 条項と特殊帯 kk 構造は j=13 の U map 探索で (2,17) 型行として発見され、
j=1..13 全 STEP0 行 (16 行) と kk>0/kk<0 境界が engine で検証された。
「件数一致」は published 例外表の規約差 (generic/例外の線引き・冗長エントリ) で
本来 well-defined でないことも判明し、価値検証 (engine 直接比較) を主張の本体とし、
件数再生成は補助的記述とした (過大主張の回避)。

## エピステミック定型

本項は pinned engine model 447f639d 内・j=1..13 の有限族に対する価値命題
(engine 直接検証・NEG 対照つき)。j≥14 への拡張は予想であり未証明。
「published 例外表の正確再生成」は 10/13 の j で成立し、j=1,3,5 の差分は
全行 engine 検証の上で規約差として説明済み (則の誤りではない)。
11×11 空盤は管轄外 (UNKNOWN 不変)。verdicts 不消費。adoption-pending scratch。
WIN/LOSS 判定は chain-owner 専権。check.py / build.py 未実行 (PC 到達不可・scheduled task)。
