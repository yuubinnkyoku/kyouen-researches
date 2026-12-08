# hypercube-sidon-d6-max-count-20261208 — {0,1}^6 の最大 Sidon 集合の全数計数

実験日: 2026-12-08。レーン: 高速レーン（d次元共円・超立方体Sidon系、K1742/K1748 の直接後継）。

## 主張（有限完全列挙・computed）

1. **{0,1}^6 の最大（15点）Sidon 集合の総数は TOTAL = 64 × N0 / 15 個**（N0 = 0 を含む 15 点 Sidon 集合の個数。下記の軌道恒等式）。
   - N0 = 4730850（全 1953 サブジョブ完走・fail-closed 直接検証 verifyFail=0）。
   - TOTAL = 20184960。
2. **較正（既刊値との一致）**: d=4 では N0=105・TOTAL=16×105/7=240、d=5 では N0=72・TOTAL=32×72/12=192。
   いずれも K1748 の出版値（240・192・対称性簡約なし）と一致し、JS 主系と Python 独立系の
   2 実装が完全一致した。
3. **軌道恒等式（補題・証明付き）**: xor 平行移動作用（q による座標別反転 x_i ↦ q_i − x_i）は
   game-Sidon 性を保存し、サイズ target の集合の軌道ごとに |O| = 2^d/s、
   「0 を含む元の個数」= target/s（s = Stab サイズ）なので
   **TOTAL = (2^d / target) × N0**（stabilizer サイズに依存せず線形に消去）。
   d=4/d=5 で出版総数との一致により機械検証済み。
4. a(7) ≥ 25 の SA 探索（4（101-104） seed × 1e8 iters・lambda 2.5）は陰性（best 23・非証明記録）。

## game-Sidon の定義と既存関係

- game-Sidon（本レーンの定義・K1742 命題D）: 相異 4 点の対和一致（= 共面/共円）がないこと。
  {0,1}^d では対和の衝突は共有点を持つ対では起こらない（2c1 = s + c2 は座標ごとに
  s=c2 を強制）ため、相異点対の対和がすべて相異 ⟺ 差分符号類がすべて相異。
- a(6)=15（K1748・2系統の独立完全探索）により「最大」=15点が既に確定している。
  本実験はその**個数**の全数計数であり、a(6) の再決定ではない。

## exactly-once 分割（計数の骨格）

0 を含む 15 点集合 S について
- w* = S∖{0} の最小ハミング重み（well-defined）
- p_w = 重み w* の点のうち最小番号（well-defined）
- （サブ分割）r = S∖{0,p_w} の最小番号
により (w, p) 63 ジョブ・(w, p, r) 1953 サブジョブへ exactly-once 分割。
ここで r < p は正当（例: S∖{0}={16,3,…} は w*=1, p=16, r=3）。
r 分割は d=4（105 サブジョブ → 105）と d=5（465 サブジョブ → 72）の
**全 (w,p,r) 完走が JS/Python 両実装で出版 N0 と完全一致**（ジョブ単位でも 0 不一致）。

各サブジョブは include/exclude 分枝の B&B（強両立グラフ・貪欲彩色上界・D-bound は
出版済み bb3.js K1748 と同型）で完走し、**数え上げた各集合は独立実装の直接対和検査
（isSidonDirect）で fail-closed 検証**（verifyFail は全サブジョブで 0）。
終盤ショートカット（k=target−1: alive 各点がちょうど1集合を完結、k=target−2:
強両立ペアがちょうど1集合を完結）は部分木の列挙と厳密等価（各完了集合も直接検証）。

## 検証スタック

- V1（較正）: d=4 → 105、d=5 → 72（JS）。軌道恒等式で 240/192 を再現。
- V2（独立実装）: Python（count0_py.py・差分類機構を使わない直接対和 DFS・コード非共有）
  が d=4 → 105、d=5 → 72、d=5 p=1 の r 分割 30 サブジョブ → 12 を再現（0 不一致）。
- V2b（全分割較正）: 修正後の全 (w,p,r) 分割が d=4（105 ジョブ）→ 105、d=5（465 ジョブ）→ 72
  と出版 N0 に完全一致（JS・Python とも、ジョブ単位 0 不一致・verifyFail 0）。
- V3（fail-closed）: 全サブジョブ verifyFail=0（数え上げ集合の全数直接検査）。
- V4（spot）: 保存集合 600 点抽出を Python で再検査（サイズ15・0含有・Sidon 全 PASS）。
- V5（split整合）: d=6 p=1 の unsplit ジョブ = 579,900 = Σ_r split（unsplit 95,953,219ノード・497s）。
- V5b（修正の d=6 検証）: (w,p)=(1,16) の unsplit = 431,238 = Σ_r split。この組は r<p シグネチャが
  全寄与の 431,046/431,238 = 99.96% を占めるため、修正が d=6 スケールで end-to-end に正しいことを検証する
  （修正前の部分和は 192 しかなく unsplit と不一致になったはず）。
