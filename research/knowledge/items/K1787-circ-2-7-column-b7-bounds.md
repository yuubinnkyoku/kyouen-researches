---
id: K1787
title: b=7 列の上界改善 K_circ(2,7,7) ≤ 24・K_circ(2,7,8) ≤ 26 (例外帯予算−1 の b=7 での上界確定)・K_circ(2,7,10) ≤ 29 (予算定理)、decide_2bm_v3 (lazy 列挙・有界キャッシュ・flush・較正 3 例完全一致・3.9-9.9 倍高速化)、b=7 カタログ 4 箱 (m=7..10) の 3 実装検証、witness 拡張探索の陰性 (b≤6 witness は小 perturbation では b=7 witness に拡張しない)
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, upper-bound, budget-theorem, decision-procedure, catalog-verification]
aliases: [b7 column upper bounds, decide v3 lazy enumeration, exception band b7 upper bounds, extend_witness negative, cat 2 7 10]
relations:
- type: depends_on
  target: K1755
  note: 予算定理・分類定理 (全称証明+機械検証済み) は decide v1/v2/v3 共通の前提。(2,7,10) ≤ 29 は予算定理 min(m+3b−2,6b) の直接適用
- type: depends_on
  target: K1759
  note: Y 軸対和予算 (全 3 軸対和補題の o=y インスタンス) は v2/v3 共通
- type: extends
  target: K1786
  note: b=6 列の決定法を b=7 に拡張。修正予想「m∈[b,b+2] は b≥5 で一律予算−1」の b=7 での上界側検証 (m=7: 24 = 25−1・m=8: 26 = 27−1)
- type: related
  target: K1757
  note: (2,5,m) 列の例外帯 (m=b+2 の (2,5,7)=19) と対照。b=7 の m=b+2 (m=9) の上界 27 は T=28 完全決定で得られるが本項では未完
artifacts:
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/decide_2bm_v3.js
  role: verifier
  note: v2 に探索空間を変えない 2 最適化 (lazy スライス列挙: slice-0 が空なら slice-1 を列挙せずスキップ・有界キャッシュ: heapUsed > CACHE_LIMIT_MB (default 500) で configCache 全消去) と v2f の witness flush を追加。較正: (2,6,6) T=21 は v2 と全カウンタ一致 (32.5s→6.4s)・(2,6,6) T=20 は 8 解と witness 配列を含め全フィールド一致 (496.5s→50.1s)・(2,7,7) T=25 は全カウンタ一致 (378.7s→97.7s)。空リストは pair 検査に寄与しないためカウンタ不変は構成による
- path: research/experiments/dimensional-circle-kyouen-20261206/scripts/extend_witness.js
  role: verifier
  note: 構成的下界探索: sub-box witness を super-box の exterior 点で拡張する完全列挙 (安全性: sub-box catalog は sub-box 内部の全 quad と一致し、sub-box 内部の非 base 点を含む quad は候補に含まれない点で完了不能、ゆえに exterior のみで完結する quad だけを検査すればよい)。2 語 32bit マスク・発見 witness は全カタログ再検査で自己検証。較正: (2,5,8) 21-witness + 1 点 → 既刊 (2,5,9) 22-witness (系統 2) を byte-exact 再現。--drop で base 点の交換も可
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_7_7_T25_v2.json
  role: data
  note: (2,7,7) T=25 完全決定 (v2): 0 解・complete (arrangements 364→182・pair_checks 104・378.7s)。K_circ(2,7,7) ≤ 24 (予算 25 = m+3b−3 の 1 下・m=b 例外帯の b=7 上界)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/cal_2_7_7_T25_v3.json
  role: data
  note: (2,7,7) T=25 の v3 再現: 全カウンタ一致 (97.7s)。v2 レポートの独立実装変種による再確認
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/cal_2_6_6_T21_v3.json
  role: data
  note: (2,6,6) T=21 の v3 較正: v2 出版レポート (decide_2_6_6_T21_v2.json・0 解) と全カウンタ一致 (32.5s→6.4s)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/cal_2_6_6_T20_v3.json
  role: data
  note: (2,6,6) T=20 の v3 較正: v2 出版レポート (8 解) と witness 配列を含め全フィールド一致 (496.5s→50.1s)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/decide_2_7_8_T27_v2.json
  role: data
  note: (2,7,8) T=27 完全決定 (v2): 0 解・complete (arrangements 14→7・pair_checks 8・350.7s)。K_circ(2,7,8) ≤ 26 (予算 27 = m+3b−2 の 1 下・m=b+1 例外帯の b=7 上界)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_2_7_10.json
  role: data
  note: b=7 m=10 カタログ (n=140・56,225 quads・box_catalog.js 13.8s)。本項で新規生成
