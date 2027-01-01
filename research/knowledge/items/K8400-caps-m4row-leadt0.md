---
id: K8400
title: "CAPS クロス除数問題 d_k(t) の帯構造: Theorem LEAD-T0 (NumL_a の t 次数は a+1・首項係数 c_a(v) = 2(v+1)^{a−4}v³ − (v+1)^{a−1} − v^{a−1} により d_{a+1}(0) = (a+1)!·c_a(v)) + Corollary LEAD-T0-A67 (a∈{6,7} は全 v≥1 で c<0・展開全係数正) + BAND-NECESSARY-14 (t≥1 の負は帯 [a−t, a+1] 内・a≤14 センサス・a≥15 で7反例 pin) — K8389 例外5盤面の理論的説明と K8399 ROW-SUFFIX LAW の根拠"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, lead-coefficient, degree-structure, t0-column, band-structure, band-necessary, lowdiag-nonneg, sign-flip, expansion-proof, census-observations, counterexamples, k8389-explanation, row-suffix-law-foundation, numl-polynomial-structure]
relations:
  - extends K8365
  - extends K8377
  - extends K8389
  - extends K8398
  - extends K8399
  - related K8396
  - related K8397
artifacts:
  - research/experiments/caps-m4row-leadt0-20270101/README.md
  - research/experiments/caps-m4row-leadt0-20270101/scripts/verify_leadt0.py
  - research/experiments/caps-m4row-leadt0-20270101/output/leadt0_verification.json
  - research/experiments/caps-m4row-leadt0-20270101/MANIFEST.sha256
scope: |
  K8399 の探索で発見した ROW-SUFFIX LAW (D(p,n) の違反集合は p の接尾辞) の
  理論的基盤を確定する。NumL_a を t の多項式と見たときの構造 (次数・首項係数)
  から t=0 列の符号の核心を全称定理として引き出し、K8389 の例外5盤面の
  位置づけ (なぜ (6,2),(6,3),(6,4),(7,2),(8,2) だけが d_{M+5}(0) ≤ 0 か) を
  理論化する。

  **Theorem LEAD-T0 (全称・hand proof)**: NumL_a(a,t,v) の t 次数は a+1
  (t2,t4,t6 が t^{a+1} 項を持つ。t1,t3,t5 は次数 ≤ a)。首項係数は
  c_a(v) = 2(v+1)^{a−4}v³ − (v+1)^{a−1} − v^{a−1}。よって
  d_{a+1}(0) = (a+1)!·c_a(v) かつ k ≥ a+2 で d_k ≡ 0。
  証明: t2 の首項 2·t²·(v+1)^{a−4}t^{a−4}·(tv)³、t4 の首項 −t²·(v+1)^{a−1}t^{a−1}、
  t6 の首項 −t²·(tv)^{a−1}。(a+1)次差分 = (a+1)!×首項係数。

  **Corollary LEAD-T0-A67 (全称)**: −c_6(v) = v⁴+8v³+10v²+5v+1、
  −c_7(v) = 9v⁴+18v³+15v²+6v+1 (いずれも全係数正・v⁵ 項は 1+1−2=0 で
  厳密キャンセル)。よって d₇(0) < 0 on 全 (6,v) 盤面、d₈(0) < 0 on 全 (7,v)
  盤面 (v ≥ 1)。a ≥ 8 では (7−a)v^{a−2} + O(v^{a−3}) により大きな v で
  c > 0 に転じる。最初の転換点 v*: a=8:12, a=9:8, a=10:6, a=11:6, a=12:5,
  a=13:5, a=14:5 (pin)。

  **Observation T0-BAND-VANISH (有限)**: c_a(v) > 0 なら t=0 の負の帯は
  k=a+1 の点のみならず全体が消失する ((8,v): v≤11 で帯 {9}/{8,9}/{7,8,9}、
  v≥12 で空。a=9 v≥8、a=10 v≥6 でも同様)。

  **Observation BAND-NECESSARY-14 (有限・境界 pin)**: t ≥ 1, a ≤ 14 では
  d_k(t) < 0 ⟹ a−t ≤ k ≤ a+1。D(p,n) では D(p,n) < 0 (p ≤ M) ⟹ n ≥ a−M−1、
  違反 p 集合 ⊆ [a+1−n, M+1] — **K8399 ROW-SUFFIX LAW の根拠**
  (違反は p = a+1−n より前には始まれない)。a ≥ 15 で法則は破れ、窓
  a∈[15,20], v≤40, t≤8 で正確に7件の反例 (すべて v=2):
  (a,2,t=1,k=a−2) for a=15..20 と (20,2,t=2,k=a−3)。値 pin 済み。

  **Observation LOW-DIAG-NONNEG-14 (有限)**: t ≥ 1, k+t ≤ a−1, a ≤ 14 で
  d_k(t) ≥ 0 (構造的ゼロ許容: d₀(0)=0 恒等・NumL_a(a,1,v)=0 盤面)。
  同じ7反例が a ≥ 15 で破る。

  **Observation T0-LO-V2 (有限)**: (a,2) で d_{a−1}(0) < 0 (a=6..20)。
  v=2 の t=0 帯は [a−1, a+1]。M+5 ∈ [a−1,a+1] ⟺ a ≤ 8 (v=2 は M=⌊(a−1)/3⌋)
  が K8389 の v=2 例外 {(6,2),(7,2),(8,2)} を説明。v=3 帯 [a,a+1] が
  (6,3) を、(6,4) は帯 [a,a+1] (a=6) で説明され、K8389 の5盤面の
  位置づけが理論化された。

evidence: |
  検証 kit research/experiments/caps-m4row-leadt0-20270101/
  (README.md + scripts/verify_leadt0.py + output/leadt0_verification.json
  + MANIFEST.sha256): 7ゲート 22,102チェック ALL PASS (8.4秒)・決定論的
  (byte-identical 再実行)・stdlib のみ・完全数・fail-closed。
  G1-LEADID 637 (d_{a+1}(0)=(a+1)!·c_a(v)、a∈[6,18], v∈[2,50]) /
  G2-A67 1220 (−c_6/−c_7 係数 pin・v⁵ キャンセル込み・全係数正・v∈[1,300]
  値一致・c<0・転換点 pin) / G3-DEG 2052 (d_{a+2}≡0) /
  G4-VANISH 92 ((8,v) 帯消失 + a=9,10) /
  G5-BAND 1680 (BAND-NECESSARY a≤14 + 反例7件 pin と完全性確認) /
  G6-LOWDIAG 16386 (LOW-DIAG-NONNEG a≤14 + T0-LO-V2 + d₀(0)=0) /
  G7-TIE 35 (K8389 5盤面整合・窓内負は5件のみ・K8399 12違反 pin 整合)。
  なお G5/G6 の当初版は a≤20 で主張し過ぎており、a≥15 の7反例で FAIL した
  のち正確な適用範囲 (a≤14) と反例 pin に修正した — 反例の発見自体が
  本 kit の成果の一部。check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem LEAD-T0 と Corollary LEAD-T0-A67 は全称・hand proof 付き
  (次数解析と (a+1)!×首項係数、および全係数正の展開)。観測4件
  (T0-BAND-VANISH・BAND-NECESSARY-14・LOW-DIAG-NONNEG-14・T0-LO-V2) は
  有限センサスであり定理として主張しない。BAND-NECESSARY の a≥15 反例は
  観測の適用範囲の正確な境界として pin した。verdicts は不消費。
  全行 adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
