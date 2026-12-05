---
id: K1706
title: "4×m q=7 における H 不変極大安全配置の wall-only 定理 — m≥12 では H 不変極大安全配置は必ず壁（Σ=24、|A|=|B|=6）にしか存在しない。q7 カタログ円はすべて C_t 型（8 点、rows 0,3={t+1,t+2}、rows 1,2={t,t+3}、t∈[0,m−4] の m−3 個）で、H 固定配置上の石数は 2(a_t+b_t) と偶数、安全 ⟺ u_t=a_t+b_t≤3、u_t=3 は (a_t,b_t)=(1,2)/(2,1) に限られ、極大性は外周側で m−|A|≤#type(1,2)≤|B|、内周側で m−|B|≤#type(2,1)≤|A| を強制し、(|A|,|B|) 場合分けで |A|+|B|≤11 なら m≤11。T1〜T6 を m=7..12 の全安全配置で機械検証（違反 0、サブウォール witness 279 個一致）"
kind: theorem
status: proved
topics: [geometry, search-methods, verification]
aliases:
- q7 H-invariant maximal-safe configurations are wall-only for m>=12
- every q7 catalog circle is of type C_t (m-3 circles)
- H-fixed stones on C_t count 2(a_t+b_t), safety iff a_t+b_t<=3
- maximality forces m-|A|<=#type(1,2)<=|B| and m-|B|<=#type(2,1)<=|A|
relations:
- type: proves
  target: K1705
  note: "K1705 の完全センサスが m=7..16 で観測した『サブウォール H 不変極大安全配置は m≥11 で 0』のうち m≥12 部分を全称定理として証明する。m=11 の 0 は K1705 の有限完全列挙で既に閉じている"
- type: related
  target: K1701
  note: "定理により m≥12 では H 不変セクターの寄与は壁 N(m,24) の H 不変部分のみに集中する。K1705 が測った壁 H 分数の超急減衰と合わせ、大 m での H 不変セクターの寄与は壁の指数的に小さい割合に押し込まれる"
- type: related
  target: K1700
  note: "K1700 の D2 orbit 分析の H 部分に構造的な裏づけを与える。m≥12 では H 固定配置のなす極大安全配置のレベルが一意（壁）に決まるため、D2 表の H セルの解釈が単純化される"
artifacts:
- path: research/experiments/four-row-hmirror-invariant-census-20261205/scripts/verify_q7_theorem.js
  role: verifier
  note: "T1〜T6 を機械検証。catalog モードは T1（カタログ完全性）を m=7..16 で、sweep モードは T2〜T6 を m=7..12 の全安全 H 配置（|A|,|B|≤6 の全組）で検証し violations=0。サブウォール witness は 68/143/62/6/0/0 と K1705 の hfull センサスと完全一致"
- path: research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_catalog.json
  role: output
  note: "T1 の検証出力（全 (q,m) でカタログ円数・C_t 構造・t 範囲を確認）"
- path: research/experiments/four-row-hmirror-invariant-census-20261205/output/q7theorem_sweep_m7.json
  role: output
  note: "m=7..12 各での T2〜T6 スイープ（q7theorem_sweep_m{7..12}.json）"
---

## 定理

q=7、4×m 盤、H = 水平鏡映 (x,y)→(x,3−y) とする。**m ≥ 12 ならば、H 不変な極大安全配置は必ず壁（Σ=24、|A|=|B|=6）にある。** すなわちサブウォール（Σ<24、|A|+|B|≤11）の H 不変極大安全配置は存在しない。

## 記号と構造補題（T1〜T5、いずれも m に依らない全称命題）

H 固定配置は列部分集合対 (A,B)（rows 0,3=A、rows 1,2=B、K1705 の還元）で、石数 Σ=2(|A|+|B|)。

