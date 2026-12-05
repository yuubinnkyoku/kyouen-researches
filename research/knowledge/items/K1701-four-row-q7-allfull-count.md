---
id: K1701
title: "4×m・q=7 盤のオールフル (Σ=24) レベルの厳密計数 N(m,24) m=7..19（1・42,055・13,168,790・931,544,571・29,504,907,548・557,013,901,121・7,293,503,915,070・72,503,724,824,297・580,273,785,151,647・3,893,976,591,084,570・22,565,741,816,094,424・115,467,136,113,758,835・530,787,099,713,037,432）— オールフル補題 (proved) による純計数化と包除計数、μレベルセンサスの m=13..17 拡張、壁到達による μ/μ+1 計数の爆発、q=6 壁セル (Σ=20) への cross-q 予測"
kind: proposition
date: 2026-12-05
experiment: research/experiments/four-row-q7-allfull-count-20261205/
topics: [rectangles, maximal-safe, variants, counting]
aliases: [all-full level count q7 four-row, N(m,24) q7, オールフル計数 4行 q7, inclusion-exclusion circle count, mu-level census m13-m16 q7]
relations:
- type: depends_on
  target: K1182
  note: "M_{4,7}=13 (proved) により m≥13 では全極大安全配置が満容量 24 石。よって N(m,24) は m≥13 では μレベルセンサス = 全極大安全配置総数になる"
- type: depends_on
  target: K1662
  note: "μ(4,7..15)=18,18,20,21,22,23,24 (q=7) により Σ=24 のレベル解釈 (μ+6..μ) を定める"
- type: extends
  target: K1677
  note: "μレベルセンサス系列 144/6/28/12/16/20 (m=7..12, four-row-q7-mu-level-census-20261205) を m=13..16 まで拡張 (7,293,503,915,070 / 72,503,724,824,297 / 580,273,785,151,647 / 3,893,976,591,084,570)。μ+1 セル N(10,22)=10,316・N(11,23)=23,498 も再検証 (unknown 0)"
- type: related
  target: K1698
  note: "q=6 μ+1 センサス (m=11 ピーク 101,776 → m=12 12,328) との対比。q=7 μ+1 は 10,316 → 23,498 → 557,013,901,121 (m=12 で壁到達・爆発)。q=6 の壁は Σ=20 で μ+1 は m=15 到達 (未計算)"
- type: related
  target: K1699
  note: "q=6 μ+2 センサスとの対比。q=6 μ+2 m=13 (Σ=20) は q=7 μ+2 m=11 (Σ=24, N=29,504,907,548) と同じ壁セル。q=6 はカタログが大きく (m=13 で 61 円) IE 不適用・frontier DP が将来課題"
- type: related
  target: K0302
  note: "q=6 は m≥16 で μ=20=オールフル壁。q=7 の M_{4,7}=13 (K1182) との対比で壁到達 m が q により異なる"
- type: related
  target: K0317
  note: "8点局部円カタログ (m−3 個) が IE 計数の被計数対象。m=7..15 は公表検証済み、m=16 は本実験で from-scratch 構築し NC=13・全 8 点・各行 2 点を機械確認"
- type: related
  target: K1711
  note: "本項の N(m,24) m=7..20 と IE 枠組みの上に Bonferroni 逐次部分和定理が成立 (S_1 閉形式・N/T=1−(m−3)(a^4+8a^3b)+O(m^−10)・隣接比 ((m+1)/(m−5))^4(1+O(m^−7))・N(21..25,24) の片側界は K1715 の新規値で全点事後検証)。本項が「未定式化」と残した隣接比減衰機構は K1711 で理論化。K1711 の閉形式 S_1 は m=20 キー詰めバグ (32ビットシフト・NC≥17) を持つ壊れた IE 走を即座に検出した"
- type: related
  target: K1715
  note: "転置行列 (transfer matrix) 第 3 独立アルゴリズム (3素数 mod+CRT・IE とアルゴリズム・算術経路が独立) が本項の公表値 m=7..19 を全点再現 (較正 13 点厳密一致) し、m=20..30 の 11 セルを新規厳密決定 (N(20,24)=2,222,301,771,651,513,197 ・ N(30,24)=124,117,858,919,382,052,724,297)。本項の「m=20..25 は片側界のみ」の限界は K1715 で解消"
artifacts:
- path: research/experiments/four-row-q7-allfull-count-20261205/README.md
  role: proof
  note: "オールフル補題 (proved・本文内)・IE 手法・計数表・検証スタック (IE×2 + brute×2 + MITM + 専用列挙器・m=7..16 全点二重実装一致)・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.js
  role: verifier
  note: "Node IE/brute/mitm 実装 (円生成は公表エンジンから verbatim)"
- path: research/experiments/four-row-q7-allfull-count-20261205/scripts/count_allfull.py
  role: verifier
  note: "独立 Python IE/brute 実装 (カタログ構築は公表 census_stage2.py から verbatim・IE 本体は独立)。m=7..16 全点で Node と一致"