- path: research/experiments/dimensional-circle-kyouen-20261206/output/catverify/cat_2_7_10_full.json
  role: data
  note: (2,7,10) カタログの第 3 実装検証 (catalog_verify_full.js): 全 C(140,4) = 15,329,615 サブセット・missing 0・extra 0・MATCH
- path: research/experiments/dimensional-circle-kyouen-20261206/output/cat_check_2_7_10.json
  role: data
  note: (2,7,10) カタログの Python/Fraction 独立全数照合 (catalog_check.py): 15,329,615 サブセット・双方向一致 (only_in_python=0・only_in_catalog=0・sets_equal=true)。b=7 カタログ 4 箱 (m=7,8,9,10) はすべて 3 実装検証済み (m=7,8,9 は前セッション実施分を本項で確認)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_7_24.json
  role: data
  note: 拡張探索の陰性 (1): (2,6,7) 22 点 witness 9 系統 + 2 exterior 点 (C(14,2)=91) はすべて不成立。--drop 1 (+3 exterior) も 9 系統すべて不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_8_26.json
  role: data
  note: 拡張探索の陰性 (2): (2,6,8) 23 点 witness 531 系統 + 3 exterior 点 (C(16,3)=560・計 296,760 候補) はすべて不成立。--drop 1 も 531 系統すべて不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_9_27.json
  role: data
  note: 拡張探索の陰性 (3): (2,6,9) 25 点 witness 11 系統 + 2 exterior 点はすべて不成立 (--drop 1 も)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_10_29.json
  role: data
  note: 拡張探索の陰性 (4): (2,6,9) 25 点 witness 11 系統 + 4 exterior 点 (C(32,4)=35,960) はすべて不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_7_24_b57.json
  role: data
  note: 拡張探索の陰性 (5): (2,5,7) 19 点 witness を base とする (2,7,7) T=24 拡張は不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_7_24_b66.json
  role: data
  note: 拡張探索の陰性 (6): (2,6,6) 20 点 witness 8 系統を base とする (2,7,7) T=24 拡張は不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_7_24_d1.json
  role: data
  note: 拡張探索の陰性 (7): (2,6,7) 22 点 witness 9 系統の --drop 1 (base 1 点交換 + 3 exterior 点) も不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_8_26_d1.json
  role: data
  note: 拡張探索の陰性 (8): (2,6,8) 23 点 witness 531 系統の --drop 1 も不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/decide/ext_2_7_9_27_d1.json
  role: data
  note: 拡張探索の陰性 (9): (2,6,9) 25 点 witness 11 系統の --drop 1 も不成立
- path: research/experiments/dimensional-circle-kyouen-20261206/output/greedy_2_7_7_24c.json
  role: data
  note: (2,7,7) 下界 witness 23 点 (greedy 決定論 PRNG・seed 31337・400k restarts・全カタログ内部再検査つき)。T=24 は 7 seed × 計 2.8M restarts (best 22×5・23×2) で未到達
- path: research/experiments/dimensional-circle-kyouen-20261206/output/greedy_2_7_8_26.json
  role: data
  note: (2,7,8) 下界 witness 24 点 (seed 777・400k restarts)。T=26 は 3 seed × 計 1.2M restarts で未到達 (best 24)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/greedy_2_7_9_27.json
  role: data
  note: (2,7,9) 下界 witness 25 点 (seed 777・400k restarts)。T=27 は 1 seed × 400k で未到達 (best 25)
