---
id: K8337
title: "CAPS クロス除数問題 m=4 行: e(2) グリッチ対 (60,61) 判定 — K8325 L5 予測どおり e(2)(61) = 144 (+2) で第4対が確定し対間隔は 13, 11, 11, 11。L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ は a=61..72 で 12/12 成立 (停滞 a=62, 70)、L6 双重 +6 対は (63,64)・(68,69) が確定 (次は (73,74))。主発見: 第4対後に e(2) 増分は every-2 鎖に戻らず全ての年が +2 以上・偶数年 +3 の新レジーム (a=62..71、+3 は観測史上初)、a=72 で +2 に戻る — L5 構造則の外挿は不支持"
kind: computation
status: computed
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, ladder-family, e2-glitch-pair, e2-glitch-pair-60-61-confirmed, first-plus3-increments, post-pair-new-regime, l3-stall-law-extended-to-72, l6-double-plus6-pair-63-64-68-69, front-depth-consistency, constructor-only, exact-integers]
aliases: []
relations:
  - extends K8325
  - supports K8331
  - related K8329
artifacts:
  - research/experiments/caps-m4row-e2-pair-20261231/README.md
  - research/experiments/caps-m4row-e2-pair-20261231/scripts/judge_e2_pair.py
  - research/experiments/caps-m4row-e2-pair-20261231/scripts/extend_e2.py
  - research/experiments/caps-m4row-e2-pair-20261231/scripts/spotcheck.py
  - research/experiments/caps-m4row-e2-pair-20261231/output/e2_pair_judgment.json
  - research/experiments/caps-m4row-e2-pair-20261231/output/extend_e2.json
  - research/experiments/caps-m4row-e2-pair-20261231/output/spotcheck.json
  - research/experiments/caps-m4row-e2-pair-20261231/MANIFEST.sha256
scope: |
  有限計算 (grade: computed、a=60..72・構成子のみ・厳密整数・浮動小数点なし)。
  定義は K8325 キットと同一: e(a,v) = (最初に NumL_a(t,v) < 0 となる t ≥ 4) − 1
  (逐次走査で [4, e] の非負を全数確認)、m(a,v) = d_k(4,v) > 0 となる最大 k
  (前方差分二項変換)、front = d_k(4,v) = 0 の連続長。

  **判定結果**:
  (J1) e(2)(60) = 142 の独立再現 ✓ (K8325 出版値)。
  (J2) **グリッチ対 (60,61) 確定**: e(2)(61) = 144・増分 +2 — K8325 L5 予測
      「次の対は (60,61)・e(2)(61) = 144」どおり。第4対 (25,26), (38,39),
      (49,50), (60,61)、対開始間隔 13, 11, 11, 11。
  (J3) **L3 停滞則 a=61..72 で 12/12**: m(2)(a) = a−5−⌊(a−22)/8⌋。停滞は
      予測どおり a=62 (m=52)・a=70 (m=59)。L3 の有限検証は a=22..72 の
      51 値に拡大 (次の停滞予測 a=78)。
  (J4) **L6 双重 +6 対 (63,64)・(68,69) 確定**: e(3)(60..72) = 375, 381, 388,
      394, 400, 407, 413, 420, 426, 432, 439, 445, 452 (+6/+7 交替・5年周期
      継続、次は (73,74) 予測)。
  (J5) 前面の FRONT-DEPTH 整合 (a=60..64 × v=2..8・35チェック): すべて
      深度 = max(M−3, 0) ✓ (K8331/K8333 定理の有限照合)。

  **主発見 — 第4対後の新レジーム (L5 構造則の外挿不全)**:
  e(2)(61..72) = 144, 147, 149, 152, 154, 157, 159, 162, 164, 167, 169, 171。
  増分は +2, +3, +2, +3, +2, +3, +2, +3, +2, +3, +2, +2。a ≤ 60 では増分は
  +1/+2 のみだったため、**a=62, 64, 66, 68, 70 の +3 は観測史上初**。
  K8325 L5 の「対の後に鎖は偶奇を反転して再開 (every-2 鎖)」は第3対までの
  パターンで、第4対 (60,61) の後は every-2 鎖に戻らず**全ての年 +2 以上・
  偶数年 +3 の新レジーム** (a=62..71) が出現、a=72 は偶数年だが +2。
  L5 の対間隔則 (13, 11, 11, 11) の次の外挿は新レジーム下で根拠を失う
  (次の対位置は a ≥ 73 のデータ待ち・オープン)。

  スコープ外: L3/L5/L6 の全称証明 (L3 は conjecture のまま・有限支持 a=72)、
  e(2) 新レジームの説明 (+3 の発生機構)、a ≥ 73 の e(2) データ、
  位相検証器による L(61) 以降の完全分類、11×11 判定、ゲーム勝敗、
  w=3、q ≤ 3、他次元・多人数一般化。
evidence: |
  judge_e2_pair.py (a=60..64: J1..J5・fronts/m は v=2..8) + extend_e2.py
  (a=65..72) + spotcheck.py (独立検証)。構成子 build_NumL_a (K8303 G6・
  検証器同一系譜) を独立6項積形式 Num_prod (FRONT-B キット K8332 の G1 で
  恒等式検証済み) と a=60..64 各6点で照合 30/30 一致。e-scan 境界の独立積形式
  検証: a=60..72 の e(2) 13境界 + (63,64,68,69) の e(3) 4境界で
  Num(e) ≥ 0 かつ Num(e+1) < 0、17/17 成立 (e-scan は逐次なので [4, e] の
  非負も全数確認済み)。すべて標準ライブラリのみ・厳密整数。check.py /
  build.py は未実行 (PC 到達不可)。
---

# K8337: e(2) グリッチ対 (60,61) 判定 — L5 予測確定と第4対後の新レジーム (+3 初出現)

K8325 の3予測を判定: (1) グリッチ対 (60,61) — **e(2)(61) = 144 で確定**
(第4対・間隔 13, 11, 11, 11)、(2) L3 停滞則 — **a=61..72 で 12/12 成立**
(停滞 a=62, 70・有限検証は a=22..72 に拡大)、(3) L6 双重 +6 対 —
**(63,64) と (68,69) が確定** (次は (73,74))。前面は a=60..64・v=2..8 で
FRONT-DEPTH (K8331/K8333) と完全整合。

**主発見**: 第4対の後、e(2) 増分は予想された every-2 鎖に戻らず
+3 (偶数年) / +2 (奇数年) の新レジーム (a=62..71) に入る — **+3 は観測史上初**
(a ≤ 60 は +1/+2 のみ)。a=72 は +2 に戻り、L5 構造則の外挿 (次の対位置) は
根拠を失う。a ≥ 73 のデータと +3 の発生機構が次の課題。