- path: research/experiments/four-row-q7-allfull-count-20261205/scripts/enum_allfull.py
  role: verifier
  note: "専用列挙器 (m=7: 1 解・m=8: 42,055 解・m=8 全解リスト md5 再現 byte-identical)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m7_m13.jsonl
  role: data
  note: "Node IE 計数記録 m=7..13 (tableA/tableB/subsets_used 付き)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m14_m16.jsonl
  role: data
  note: "Node IE 計数記録 m=14..16"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m7_m13.jsonl
  role: data
  note: "Python 独立 IE 計数記録 m=7..13 (全点 Node と一致)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m14.json
  role: data
  note: "Python IE m=14 (72,503,724,824,297・Node と一致)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m15.json
  role: data
  note: "Python IE m=15 (580,273,785,151,647・Node と一致)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m16.json
  role: data
  note: "Python IE m=16 (3,893,976,591,084,570・Node と一致)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/brute_mitm_node.jsonl
  role: verifier
  note: "brute (m=7..9) と MITM (m=7..11) の第三・第四方法一致記録"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/census_m8_s24.part00
  role: data
  note: "m=8 Σ=24 全解リスト 42,055 件の part0/4 (part00..03 連結で md5 4074ec29fd2bfcdf3659af173f66e974・公表エンジン geom モードで 42,055/42,055 幾何検証 PASS)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/census_m7_s24.jsonl
  role: data
  note: "m=7 Σ=24 全解リスト (唯一解: 全行が列 3 を欠く・全カタログ円ちょうど 6 石・geom 1/1 PASS)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m17.jsonl
  role: data
  note: "Node IE m=17 (22,565,741,816,094,424・2 走で同一値・決定性)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m17.json
  role: data
  note: "Python 独立 IE m=17 (22,565,741,816,094,424・Node と一致)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m18.jsonl
  role: data
  note: "Node IE m=18 (115,467,136,113,758,835・2 走で同一値・決定性。NC=15・全円 8 点・各行 2 点を run 内 assert)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_py_m18.json
  role: data
  note: "Python 独立 IE m=18 (115,467,136,113,758,835・Node と一致。カタログは三点組外心の全列挙で独立構築・m=18 カタログ二重確認)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/ie_node_m19.jsonl
  role: data
  note: "Node IE m=19 (530,787,099,713,037,432・count_allfull.js による走。orders_allfull.js 19 でも同一値・2 経路一致。K1711 の Bonferroni 両側界の内側)"
- path: research/experiments/four-row-q7-allfull-bonferroni-20261205/output/orders_m20.jsonl
  role: data
  note: "Node IE m=20 (2,222,301,771,651,513,197・修正版 orders_allfull.js による走。K1715 転置行列と同一値・exact S_2 による両側界の内側・S_1 閉形式一致。壊れた旧キー走は同 dir の orders_m20_broken_keypacking.jsonl)"
- path: research/experiments/four-row-q7-allfull-count-20261205/output/tamper_tests.jsonl
  role: verifier
  note: "感度試験: カタログ空化→614,656 (=総組数)・違反束縛改変→387,721・IE 符号反転→1,187,257。いずれも 42,055 から変化し検出"
status: computed
---

# q=7 4×m オールフルレベル Σ=24 の厳密計数とレベル解釈

## 主張

4×m 標準整数格子・q=7（7点共円・共線で違反・行容量 6）において、
全行満容量 (各行 6 石・Σ=24) の極大安全配置の総数は
**N(7,24)=1・N(8,24)=42,055・N(9,24)=13,168,790・N(10,24)=931,544,571・
N(11,24)=29,504,907,548・N(12,24)=557,013,901,121・N(13,24)=7,293,503,915,070・
N(14,24)=72,503,724,824,297・N(15,24)=580,273,785,151,647・
N(16,24)=3,893,976,591,084,570・
N(17,24)=22,565,741,816,094,424・
N(18,24)=115,467,136,113,758,835・
N(19,24)=530,787,099,713,037,432・
N(20,24)=2,222,301,771,651,513,197**。

1. **オールフル補題 (proved)**: 全行 6 石の配置が極大安全 ⟺ 全カタログ円
   (≥7 点盤上円) が ≤6 石。極大性は自動 (全空セルが row-blocked)、違反は
   カタログ円のみ (行 6<7・非水平直線 ≤4<7 点)。よって N(m,24) は
   4 つの 6-部分集合の組への純計数問題で、~10^11 規模も包除で厳密計算可能。
