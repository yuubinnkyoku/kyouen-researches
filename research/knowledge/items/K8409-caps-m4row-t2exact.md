---
id: K8409
title: "CAPS クロス除数問題 d₂(0) の完全ゼロ集合: Theorem T2-EXACT (全整数 a ≥ 6, v ≥ 0 で d₂(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−3)/2⌋、帯外厳密正) — K8406 DK-ZEROS の k=2 逆方向 (帯外に追加ゼロなし) を全称証明。3レジーム hand proof: 帯内は6項分解消滅 (DK-ZEROS k=2)、中間は K8406 T2-THRESHOLD、尾部 v ≥ a−1 は新ペアリング不等式 (2v−m ≥ 2(v−m)) で d₂ ≥ ∏(v−m)·B(v)、B(v) = 2^{a−2}Q₂(v) − 6(a−5)(v−a+2) が線形・正傾き・B(a−1) ≥ 46a+30 > 0。LOW-DIAG-NONNEG-V4 の k=2 スライス構造ゼロ予言 (v≥4 側で a ≥ 2v+3 にゼロ)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, low-diag-nonneg-v4, k8406-converse, closed-form]
relations:
  - extends K8406
  - extends K8404
  - related K8400
  - related K8403
  - related K8405
  - related K8407
  - related K8408
artifacts:
  - research/experiments/caps-m4row-t2exact-20270101/README.md
  - research/experiments/caps-m4row-t2exact-20270101/scripts/verify_t2exact.py
  - research/experiments/caps-m4row-t2exact-20270101/output/t2exact_verification.json
  - research/experiments/caps-m4row-t2exact-20270101/MANIFEST.sha256
scope: |
  t=0 列の k=2 スライス d₂(0)|(a,v) のゼロ集合を完全に決定する。
  K8406 (T-FACTOR) の Corollary DK-ZEROS は全 k で
  d_k(0) = 0 for v ≤ ⌊(a−1−k)/k⌋ (帯内ゼロ) を与えるが、逆向き
  (帯外に追加のゼロがない) は与えない。本項目は k=2 で逆向きを
  含む完全決定を全称証明する。

  **Theorem T2-EXACT (全称・hand proof)**: 全整数 a ≥ 6, v ≥ 0:
  d₂(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−3)/2⌋。帯外では厳密に正。

  証明 (3 レジーム、d₂ = NumL(2) − 2NumL(1) + NumL(0)、
  NumL(0) ≡ 0):
  (i) 帯内 v ≤ ⌊(a−3)/2⌋: v ≤ a−2 より T1 (K8404) で NumL(1)=0、
  d₂ = NumL(2)。NumL(2) の 6 項は各々消滅: v=0 は tv 因子、
  v ≥ 1 は j=2v+2 ∈ [4,a−1] (t1..t4 の N−j 積) と i=2v ∈ [0,a−1]
  (t5/t6 の tv−i 積)。DK-ZEROS (K8406) の k=2 場合に一致。
  (ii) 中間 ⌊(a−3)/2⌋ < v ≤ a−2: T1 で NumL(1)=0、d₂ = NumL(2) >
  0 (K8406 T2-THRESHOLD: NumL(2) = ∏_{m=0}^{a−3}(2v−m)·Q₂(v)、
  Q₂(v) = 12(a−5)v − 2a²+10a+4、唯一の根 v₀ = a/6 − 1/(3(a−5)) <
  (a−1)/2、帯外では全因子と Q₂ が正。この正値性は K8407
  TT-POSITIVITY-T18 で t ∈ [1,8] に一般化済み)。
  (iii) 尾部 v ≥ a−1 (新規): T-FACTOR (K8406) と T1 (K8404) の
  閉形式 NumL(2) = ∏_{m=0}^{a−3}(2v−m)·Q₂(v)、NumL(1) =
  3(a−5)∏_{m=0}^{a−2}(v−m) を使う。ペアリング 2v−m ≥ 2(v−m)
  (m ≥ 0) より ∏(2v−m) ≥ 2^{a−2}∏_{m=0}^{a−3}(v−m)、Q₂(v) > 0
  (増加・Q₂(a−1) = 2(5a²−31a+32) > 0) を掛けて
  d₂ ≥ ∏_{m=0}^{a−3}(v−m)·B(v)、B(v) := 2^{a−2}Q₂(v) −
  6(a−5)(v−a+2)。B は v の一次式で傾き (a−5)(12·2^{a−2}−6) > 0
  (a ≥ 6)、よって B(v) ≥ B(a−1) = 2^{a−2}·2(5a²−31a+32) −
  6(a−5)。a ≥ 6 で 5a²−31a+32 ≥ 26 (a=6 で 26・増加) かつ
  2^{a−2} ≥ a より B(a−1) ≥ 52a − 6(a−5) = 46a+30 > 0。
  ゆえに d₂ > 0。

  **構造的帰結 (LOW-DIAG-NONNEG-V4, K8400)**: k=2 スライスは
  v ≥ 4 側で厳密正ではない — a ≥ 2v+3 の盤面 (例: (11,4),
  (12,4), (13,4), (13,5), …) で d₂(0) = 0 は構造的ゼロ。
  非負性は維持され、厳密正は T2-EXACT 帯で正確に修飾される。
  v4low kit (K8408) の統合 k-rule センサス・G7 がこの規則を
  消費する。深部センサスの k=2 ゼロ (11,4),(12,4) の説明完了。

  **開放課題**: T3-EXACT (k=3 の帯外、K8406 の Q₃ 正定値で
  帯内/中間は同一論法、尾部は Q₃ の次数が上がる)、一般 k の
  EXACT (k ≥ 3 で DK-ZEROS 帯外に追加ゼロがないこと)。

