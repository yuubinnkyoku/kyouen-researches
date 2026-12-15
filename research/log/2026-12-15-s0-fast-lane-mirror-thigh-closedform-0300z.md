# 2026-12-15 高速レーン(s0) 0300z セッション: K2366次課題(a)決着（K2369・定理MIR-THIGH・MIRTHIGH_OK checks=52522 failures=0・3回byte-identical・~0.4s・float不使用）: mirror帯上端T₊=(S−P)/2の全称閉形式・binderはq1+conv_{n−2}（座標(2,−(c+1))がn非依存）・n=1はP=0の2点タイ½・3族すべての帯が両端点とも閉形式で完結

## 背景

K2366 で metallic 3族（前向き・後退・mirror）の帯分類が完了したが、
mirror の上端 T₊ だけが实例ごとの走査 computed だった。K2367 kit の
expected_metallic.json の44 mirror行の amax_hi には顕著なパターンが
あった: **n ≥ 3 すべてで amax = (2, −(c+1))**（c = 2 → −3、
c = 12 → −13、n によらず一定）、n = 1 のみ (2,−(c+1)) と (2,−c)
の2点。このパターンの説明と全称証明が本セッションの課題。

## 成果1（MIR-THIGH・手証明）

S := |conv_{n−2}|²、P := conv_{n−2}·conv_{n−1}（conv_{−1} := (0,1)
と拡張）とおくと:

- **任意 c ≥ 1・奇数 n ≥ 1 で T₊ = (S−P)/2**。
- binder は P > 0（n ≥ 3）なら一意 **q1 + conv_{n−2}**
  （= 2conv_n − (c+1)conv_{n−1}・ミラー座標 (2,−(c+1))）。
  p* − q1 = conv_{n−2}、p* − q2 = conv_{n−2} − conv_{n−1} で
  A_{p*} = S − P。**b 座標 −(c+1) の n 非依存性**がデータの
  パターンの正体。
- n = 1: P = conv_0·conv_{−1} = 0 なので行 x = 1 の argmin は
  対 {−(c+1), −c}（差分 2(tau − c·d2) = 2P = 0 のタイ）。
  binder は q1, q2 の垂直単位隣接点、T₊ = ½。K2368 UNIT-BAND
  と完全整合。**タイ ⟺ P = 0 ⟺ n = 1** で、n ≥ 3 の一意性も
  P > 0 から同じ機構。

手証明の骨子（kit がすべての实例レベル事実を機械検証）:

- (L1) S·d2 − P² = 1（連続収束分数の Lagrange）⟹
  A* = 1/d2 − d2ρ(1−ρ)、ρ = P/d2。
- (L2) A(x,b) = x²/d2 − d2/4 + d2(x·tau/d2 + b + ½)²、
  tau/d2 = c + ρ。行ごとの b 最小化が dist(xρ+½, Z) の
  ディオファントス問題に帰着。
- (L3) 行 x = 1: b 差分の符号（P ≥ 0、P − d2 < 0、P + d2 > 0）
  で argmin 一意 b = −(c+1)。
- (L4) 行 x ≥ 2・c ≥ 2: ρ ∈ (0, ½)（収束分数の成分別正値性）の
  下で二分法: 場合A（xρ(1−ρ) ≥ ¼）は φ₊ 下界で gap ≥ x(x−1)/d2、
  場合B（xρ(1−ρ) < ¼ ⟹ frac(xρ) = xρ）は ε = ½ − xρ が効いて
  **gap ≥ x(x−1)S**。両方 x ≥ 2 で狭義。c = 12, n = 3 では
  場合B は x = 2, 3 のみ（x₁ = 4）で、危険行が少ない理由も
  定量的に説明。
- (L5) c = 1・n ≥ 3 は K2366 golden relabel で fwd(n−1) 帯に
  帰着し、fwd の閉形式上端 (T2′−tau′)/2 は T2′ = S・tau′ = P
  ゆえ**同一の式**。n = 1 は ρ = 0 で L3/L4 がそのまま適用。

## 成果2（系・全称化）

- **COR-NONEMPTY**: mirror 帯は全 c ≥ 1・奇数 n ≥ 3 で非空。
  幅 = (2S + (c−1)(c·d2+2P))/2 > 0（各項正）。K2366 の实例ごと
  機械検証（4d2(T2−tau)+4 > d2²）が両端点閉形式の系として全称化。
  c = 1 では幅 = S は fwd 幅 T2 と一致（relabel 整合）。
- **COR-LAM0**: λ₀ < T₊ が AM-GM（P(d2−P) ≤ d2²/4）で一行証明。
  λ₀-witness ⟺ margin′ > 0 はそのまま、幾何的読みが完成。
- これで **3族すべての帯が両端点とも閉形式**（前向き: K2366、
  後退: 空・K2366、mirror: K2366 下端 + K2369 上端）。
  任意の metallic 収束分数ペアの witness λ 許容範囲が O(1) で
  読める。11×11 長期レーンのペア枝刈り（K2367/K2368 の F(a,b)
  証明書）の metallic 側が完全閉形式化。

## 成果3（kit・独立検証）

- kit: research/experiments/metallic-mirror-thigh-closedform-0300z-20261215/
  （README.md、MANIFEST-sha256、scripts/mir_thigh_closedform.py、
  data/{expected,bandlog}-mir-44.json、output/run{1,2,3}.{log,err}、
  output/mir-thigh-log.json）。
- MIRTHIGH_OK checks=52522 failures=0、3回実行 byte-identical
  （log・JSON の sha256 一致・stderr 空）、~0.4s/run、float 不使用。
- part E: K2366 方式の走査 engine を移植し c ∈ 1..12 × 奇数
  n ∈ 1..11 の72实例で t_high = (S−P)/2・amax 予測集合を完全再現。
- part F: 出版44行（K2367 expected_metallic.json・K2366
  band-log.json、data/ に verbatim 同梱・両ファイルの相互一致も
  検証）の t_high・t_low・amax_hi・nonempty・lam0_in・margin が
  閉形式・幅公式・margin 則と全行一致。
- part C/D: 行 x = 1 の広窓 argmin 72实例、行 x = 2..64+ の精确な
  行最小値と場合A/B分類・certified bound（gap ≥ x(x−1)/d2 または
  x(x−1)S）を全行検証。c = 1, n = 1 の min_gap = 2 は bound
  x(x−1)S = 2 でちょうど tight（kit の certified bound が
  達成されている実例）。
- 開発中バグなし。幅公式のローカル事前検証でテストコード側の
  括弧ミス（[S + (c−1)(cd2+2P)]/2 とすべき所を [2S+…] の分子
  括弧を落とした）を kit 作成前に発見・修正。c = 12, n = 5 の
  t_high = −34251599/2 は手計算でも確認（前セッション要約の
  「−34251599」は正しく、S−P = 3090529 − 37342128 = −34251599）。

## 残務・次への接続

- K2369 次課題 (a): unimodular 極小ペア基底への一般化（L4 の
  場合A/B二分の頑健性）。
- K2368 (a) の前向き側 blocker 両側挟み、(b) in-game 枝刈り実効
  測定、(c) 原点 E-論法の一般化は継続。
- KNOWLEDGE.md（ローカル）に前セッション（K2368 出版）と本
  セッションの記録を追記。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・開示）。
  パソコン到達不可（scheduled task 実行）。
