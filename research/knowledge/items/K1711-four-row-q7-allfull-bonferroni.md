---
id: K1711
title: "q=7 4×m オールフル計数 N(m,24) の Bonferroni 逐次部分和定理: S_1 の閉形式 S_1=(m−3)(C(m−2,4)^4+8C(m−2,4)^3C(m−2,5)) と恒等式 S_1/T=(m−3)(a^4+8a^3b)、S_2 の組合せ論的上界、N/T=1−(m−3)(a^4+8a^3b)+O(m^−10)、隣接比 N(m+1)/N(m)=((m+1)/(m−5))^4(1+O(m^−7))、N(19,24)・N(20,24) の両側界内側検証 (相対幅 1.264×10^−4・7.160×10^−5)、片側界の K1715 新規値 N(20..30,24) による事後検証 (独立 BigInt 再検証全点 PASS)、m=20 キー詰めバグ (32ビットシフト) の閉形式による検出"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q7-allfull-bonferroni-20261205/
topics: [rectangles, maximal-safe, counting, asymptotics]
aliases: [Bonferroni allfull q7, orders histogram IE, adjacent ratio allfull, N(19,24) bounds, N(20,24) bounds]
relations:
- type: depends_on
  target: K1701
  note: "厳密計数 N(m,24) m=7..18 と IE 枠組み (S_k の定義・orders データ) を継承。本項は K1701 が「未定式化」と残した隣接比減衰機構を理論化"
- type: depends_on
  target: K0317
  note: "カタログ特徴づけ (円数 m−3・全円 8 点・各行 2 点) を仮定。m=7..20 で機械検証 (m=19,20 は catalog_check 両実装で点集合完全一致まで確認)。特徴づけの証明は K0317 レーン対象"
- type: extends
  target: K1701
  note: "K1701 の隣接比観測 (×42,055/×313/…/×5.79) に極限 ((m+1)/(m−5))^4 と偏差理論 s1(m)−s1(m+1)=Θ(m^−7) を与え、16→17 で理論 1.5421e−2 vs 観測 1.5854e−2・17→18 で 1.0542e−2 vs 1.0750e−2 を照合"
artifacts:
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/README.md
  role: proof
  note: "補題1 (円独立性・閉形式)・補題2 (二円≤2 点共有)・定理 (Bonferroni 両側+誤差項)・S_2 上界の証明・数値表・隣接比照合・m=19,20 の界・検証スタック・再現コマンド"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/scripts/orders_allfull.js
  role: verifier
  note: "IE に次数ヒストグラム S[k] の併積算を加えた抽出器 (buildSide は count_allfull.js から verbatim)。m=7..18 全点で N 公表値一致・S[1] 閉形式一致・dropped_orders=0"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/scripts/v1_brute.js
  role: verifier
  note: "全 4-タプル列挙で V_t を直接計算。m=7,8,9 で全円 V_t 一致・閉形式厳密一致 (1,625/212,625/8,703,625)・N_brute 公表値一致"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/scripts/bonferroni_check.py
  role: verifier
  note: "Fraction 厳密検証: N_TABLE 一致・S1 閉形式・恒等式 (m=7..20)・片側/両側/第3次界・証明済 S_2 上界・隣接比表。全チェック PASS"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/scripts/catalog_check.py
  role: verifier
  note: "m=19..25 のカタログ特徴づけを三点組外心全列挙 (公表 build_catalog から verbatim) で機械検証"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/scripts/catalog_check.js
  role: verifier
  note: "独立実装 (generateCircles) で同一検査。m=19..25 とも Python 版と点集合完全一致"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/orders_all.jsonl
  role: data
  note: "m=7..20 の次数ヒストグラム S[k] と N (14 行・m=19,20 は新規計算を含む)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/v1_brute_m7.jsonl
  role: data
  note: "m=7 全数検証: Vt=1,625×4 円・N_brute=1"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/v1_brute_m8.jsonl
  role: data
  note: "m=8 全数検証: Vt=212,625×5 円・N_brute=42,055"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/v1_brute_m9.jsonl
  role: data
  note: "m=9 全数検証: Vt=8,703,625×6 円・N_brute=13,168,790"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/bonferroni_check.log
  role: data
  note: "bonferroni_check.py 全出力 (全チェック PASS・OVERALL PASS)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/orders_m19.jsonl
  role: data
  note: "m=19 の orders 生出力 (N・S[k]・subsets_used=2862・count_allfull.js ie 19 と同一値)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/orders_m20.jsonl
  role: data
  note: "m=20 の orders 生出力 (修正版キー詰め・N(20,24)=2,222,301,771,651,513,197・S[1] 閉形式一致・subsets_used=3606)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/orders_m20_broken_keypacking.jsonl
  role: data
  note: "m=20 の壊れた旧キー走 (32ビットシフト truncate・N=2,220,111,863,420,387,084 は Bonferroni 下界違反・S[1] が閉形式と不一致・subsets_used=2241)。インシデント記録"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/catalog_check_py_m19_m20.jsonl
  role: data
  note: "Python カタログ検証 m=19,20 (NC=16/17・全 8 点・各行 2 点)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/catalog_check_node_m19_m20.jsonl
  role: data
  note: "Node カタログ検証 m=19,20 (Python 版と点集合完全一致)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/catalog_check_py_m21_m25.jsonl
  role: data
  note: "Python カタログ検証 m=21..25 (NC=18..22=m−3・全 8 点・各行 2 点)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/catalog_check_node_m21_m25.jsonl
  role: data
  note: "Node カタログ検証 m=21..25 (Python 版と点集合完全一致・定理の無条件範囲を m=25 まで拡張)"
status: proved
---