- V6（決定性）: (1,16,3)（修正ジョブ）と (1,2,3) は再走で count・nodes 完全一致。
  (1,1,2) は count 一致（40,170）だが記録 nodes のみ +1.9% 差異: 初回走行の最初の1ジョブが
  終盤 k=target−2 ショートカット導入直前の旧変体で実行されたため（ショートカットは列挙と厳密等価で
  count に影響しない）。軽量5ジョブの count スポット再走すべて一致。
- V7（既約性）: N0 が 15 で割り切れること（軌道恒等式 TOTAL=64×N0/15 の整数性から必然）。

## 構造的な副産物（計数の内訳）

0 を含む 15 点 Sidon 集合の最小ハミング重み w* 別の内訳（d6_aggregate.json per_wp 参照）:
**w*=1: 2,916,780（61.7%）・w*=2: 1,809,450（38.2%）・w*=3: 4,620（0.1%）・w*≥4: 0**。
すなわち 0 を含む最大 Sidon 集合はすべて重み ≤3 の点を含む（有限盤での観察・全数による）。
w*=1 内では p（重み1点の最小番号）が大きいほど単調に減少:
p=1: 579,900 > p=2: 539,730 > p=4: 501,630 > p=8: 465,492 > p=16: 431,238 > p=32: 398,790。

## アーティファクト

- scripts/count0.js — JS 主系（クラス機構 + B&B + ショートカット + 直接検証）
- scripts/count0_py.py — Python 独立系（直接対和・コード非共有）
- scripts/count_driver.sh / fix_driver.sh — resume-safe ドライバ（出力 JSON 存在時 SKIP）
- scripts/aggregate.py — 集計（per-(w,p)・N0・TOTAL・verifyFail・nodes）
- scripts/make_outputs.py — 較正生成（d=4/d=5 unsplit、d=5 p=1 split・JS/Python）
- output/d6_subjob_summary_1of3.jsonl / _2of3 / _3of3 — 1953 サブジョブの (w,p,r,count,nodes,elapsed) 要約（~40KB分割・fetch-back読取上限対策）
- output/d6_aggregate.json — 集計結果（N0・TOTAL・per-(w,p) 内訳・整数性検査）
- output/d6_count/queue.txt — 全 1953 署名の exactly-once キュー（生成規則は make_d6_outputs.py と README参照）
- output/v5_p1_unsplit.json / v5b_p16_unsplit.json — V5/V5b の unsplit 証跡
- output/calibration.json — 較正（calib_d4/calib_d5/split_check_d5_p1・JS+Python）
- output/fixcheck/ — r<p 修正の全分割再較正（fixcheck_summary.json・d4/d5 サブジョブ JSONL・キュー）
- output/sa_hunt/*.json + worker logs — a(7)≥25 探索の陰性記録（非証明）

## 事故・環境

- **r<p 検証バグ（発見→修正→再較正）**: 初回走行で 1953 サブジョブ中 286 が
  `bad r` (rc=2) で失敗し、部分和 N0=2,939,680（N0 mod 15 = 10 ≠ 0 で即座に不完全性が発覚）。
  原因: count0.js / count0_py.py の入力検証が `r <= p` を拒否していたが、exactly-once 分割では
  r = S∖{0,p} の最小番号は p 未満になり得る（S∖{0}={16,3,…} → p=16, r=3）。
  キュー生成側（全 1953 署名の完全列挙と一致を機械確認）が正しく、検証側の `RS <= P` 節が誤り。
  修正: `RS === P || RS === 0` に緩和（重み条件は不変）。修正後、d=4/d=5 の全分割
  （105/465 ジョブ）が JS・Python 両方で出版 N0（105/72）に完全一致し、
  r>p のみの既完走 1667 サブジョブの計数は検証緩和の影響を受けないことを確認の上、
  286 サブジョブを再実行して全数を確定した。
- 実行環境は~20-30分間隔でリセットし背景プロセスが死ぬ。resume-safe ドライバと
  出力JSON存在チェックで再開し、全ジョブの冪等性を保証。

## エピステミック状態

TOTAL/N0 は有限盤 {0,1}^6 への完全計数（全称定理ではない）。a(6)=15 自体は K1748 依存。
SA 陰性は証明ではない。標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py 未実行（repo全体未取得・
慣例開示）。パソコン到達不可（scheduled task 実行）。

## 次課題

- a(7) の厳密化（two-half d=7 拡張には 0 含む {0,1}^6 Sidon 部分集合の全数計数が必要 —
  本レーンの計数器はサイズ別計数に拡張可能）
- 15 点集合の対称性類型別内訳（座標置換軌道ごとの個数・Burnside）
- a(8) ∈ [32,60] の狭域化