2. **多段検証**: Node/Python 独立 2 IE 実装が m=7..18 全点で一致 (m=18 は
   Node 2 走同一値に加え Python 独立実装が一致・カタログも両実装で独立構築)。
   m=19 は Node 2 経路 (orders_allfull.js 19 と count_allfull.js ie 19) で
   同一値 530,787,099,713,037,432・Bonferroni 両側界
   [530,718,688,212,971,776, 530,787,340,866,921,276] (K1711・相対幅
   1.264×10^−4) の内側・S_1 は閉形式と厳密一致 (Python 独立検証は次回課題)。
   加えて brute 2 実装 (m=7..9)・MITM (m=7..11)・専用列挙器 (m=7,8)・
   公表エンジン census (m=7: 49 ペア 1 解) が一致。m=7,8 全解は公表エンジン
   geom モードで幾何検証 PASS (1/1・42,055/42,055)。感度試験 3 種は全て
   公表値から変化し検出。
   **追試 (K1715・2026-12-05)**: 転置行列 (transfer matrix) 第 3 独立
   アルゴリズム (列パターン DP・3素数 mod+CRT・IE とアルゴリズム・算術
   経路が独立) が本項の公表値 m=7..19 全 13 点を再現し、独立 Python
   完全整数 DP (m=7..12)・生幾何 brute (m=7,8) も一致。m=19 の値は
   3 手法 (IE 2 経路 + 転置行列) で確定。
   **IE m=20 (本レーン・同日)**: 修正版 orders_allfull.js (キー詰め 32 ビット
   シフト→Number 演算に修正) で N(20,24)=2,222,301,771,651,513,197 を計算し、
   K1715 転置行列と同一値 (m=20 は 2 アルゴリズムで確定)。旧キーのままの
   最初の m=20 走は Bonferroni 下界違反として K1711 の閉形式が即検出
   (壊れた走は orders_m20_broken_keypacking.jsonl・m≤19=NC≤16 は影響なし)。

## レベル解釈と位相転移

μ(4,7..15)=18,18,20,21,22,23,24 (K1662/K1677) により Σ=24 は
m=7,8 で μ+6・m=9 で μ+4・m=10 で μ+3・m=11 で μ+2・m=12 で μ+1・
**m≥13 で μ** (K1182 M_{4,7}=13 により全極大が満容量)。

- **μレベルセンサスの拡張**: 公表系列 144/6/28/12/16/20 (m=7..12) に続き
  m=13..16 は 7,293,503,915,070 / 72,503,724,824,297 / 580,273,785,151,647 /
  3,893,976,591,084,570。m=12→13 で 20 → 7.29×10^12 と壁到達により爆発。
- **μ+1 系列**: 10,316 (m=10) → 23,498 (m=11) → 557,013,901,121 (m=12・壁)。
  m≥13 は μ+1=25>24 で存在しない。未計算は m=7,8,9 のみ。
- **μ+2 系列**: 356,116 (m=10・K1702) → 29,504,907,548 (m=11・壁)。
  m≥12 は存在しない。
- **cross-q 予測 (有限観測に基づく作業仮説)**: q=6 の壁は Σ=20。μ(4,13)=18 より
  q=6 μ+2 m=13 が壁セル (q=7 μ+2 m=11 に対応)・μ+1 m=15・μ m=16 (K0302) が
  壁セル。q=6 はカタログが大きく (m=13 で 61 円) IE 不適用で frontier DP 等
  の別手法が必要 (未実施・将来課題)。q=6 μ+1 の m=11 ピーク → m=12 低下
  (K1698) の機構は本項では決定しない。

## 範囲と限界

- 計数は m=19 までの有限範囲 (computed・m=19 は Node 2 経路で一致。その後
  K1715 の転置行列が第 3 独立アルゴリズムとして m=7..19 全点を再現)。
  **m=20..30 は K1715 で厳密決定済み**
  (N(20,24)=2,222,301,771,651,513,197 は本レーンの IE (修正版 orders) でも
  一致・… ・ N(30,24)=124,117,858,919,382,052,724,297・
  K1711 の Bonferroni 片側界の内側・本レーンの独立 BigInt 再検証でも
  m=20..30 全点 PASS)。m≥31 は未計算 (転置行列は線形時間なので計算可能)。
- count_allfull.js / orders_allfull.js (公表版) のキー詰め (Smask<<NC)|packed は
  NC≥17 (m≥20) で 32 ビットシフト truncate により壊れる (m=20 の IE 走で
  Bonferroni 下界違反として検出・K1711)。m≤19 (=NC≤16) の公表値は全て
  影響なし。m≥20 の IE 再計算には K1711 実験の修正版 orders_allfull.js を
  使うこと。
- 完全性は公表 L4 (E特徴づけ) と公表円カタログに依拠 (m=16 カタログは本実験で
  from-scratch 構築・NC=13・全 8 点・各行 2 点を機械確認。m=17,18 カタログは
  Node/Python 両 IE 実行時に独立構築で二重確認。m=19..25 は K1711 の
  catalog_check 両実装で点集合完全一致まで検証。m=26..30 は K1715 の
  catalog 検証で拡張)。訂正は波及する。
- m≥13 の「μレベル = 全極大」解釈は K1182 (proved) に依拠。
- 位相転移の機構 (隣接比の減衰) は K1711 で理論化:
  N(m+1)/N(m) = ((m+1)/(m−5))^4(1+O(m^−7))。観測値の列挙
  (×42,055/1・×313・×71・×32・×19・×13・×9.9・×8.0・×6.7・×5.79・×5.12・
  ×4.60・×4.19、m=7→20) はこの理論と整合 (K1711 の照合表・K1715 が m=19→30 で
  収束を追加確認)。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・全 closure class は
  全時点 UNKNOWN・本結果は verdict を消費しない。