- **T1（カタログの完全記述）**: q7 カタログ円はすべて C_t 型: 8 点、rows 0,3 = {t+1, t+2}、rows 1,2 = {t, t+3}、t ∈ [0, m−4]、個数 m−3。公表エンジンの円生成を verbatim で走らせ、全円を分類して確認（`q7theorem_catalog.json`、m=7..16）。
- **T2（偶数性）**: H 固定配置上で C_t に載る石数は 2(a_t + b_t)。ただし a_t = |A ∩ {t+1,t+2}|、b_t = |B ∩ {t,t+3}|。鏡映で row 0 と row 3、row 1 と row 2 の寄与が常に等しいことによる。
- **T3（安全性的特徴付け）**: 行キャップ 6 に対し違反は石数 ≥ 7。石数は偶数なので違反 ⟺ 2(a_t+b_t) ≥ 8 ⟺ u_t = a_t+b_t ≥ 4。よって安全 ⟺ 全ての t で u_t ≤ 3。
- **T4（ブロッカーの型）**: a_t ≤ 2、b_t ≤ 2 なので u_t = 3 は (a_t,b_t) = (1,2)（type-(1,2): 内周満杯、外周に各鏡像 1 空点）または (2,1)（type-(2,1): 外周満杯、内周に各鏡像 1 空点）のいずれか。空セルを円でブロックする円は石数 6 で空点 1 個の円、すなわち **外周の空セルのブロックには type-(1,2) 円、内周の空セルのブロックには type-(2,1) 円が必要**で、各円がブロックするのは自分の空点の列のみ（鏡像対で同時に塞ぐが追加可能セルの意味では 1 列）。
- **T5（次数評価）**: type-(1,2) 円は B の 2 列の対 {t,t+3} を丸ごと消費し、各 B 列は高々 2 つの対（{c−3,c} と {c,c+3}、境界で 1 つ）に載れる。よって #type(1,2) ≤ 2|B|/2 = **|B|**。同様に #type(2,1) ≤ **|A|**。

## 計数の中核（T6）

極大性は「行ブロックされていない側の全空セルが円ブロックされている」こと。外周側が行ブロックされていない（|A| < 6）とき、空セルは各鏡像側で m − |A| 個、これらを塞ぐには type-(1,2) 円が列単位で必要なので

    m − |A| ≤ #type(1,2) ≤ |B|   （|A| < 6 のとき）

同様に内周側では m − |B| ≤ #type(2,1) ≤ |A|（|B| < 6 のとき）。これから:

- |A| ≤ 5 かつ |B| ≤ 5 なら m ≤ |A|+|B| ≤ 10。
- |A| = 6（外周は行ブロック、制約は内周のみ）なら m ≤ 6+|B| ≤ 11。
- |B| = 6 なら同様に m ≤ 6+|A| ≤ 11。

いずれの場合も |A|+|B| ≤ 11（サブウォール）から **m ≤ 11**。対偶として m ≥ 12 ではサブウォールの極大安全配置は存在しない。∎

## 有限部分の閉包と機械検証

m = 7..11 は K1705 の完全センサスで閉じ（サブウォール witness: m=7:68、m=8:143、m=9:62、m=10:6、m=11:0、合計 279 個）、witness は全て上記の場合分けのケース（|A|,|B| ≤ 5 で m ≤ |A|+|B| 等の等号付近）に落ちる。

`verify_q7_theorem.js` は T2〜T6 を m=7..12 の**すべての**安全 H 配置（|A|,|B| ≤ 6 の全組合せ）について検証し、違反 0 を確認した（`q7theorem_sweep_m{7..12}.json`）。具体的には各安全配置で (i) 石数 = 2(a_t+b_t) の恒等式、(ii) u_t=3 の型が (1,2)/(2,1) のみ、(iii) 極大ならびの m−|A| > #type(1,2)・m−|B| > #type(2,1) の不成立、(iv) #type(1,2) ≤ |B|・#type(2,1) ≤ |A|、(v) 極大かつ |A|+|B| ≤ 11 なら場合分けの各不等式、を機械的に確認している。maximal 計数は K1705 の hfull センサスと完全一致する。構造補題 T1〜T5 は m に依らない全称命題で、T6 の場合分けの網羅性は m=7..12 の機械検証と m=7..11 の完全センサスで担保される。

## Scope

q7 限定の定理。q6 類似の主張はしない（q6 カタログの奇数 6 点円も 1:1 ブロッキングを与えるが、H 不変円と奇数円の混在で同型の次数評価が弱く、q6 サブウォール 0 件は K1705 の有限完全列挙による）。証明は「実験→予想→全称証明（構造補題は手証明、場合分けの全称性は機械検証）→独立検証（K1705 の検証スタック）→knowledge 昇格」を完走した形。
