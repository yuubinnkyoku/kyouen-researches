---
id: K3697
title: "c=j−5 ラインの探索観察 — (m,b,1^j) on c=j−5 は崩壊 (m-slope −1、s=5 で偶奇交互を再確認・zstar≤10・帯 m≤b+6)・(z0,P) パラメータ化と j-plateau・パリティ連鎖 echo・境界スライス A7/S6 (経験的、未証明)"
kind: observation
status: open
topics: [grundy, residual-games]
aliases: [c=j-5 line exploration, collapse at c=j-5, j-plateau, parity-chain echo, slice A7, slice S6]
relations:
- type: extends
  target: K3694
  note: "K3694 の観察 A「c=j−s の z* の m 係数は s 偶奇で +1/−1 交互」を s=5 で確認: c=j−5 は c=j−3 と同じく崩壊ライン (2 本目)。alive は帯 m≤b+6 に限定、zstar≤10"
- type: related
  target: K3696
  note: "K3696 の cm4 classifier は異常が (d,j) のみで b 非依存。c=j−5 のコーナー 3 セル (1,2),(1,3),(2,2) は b 依存 (m+b≤4) で、シリーズ初の b 依存小 m コア"
- type: related
  target: K3695
  note: "境界スライスは K3695 の A6/S5 の 1 つ深い対応物: A7 (全 1 族 c=k−7) は k≥4 で一律サンドイッチ@4、S6 (単トークン c=−6) は m≥7 で純パリティ (初の dead 単トークンスライス)。両方 K3695 より単純で、prove_cm5.py の oracle が揃う"
artifacts:
- path: research/experiments/cm5-exploration-2026z-20261228/NOTES-cm5exp.md
  role: notes
  note: 探索メモ (観察 A5〜E、master theorem 化の道筋)。すべて有限グリッド上の経験的観察、未証明
- path: research/experiments/cm5-exploration-2026z-20261228/probe_cm5.py
  role: probe
  note: c=j−5 全 z≥0 表 (fit/PURE/ANOMALY 分類)、b=1..4
- path: research/experiments/cm5-exploration-2026z-20261228/probe_cm5b.py
  role: probe
  note: (z0,P) 仮則の広域テスト (FIT/ECHO/PURE 分類 + d-uniformity チェック)
- path: research/experiments/cm5-exploration-2026z-20261228/probe_slices5.py
  role: probe
  note: 境界スライス A7 (全 1 族 c=k−7)・S6 (単トークン c=−6) の値テーブル
- path: research/experiments/cm5-exploration-2026z-20261228/verify_cm5law.py
  role: verification
  note: 統合検証: 族法則 298,271 セル + スライス 4,965 セル + (z0,P,j) 普遍性 + d≥4 一様性、ALL PASS
- path: research/experiments/cm5-exploration-2026z-20261228/verify_deepz.py
  role: verification
  note: 深部 z スポットチェック (z≤150) 351,524 セル ALL PASS
- path: research/experiments/cm5-exploration-2026z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe5_b1.txt
  role: output
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe5_b2.txt
  role: output
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe5_b3.txt
  role: output
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe5_b4.txt
  role: output
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe_cm5b_wide.txt
  role: output
  note: 広域テスト結果 1 (b≤6, m≤26, j≤20, z≤34: OTHER=0)
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe_cm5b_wide2.txt
  role: output
  note: 広域テスト結果 2 (b≤8, m≤40, j≤24, z≤40: OTHER=0) + (d,j) パターンマップ
- path: research/experiments/cm5-exploration-2026z-20261228/output/probe_slices5.txt
  role: output
  note: スライス A7/S6 の値テーブル (k,m≤17, z≤25)
- path: research/experiments/cm5-exploration-2026z-20261228/output/echo_catalog.txt
  role: output
  note: 14 個の echo (z0,P,j) 型と振る舞い表
- path: research/experiments/cm5-exploration-2026z-20261228/output/verify_cm5law.txt
  role: output
  note: 統合検証 ALL PASS ログ
- path: research/experiments/cm5-exploration-2026z-20261228/output/verify_deepz.txt
  role: output
  note: 深部 z 検証 ALL PASS ログ
