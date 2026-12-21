# 2026-12-08 dimcirc worklist: (2,5,13) T=26 decide レーンの所有主張（起動前出版）・事前予測登録

高速レーンセッション (07:00Z 開始) は **T26_2513 ((2,5,13) T=26 decide)** レーンを
取得する。並走セッションが稼働中のレーン (T28_279・T26_278・b=5 チェーン
m=14..18 witness/greedy) には触れない。

## 事前予測 (pre-registration・結果判明前)

**予測: K_circ(2,5,13) = 26** (予算等号・修正予想「m≥b+3 は予算等号」の
b=5 6点目・m=8..12 に続き m=13)。上界は行対和予算定理
K_circ(2,5,13) ≤ min(13+15−2, 30) = 26 [K1755]。
下界 25 は (2,5,12)=25 witness の B(2,5,13) 埋め込み [K1844]。

- T=26 decide で witness が見つかれば **K=26 確定** (予測的中)。
- 152 代表元の完走 0 解なら **K=25 確定** (予測否定・b=5 で m≥b+3
  等号の最初の反例)。

## 分母 (count_arrangements.js + symmetry_orbits.js・純列挙)

- total_patterns 570 / kept_after_sw 290 (byType 3333332222: 110・
  3333333221: 180)
- v5 SYM_REDUCE 代表元 **152** (orbit 152・fixed_self 14・kept_pair 138)
  (symmetry_orbits.js 2 5 13 26 → orbits_2_5_13_T26 出力は
  output/worklist/ に保存・push 済み)

## 前提条件の状態 (07:00Z)

- カタログ cat_2_5_13.json (n=130・quads=42,812・circles 22,046・lines 152・
  03:10Z に box_catalog.js で生成済み) の独立検証 (catalog_check.py・
  C(130,4)=11,530,070 サブセット・Fraction 厳密) を実行中
  (06:58Z 起動)。**通過を確認してから decide の結果を出版する**
  (失敗した場合は driver を停止して記録)。
- (2,5,11) OOM 教訓 [round16] を踏まえ driver は
  NODE_OPTIONS=--max-old-space-size=2048 で起動する。

## 起動手順

launcher `launch2513_r17.sh` 経由 (SYM_REDUCE=1 RESUME_FILE=
output/worklist/T26_2513.state.json SAVE_INTERVAL_MS=15000
FLUSH_FILE=output/worklist/T26_2513.witnesses.jsonl
NODE_OPTIONS=--max-old-space-size=2048 node scripts/decide_2bm_v5.js
cat_2_5_13.json 26)。driver log: driver2513-r17.log。
生存判定は state の saved_at 鮮度 (15 秒以上停滞で死亡)。
witness は FLUSH_FILE に流れた時点で witness_check.py (catalog-free
Fraction) で検証し、K=26 として worklist README・K item・log を出版する
(K 番号は push 直前に list_commits で再確認)。

## このセッションの並列作業 (同じセッション内・別レーン)

K1836 follow-up 3: N(39)..N(42) の multiset DP 延長 (dc_dp_multiset.js
T=37..40・較正済み T=8..10 公表値完全一致) と A(39)..A(42) の事前予測登録
(prediction_A_m39_42.json・06:59Z・N(39) 計算前に登録)。N(35)..N(38) の
Python multiset 再計数による 2言語昇格もこのセッションで実施予定。

標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