# q=7 オールフル計数の Bonferroni 定理と隣接比漸近

## 主張

K1701 のオールフル計数 N(m,24) (q=7・4×m・Σ=24) に対し、IE 各次の項
S_k = Σ_{|S|=k} V(S)、全組数 T = C(m,6)^4 とするとき、カタログ特徴づけ
(円数 m−3・全円 8 点・各行 2 点・m=7..20 機械検証済み) の下で:

1. **補題1 (proved)**: 全カタログ円で V_t が一致し
   V_1(m) = C(m−2,4)^4 + 8·C(m−2,4)^3·C(m−2,5)、
   S_1 = (m−3)·V_1(m)。正規化は恒等式:
   S_1/T = (m−3)(a^4+8a^3b)、a=30/(m(m−1))、b=6(m−6)/(m(m−1))。
   プロファイル (2,2,2,1)×4 順 + (2,2,2,2) の行独立分解による。
2. **補題2 (proved)**: 相異なる二円は ≤2 点共有 (古典)。
3. **定理 (proved)**: T−S_1 ≤ N ≤ T−S_1+S_2 (Bonferroni) かつ
   S_2 ≤ C(m−3,2)·2517·(6/m)^12·T (合体点集合の被覆 union bound)。よって
   **N/T = 1−(m−3)(a^4+8a^3b)+O(m^−10)**・
   **N(m+1,24)/N(m,24) = ((m+1)/(m−5))^4·(1+O(m^−7))**。
4. **系 (片側界)**: T−S_1 ≤ N(m,24) ≤ T は閉形式だけから無条件に成立
   (カタログ特徴づけは m=7..30 で機械検証済み・K1715 が m=26..30 を拡張)。
   m=19, 20 では IE 全走により N(19,24)=530,787,099,713,037,432・
   N(20,24)=2,222,301,771,651,513,197 が計算され (K1701・m=20 は K1715
   転置行列と同一値)、両側界
   530,718,688,212,971,776 ≤ N(19,24) ≤ 530,787,340,866,921,276
   (相対幅 1.264×10^−4)・
   2,222,140,351,800,672,000 ≤ N(20,24) ≤ 2,222,301,949,606,752,000
   (相対幅 7.160×10^−5・exact S_2) の内側に収まって定理の数値検証となった。
   さらに K1715 の新規値 N(21..30,24) は片側界の内側にあることを本レーンが
   独立に BigInt 再検証 (m=20..30 の 11 点全て PASS・gap/T は
   7.1×10^−5 → <10^−6 と単調減少)。

## 意義

- K1701 が「未定式化」と残した**隣接比減衰の機構**を閉じた: 極限比は
  純組合せ的な ((m+1)/(m−5))^4 (行容量 6 の 4 乗則) で、偏差は 1 次欠損率の
  差 s1(m)−s1(m+1)=Θ(m^−7)。16→17: 理論 1.5421e−2 vs 観測 1.5854e−2、
  17→18: 1.0542e−2 vs 1.0750e−2、18→19: 7.341e−3 vs 7.444e−3、
  19→20: 5.199e−3 vs 5.252e−3 (残差 ~3%/~2%/~1.4%/~1.0% は O(m^−8) 以降)。
- m=7→8 の激しい乖離 (×42,055 vs 極限 ×256) も s1(7)=2.71>1 で定性的に説明。
- m≥10 で欠損 T−N の 81%→99.5% (m=20) が 1 次項だけで厳密に決まる
  (Bonferroni 両側幅 S_2/T は m=20 で 7.2×10^−5)。
- 計数不要で厳密な片側界が閉形式からただちに得られる。K1715 の新規値
  N(20..30,24) は全てこの片側界の内側 (本レーンの独立 BigInt 再検証・
  カタログ特徴づけの機械検証範囲も K1715 が m=30 まで拡張)。
- **応用実績**: m=20 の最初の IE 走がキー詰めバグ (32ビットシフト・NC≥17
  で Smask 上位ビット truncate) で壊れた値を返した際、閉形式 S_1 との
  不一致と Bonferroni 下界違反が即座に検出した (修正版で再計算・
  m≤19 の公表値は全て影響なし。実験 README「m=20 と key-packing 修正」)。

## 検証

- v1_brute (m=7,8,9 全数): V_t 全円一致・閉形式一致・N_brute 公表値一致。
- orders (m=7..20): S[1] が閉形式と全点厳密一致、dropped_orders=0。
  m=19 は N も新規計算 (count_allfull.js ie 19 と 2 経路一致)。
  m=20 は修正版 (Number 演算キー) で計算・m=8,9 回帰一致・各チェックは
  BigInt 厳密算術で再検証。
- bonferroni_check (Fraction 厳密): 恒等式は m=7..25、界は全 13 点
  (m=7..19・公表 log 111 PASS)、証明済 S_2 上界も全点で成立
  (上界/実測 ~5×10^−4)。m=20 行を含む log の再生成は次回実行。
- K1715 値の片側界独立再検証 (BigInt): m=20..30 全 11 点 PASS。
- catalog_check (m=19..25): 両実装で特徴づけ PASS・点集合完全一致。

## 範囲と限界

- 定理はカタログ特徴づけを仮定 (m=7..25 で機械検証・証明は K0317 レーン)。
  m≥26 は catalog_check を走らせるだけで拡張可能。
- N(m,24) の計算値: m=20 までは IE (m=19 は Node 2 経路・m=20 は修正版
  orders。Python 独立検証は次回課題)、m=21..30 は K1715 (転置行列)。
  m≥31 は片側界のみ (転置行列は線形時間で計算可能)。
- O(m^−10) の定数は陽に追っていない。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・本結果は verdict を消費しない。
