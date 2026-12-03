---
id: K1431
title: "PG(2,9) 完全6-arc の setwise PGL(3,9)-安定化群は A5 に同型 (位数60・census {1:1,2:15,3:20,5:24}・推移的次数6作用・点安定化群 D5・位数5の元はすべて (5,1) 型・単純) ・ PG(2,8) 完全6-arc の安定化群は S4 (位数24・census {1:1,2:9,3:8,4:6}・正規部分群 {1,4,12,24})"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- 定理A [PROVEN]: PG(2,9) 完全6-arc の setwise 安定化群 ≅ A5。S6 全720順列 × frame-projectivity (4点で一意) の全数列挙は kernel補題 (3非共線点固定→スカラー・一般位置4点目→恒等) で忠実次数6作用の全単射列挙
- census ちょうど {1:1, 2:15, 3:20, 5:24} (位数≥6の元ゼロ)・推移的・点安定化群は位数10・対合5 → D5・位数5の元はすべて cycle型 (5,1)
- 部分群59個を機械列挙・正規部分群は位数 {1,60} のみ → 位数60の単純群 → A5 (標準定理「位数60の単純群はA5」の引用)
- 定理B [PROVEN]: PG(2,8) 完全6-arc の setwise 安定化群 ≅ S4 (census {1:1, 2:9, 3:8, 4:6}・正規部分群位数 {1,4,12,24} = V4・A4・S4)
- 系 [EXHAUSTIVE]: frame を含む完全6-arc は q=9 でちょうど6個・q=8 でちょうど45個 = 3軌道×15 (canon-set 分類で3類×15を直接確認、K1430 の q=8 完全3軌道の frame 水準再検証)。q=9 の6 witness arc は全て同一 census (共役)
relations:
- type: extends
  target: K1430
  note: K1430/K1430 addendum の「安定化群位数60 (q=9)・3軌道×stab24 (q=8)・単一軌道」の未同定だった同型類型を確定。frame-incidence 6/45 と pg9_single_orbit.json 6-arc リスト較正も再現。
- type: related
  target: K1424
  note: 完全cap↔PG完全arc対応を経て AG 側の完全6-cap (AG(2,8) 959,616 = K1429) の安定化群情報にも接続。
artifacts:
- path: research/experiments/ag2q-pg9-complete-6arc-stabilizer-isomorphism-20261129/PROOF.md
  role: proof
  note: 定理A/B・kernel補題・A5/S4識別 (標準定理の引用箇所)・frame-incidence・宣言偏差ゼロ・開発バグ3件の開示
- path: research/experiments/ag2q-pg9-complete-6arc-stabilizer-isomorphism-20261129/out/stab_identify.json
  role: data
  note: 主実装 14 checks (census・推移性・D5・(5,1)・正規部分群・共役・45=3×15)
- path: research/experiments/ag2q-pg9-complete-6arc-stabilizer-isomorphism-20261129/out/verify_independent.json
  role: data
  note: 独立検証器 6 checks (別GF実装・別frame-projectivity構成で全数値一致)
- path: research/experiments/ag2q-pg9-complete-6arc-stabilizer-isomorphism-20261129/MANIFEST.json
  role: data
  note: 11ファイルsha256ピン・fetch-back byte-exact
scope: 列挙・census・推移性・正規部分群・frame-incidence は q=9/q=8 の有限全数 [EXHAUSTIVE]。「位数60の単純群はA5」「位数24でV4・A4が正規で商S3の群はS4」は標準定理の引用 (本キットでは再証明しない)。K1430 の 707,616個・単一軌道・位数60 は出版前提 (orbit-stabilizer 整数除算と frame-incidence で整合再確認)。一般qの完全6-arc安定化群の型は未決定。
evidence: '二重独立実装 (表算術GF+13未知数線形系 vs 桁ごと多項式環+Cramer随伴構成) 全数値一致。行列計数 (K1430 setwise_stab_order) とも一致 (60/60・24/24)。較正: K1430出版 pg9_single_orbit.json 6-arc リスト集合一致。3回実行 byte-identical・14+6 checks ALL PASS・宣言 (5e6df2e2) からの偏差ゼロ。kit fetch-back 11/11 byte-exact。'
---

# PG(2,9) 完全6-arc 安定化群の同型類型 (A5) と PG(2,8) (S4)

## 主張

1. **定理A [PROVEN]**: PG(2,9) の完全6-arc の setwise PGL(3,9)-安定化群は
   A5 に同型。元の位数census はちょうど {1:1, 2:15, 3:20, 5:24}、6点への作用は
   推移的 (A5 の次数6推移的作用 = Sylow-5部分群への作用)、点安定化群は D5、
   位数5の元はすべて (5,1) 型、正規部分群は自明群と全群のみ (機械列挙)。
   列挙の完全性は kernel補題 (3非共線点を固定する射影変換はスカラー、
   一般位置の4点目で恒等) により、S6 全順列に対する frame-projectivity 検査が
   安定化群の全単射列挙になることから従う。
2. **定理B [PROVEN]**: PG(2,8) の完全6-arc の setwise 安定化群は S4 に同型
   (census {1:1, 2:9, 3:8, 4:6}・正規部分群位数 {1,4,12,24})。
3. **系 [EXHAUSTIVE]**: frame を含む完全6-arc は q=9 で6個・q=8 で45個
   (= 3軌道×15、canon-set 分類で直接確認)。

## 限界

- 「位数60の単純群は A5」「当該位数24群は S4」は標準定理の引用であり、本キットでは
  再証明しない (機械部分は全数検証済み)。
- 一般qの完全6-arc 安定化群の型・A5 作用の幾何学的構成 (PG(2,9) の
  icosahedral 配置との関係) は未決定。
- q≥16 では完全6-arc が存在しない (K1430) ので本結果は q≤9 で完結。

## ステータス

宣言 (commit 5e6df2e2・HEAD pin b74d313c) からの偏差ゼロ。開発バグ3件
(独立検証器) は PROOF.md に開示。標準11×11空盤・19 roots・二石root・第三手・S2・
全closure class は全時点 UNKNOWN・verdict不消費。