evidence: |
  専用 kit research/experiments/caps-m4row-t2exact-20270101/
  (README.md + scripts/verify_t2exact.py +
  output/t2exact_verification.json + MANIFEST.sha256):
  6 ゲート ALL PASS (~0.5 秒)・決定論的 (byte-identical 再実行
  md5 一致)・stdlib のみ・完全数・fail-closed。
  G1-REG 1,094+840+195 (NumL(0) ≡ 0・T1 閉形式 779・T2 積形式は
  各 a ∈ [6,40] で v 多項式恒等式として完全証明 (a+1 点 vs
  次数 ≤ a)・Q₂ 根位置 v₀ < (a−1)/2 を Fractions で a ∈ [6,200]) /
  G2-BAND 376 + 6 項分解 2,256 (帯内で 6 項が各々消滅する機構を
  機械検証) / G3-MID 394 / G4-TAIL 3,465 + 295 (厳密閉形式・
  ペアリング因子的恒等式 (2v−m) − 2(v−m) = m の逐次検証・
  積不等式 d₂ ≥ ∏·B(v)・B の傾きピン・B(a−1) の形式と正値
  (a ∈ [6,300])・二次式ピン) / G5-CENSUS 1,377 (ゼロ集合が
  帯と厳密一致、帯外 1,098 点全て正、a ∈ [6,30] ∪ {50,100} ×
  v ∈ [0,50]) / G6-DKX 764 (DK-ZEROS k ∈ {1,2,3} 交差タイ)。
  捏造テスト 8 種 fail-closed 確認 (帯境界 +1・Q₂ 係数 12→13・
  T1 定数 3→4・ペアリング因子恒等式 m→m+1・B 傾き −6→−7・
  engine t3 係数 −2→−1・G6 帯公式 +1・二次式ピン 26→27、
  いずれも exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T2-EXACT は hand proof 付き全称定理。エピステミック
  階層: (i) レジーム (i)/(ii) は K8404 (T1) と K8406
  (T-FACTOR/T2-THRESHOLD/DK-ZEROS) の既証明全称定理の上に
  構成、(ii) レジーム (iii) のペアリング不等式と B の符号解析は
  hand proof (機械は因子的恒等式・傾き・B(a−1)・有限ピンで
  支持)、(iii) G5 ゼロ集合厳密一致は有限センサス (全称性は
  hand proof が担う)。verdicts は不消費。全行 adoption-pending
  scratch。WIN/LOSS 判定は chain owner 専権。