- path: research/experiments/dimensional-circle-kyouen-20261206/output/wcheck_b7_greedy.json
  role: data
  note: 上記 3 witness の catalog-free Fraction 検査 (witness_check.py・円・直線・球面の代数判定): 23/24/25 点・8,855/10,626/12,650 組・禁止組 0・すべて safe
- path: research/log/2026-12-07-dimcirc-round9-b7-column.md
  role: log
  note: 第 9 ラウンド (b=7 上界・v3・m=10 カタログ・拡張探索陰性・T=28 の中断記録) の発見順序・較正・記録
scope: >-
  共円 4 点ゲームの 3D 箱 B(2,7,m) 列の上界 2 改善 (m=7: ≤24・m=8: ≤26・
  いずれも予算−1 で例外帯予想の上界側 b=7 拡大)、下界 witness 3 件
  (23/24/25 点・catalog-free 検査済み)、m=10 の予算上界 ≤29、
  予算タイプ完全決定法 v3 (lazy 列挙・有界キャッシュ・flush・較正 3 例)、
  b=7 カタログ 4 箱の 3 実装検証 (m=10 は新規生成・15,329,615 サブセット)、
  witness 構成拡張法とその陰性 (b≤6 witness は ±1-2 点の perturbation では
  b=7 witness を含まない)。
---

## 命題

1. **K_circ(2,7,7) ≤ 24**。T=25 の完全決定 (decide v2) は 0 解・complete。
   予算上界は m+3b−3 = 25 (m=b) であり、この 1 下が例外帯予想の予測値
   24 と一致する上界。v3 による再現 (全カウンタ一致) 付き。
   下界は greedy witness 23 点 (catalog-free Fraction 検査 8,855 組 0 違反・
   本項で再実施し artifact 保存) で ≥ 23。よって {23, 24}。
2. **K_circ(2,7,8) ≤ 26**。T=27 の完全決定 (v2) は 0 解・complete。
   予算上界 m+3b−2 = 27 の 1 下 = 26 が例外帯予想の予測値と一致。
   下界は greedy witness 24 点 (catalog-free 10,626 組 0 違反) で ≥ 24。
   よって {24, 25, 26}。
3. **K_circ(2,7,10) ≤ 29**。予算定理 (K1755) min(m+3b−2, 6b) = 29 の直接適用
   (m=b+3 で等号が予想される値)。下界は埋め込みで ≥ 25 ((2,6,9) = 25)。
   m=9 の上界 (≤27 予想) は T=28 完全決定で得られるが本項では未完
   (T=28 は all-2s 型の列挙が本環境の memcg と時間枠を超えるため中断・
   記録は log 参照)。m=9 の下界は greedy witness 25 点
   (catalog-free 12,650 組 0 違反) で ≥ 25。
4. **decide_2bm_v3.js**: v2 に (i) lazy スライス列挙 (slice-0 の設定リストが
   空なら当該アレンジメントをスキップ。空リストは pair 検査に寄与しない
   ため v2 の全レポートカウンタは構成上不変) と (ii) 有界キャッシュ
   (configCache が heapUsed > CACHE_LIMIT_MB で全消去。sliceConfigs は純関数
   なので常に健全) を追加し、v2f の witness flush 機構も統合。
   較正 3 例は v2 と完全一致: (2,6,6) T=21 (0 解・32.5s→6.4s)、
   (2,6,6) T=20 (8 解・witness 配列含め全フィールド一致・496.5s→50.1s)、
   (2,7,7) T=25 (0 解・378.7s→97.7s)。b=7 の witness 級ラン
   (T=24/26/27/29) は v2 では 13s/arrangement と単調増殖キャッシュで
   実行不可能だったものが v3 で実行可能になった。
5. **b=7 カタログ 4 箱 (m=7,8,9,10) の 3 実装検証**。m=10 (n=140・
   56,225 quads) は本項で生成し、catalog_verify_full.js (第 3 実装・全
   C(140,4) = 15,329,615 サブセット・MATCH) と catalog_check.py
   (Python/Fraction・双方向一致) で検証。m=7,8,9 は前セッション生成分の
   検証結果を確認 (m=7: 3,612,280・m=8: 6,210,820・m=9: 10,009,125
   サブセット・すべて両実装一致)。