date: 2026-12-28
scope: "engine 再帰 H (pin 447f639d) で定義される Grundy 値関数。族 (m,b,1^j) on c=j−5 (R=m+b+2j+z−5) の有限グリッド (発見: b∈[1,4], m≤18, j≤12, z≤30 / 検証: b≤8, m≤40, j≤24, z≤40・深部 z≤150) とスライス A7 (k,m≤40, z≤60)・S6 (k,m≤40, z≤60)"
evidence: "有限グリッド上の engine 直接計算のみ (合計約 65.5 万セル、不一致 0)。証明なし・全称主張なし。(z0,P) 仮則は 7,275 行 OTHER=0、(z0,P,j) 普遍性・d≥4 一様性違反 0、スライス A7/S6 は k,m≤40, z≤60 で不一致 0"
---

# c=j−5 ライン探索観察 (経験的、未証明)

## 観察の要約

K3694 (c=j−4)・K3696 (cm4 classifier) の直後に c=j−5 ラインを探索。
engine 直接計算で以下を観察した (**すべて未証明**)。

1. **崩壊 (s=5 で m-slope 偶奇交互を再確認)**: alive 行は帯
   P=(b+1)−|m−5| ≥ 0、すなわち **m ≤ b+6** (＋コーナー (1,2)) に限定。
   d=m−b ≥ 7 の全行は純 σ (dead)。**zstar ≤ 10** (z0=(b+5)−|m−5|)。
   c=j−3 (zstar≤6) に続く 2 本目の崩壊ライン。
2. **(z0,P) パラメータ化と j-plateau**: fit 位置は w(j) =
   max(P, z0−2⌊(j+1)/2⌋)。**j ≥ 4 で z* = P が j によらず一定**
   (cm3 の j 減少・cm4 の 2 レジームに対する新現象)。
   標準行は z0−P=4、コーナー 3 セル (m+b≤4) は gap 2:
   (1,2)→(5,3)、(1,3)→(4,2)、(2,2)→(4,2)。**b 依存小 m コアは
   シリーズ初** (cm4 の異常は (d,j) のみ)。
3. **振る舞い表 F(z0,P,j)**: 全行が 9 型 (10,6)/(9,5)/(8,4)/(7,3)/(6,2)/
   (5,3)/(5,1)/(4,2)/(4,0) + dead に落ちる。**(z0,P,j) 普遍性**
   (b,m,d 非依存) と **d≥4 一様性** が違反 0。(4,0)/(4,2) の j=1 は
   w>0 なのに純 σ の「echo 不発火」行。
4. **パリティ連鎖 echo**: ECHO(w) は w と同パリティの p≤w すべてに 2、
   フィラー 0、接尾辞 σ。K3693 の二重スパイク echo の完全連鎖への
   一般化 (族内最大は三重 {1,3,5}/{0,2,4})。echo 型は 14 個。
5. **境界スライス A7/S6**: 全 1 族 c=k−7 (R=2k+z−7) は **k≥4 で一律
   サンドイッチ@4** (A6 の k%2 パリティと対照的)。単トークン c=−6
   (R=m+z−6) は **m≥7 で純パリティ = 初の dead 単トークンスライス**
   (S5 は m≥6 でサンドイッチ z*=m だった)。1≤m≤6 は echo 連鎖。
   両スライスとも K3695 の A6/S5 より単純で、prove_cm5.py の
   oracle (分類器 + A7 + S6) が揃った。

## 次の道筋

NOTES-cm5exp.md §7: A7/S6 スライス証明 (K3695 の枠組み、より容易) →
(z0,P) 帰納の定式化 (子の (z0,P) 遷移とコーナー分離) → prove_cm5.py
カバーグリッド帰納 → 遠方一様補題 (j-plateau で j 方向は単純)。

## エピステミック定型文

本 item の内容はすべて有限グリッド上の経験的観察であり、いずれも
全称主張ではない。11×11 は範囲外。verdicts は消費しない、全 row は
adoption-pending scratch、WIN/LOSS 判定は chain-owner 専権、
check.py / build.py は未実行 (PC 到達不可、scheduled task)。