6. **下界 witness 3 件 (greedy 構成・catalog-free 検査済み)**:
   (2,7,7) 23 点・(2,7,8) 24 点・(2,7,9) 25 点
   (greedy_2bm_T.js・決定論 PRNG・seed 777/31337・各 400k restarts・
   witness は全カタログ内部再検査 + witness_check.py による catalog-free
   Fraction 検査 (8,855/10,626/12,650 組・禁止組 0) の二重検証)。
   よって K_circ(2,7,7) ≥ 23・K_circ(2,7,8) ≥ 24・K_circ(2,7,9) ≥ 25。
   埋め込み下界 (22/23/25) を m=7・m=8 で 1 更新。greedy は T=24 を
   2.8M restarts・T=26 を 1.2M restarts で未到達 (witness 級の決定は
   decide 法による・後続)。
7. **witness 拡張探索の陰性 (構造的観察)**: sub-box witness の埋め込み +
   exterior 点追加 (および --drop による base 点交換) で b=7 の目標サイズ
   witness を構成しようとする完全列挙は、利用可能な全 base 系統
   ((2,6,7) 22 点 9 系統・(2,6,8) 23 点 531 系統・(2,6,9) 25 点 11 系統・
   (2,6,6) 20 点 8 系統・(2,5,7) 19 点・(2,5,8) 21 点) のいずれでも
   不成立。b=7 witness (存在すれば) は b≤6 witness の小 perturbation
   として得られない、という消極的な構造情報。較正として (2,5,8) 21 点 +
   1 点 → (2,5,9) 22 点 (既刊系統 2) は本法で byte-exact 再現される
   (拡張法自体の健全性の実証)。

## 方法

上界 2 件は予算タイプ完全決定法 (K1757 v1 → K1786 v2 → 本項 v3) による
T = 予算値 の完全列挙 0 解 (complete: true) による。決定法の前提
(行 cap 3・z/y 軸対和の互いに素な収容・スプリット分類 P/C・x-swap 商) は
K1755/K1759 の全称証明+機械検証済み補題。カタログは 3 実装で一致。
v3 のカウンタ不変は構成的 (空リストの pair 検査への非寄与) で、
較正 3 例が実装検証を兼ねる。埋め込み下界は単調性 (sub-box の safe 集合は
super-box でも safe) による published 値からの系。

## 根拠と限界

- 上界 2 件は有限完全列挙の主張。依存関係はレポート JSON の depends_on と
  relations に明示。v2 レポート (前セッション) と v3 再現 (本セッション) の
  カウンタ完全一致が二重計上。
- 下界 23/24/25 は witness の catalog-free Fraction 検査 (独立実装・
  生成器不使用) による厳密下界。23・24・25 点 witness の「最適性」は未確定
  (T=24/T=26/T=27 の完全決定は後続セッション・実行中)。値の区間は
  (2,7,7) ∈ {23,24}・(2,7,8) ∈ {24,25,26}・(2,7,9) ∈ {25,…,28}。
- 拡張探索の陰性は「全列挙で候補なし」の主張で、探索範囲 (base 系統 ×
  drop/add の組合せ) は artifact に機械記録。b=7 witness の不存在は
  主張しない (構成法の一つが不成立なだけ)。
- (2,7,9) T=28 の完全決定は未完 (中断の経緯は log に開示)。m=9 の上界は
  予算定理の ≤ 28 のまま。

## 事後進展 (2026-12-08 worklist round12)

- **K_circ(2,7,7) = 23 が確定** (T=24 完全決定 0 解・v4 チャインド完走・
  分母照合 20,111/10,066・K1838)。本項の命題1の {23,24} は 23 に確定し、
  例外帯「一律予算−1」は b=7, m=b セルで最初の反例 (予測 24 に対し
  実値 23 = 予算−2)。(2,7,8) ∈ {24,25,26}・(2,7,9) ∈ {25..28} は不変。
