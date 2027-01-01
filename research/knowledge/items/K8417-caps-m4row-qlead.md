---
id: K8417
title: "CAPS クロス除数問題 T-FACTOR 余因子 Q_{a,t} の次数と最高次係数の全称決定: Lemma Q-LEAD (全整数 t ≥ 1・全整数 a で Q_poly(a,t) の x^t 係数は 0 (a 非依存)・[v^{t−1}] Q_poly(a,t) = 3t^t(a−5)・deg = t−1 ⟺ a ≠ 5) — t ≥ 4 は Vieta top-係数 + 完全次数列挙 + 2変数多項式恒等式 Σ = 4(S_L−6) + 2t(t−1) + [t(a−t) − t(t−1)] + [−2t(t−a) + t(t−1)] + [−t(t−1)] = 3t(a−5) の一様 hand proof、t ∈ {1,2,3} は陽な有限組立 (3(a−5), 12(a−5), 81(a−5))。K8413/K8414 で t ∈ [1,5] に確認されていた lead 観測を全 t・全 a に昇格し、a=5 が次数退化の唯一のスライスであることを確定"
kind: lemma
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t-factor-cofactor, leading-coefficient, degree-determination, degenerate-slice, hand-proof, vieta-top-coefficients, bivariate-identity, machine-verified-algebra, structural-result]
relations:
  - extends K8406
  - extends K8404
  - extends K8409
  - extends K8411
  - extends K8413
  - extends K8414
artifacts:
  - research/experiments/caps-m4row-qlead-20270101/README.md
  - research/experiments/caps-m4row-qlead-20270101/scripts/verify_qlead.py
  - research/experiments/caps-m4row-qlead-20270101/output/qlead_verification.json
  - research/experiments/caps-m4row-qlead-20270101/MANIFEST.sha256
scope: |
  K8406 T-FACTOR の余因子 Q_{a,t}(v)（NumL_a(a,t,v) =
  W_{a,t}(v)·Q_{a,t}(v) の積構造から定義される t-有界積の明示
  多項式）について、v での次数と最高次係数を全称的に決定する。
  K8413 (t=4: lead 768(a−5)) と K8414 (t=5: lead 9375(a−5)) の
  作業中に t ∈ [1,5] で確認された「lead(Q_t) = 3t^t(a−5)」の
  観測を、全整数 t ≥ 1・全整数 a で成立する定理に昇格する。
  本補題は積 Q_poly 自身の性質であり、T-FACTOR 恒等式
  NumL = W·Q の定義域仮定を必要としない（a=5 が全 t で
  次数が落ちる唯一のスライスであること、a ≥ 6 で lead が
  厳密正であることも従う）。
content: |
  **Lemma Q-LEAD (全称・hand proof + 機械検証代数)**:
  全整数 t ≥ 1・全整数 a で
  (i) Q_poly(a,t)（変数 x = v）の x^t 係数は 0（a に依存しない）、
      したがって deg_v Q_poly(a,t) ≤ t−1、
  (ii) [v^{t−1}] Q_poly(a,t) = 3t^t(a−5)、
  (iii) deg_v Q_poly = t−1 ⟺ a ≠ 5（a ≥ 6 では lead は厳密正）。

  証明: K8406 構成 Q_poly = q1+q2+q3+q4、
  q1 = (4A + 2(t−1)tB)L、q2 = C(t(a−t) − 2tx)、q3 = −2D、
  q4 = −(t−1)tE、A = ∏_{i=max(0,4−t)}^{3}(tx−i)、
  B = ∏_{i=max(0,4−t)}^{2}(tx−i)、L = ∏_{s=1}^{t−4}(tx+s)（空積=1）、
  C = ∏_{s=1}^{t−1}(tx+s)、D = ∏_{s=0}^{t−1}(tx+t−a−s)、
  E = ∏_{s=0}^{t−2}(tx+t−a−s)。次数簿記（全 t ≥ 1）:
  deg(A·L) = t、deg(B·L) = t−1、deg C = t−1、deg D = t、deg E = t−1。

  (i) x^t 係数は 3 つの top 寄与のみを受け取る:
      4[A·L]_t − 2t·C_{t−1} − 2·D_t = 4t^t − 2t^t − 2t^t = 0
      （[A·L]_t = t^{deg A}·t^{deg L} = t^t、C_{t−1} = t^{t−1}、
      D_t = t^t はいずれも a 非依存）。

  (ii) x^{t−1} 係数の完全次数列挙:
      4[A·L]_{t−1} + 2(t−1)t[B·L]_{t−1}
      + t(a−t)C_{t−1} − 2tC_{t−2} − 2D_{t−1} − (t−1)tE_{t−1}。
      t ≥ 4（一様）: Vieta top-係数
        A_4 = t⁴、A_3 = −6t³、B_3 = t³、
        L_{t−4} = t^{t−4}、L_{t−5} = t^{t−5}S_L、S_L = (t−4)(t−3)/2
          （t=4 では S_L = 0 で L_{t−5} 項は不在）、
        C_{t−2} = t^{t−2}S_C、S_C = t(t−1)/2、
        D_{t−1} = t^{t−1}(t² − ta − t(t−1)/2)、E_{t−1} = t^{t−1}
      により係数は t^{t−1}·Σ に帰着し、2 変数多項式恒等式
        Σ = 4(S_L−6) + 2t(t−1) + [t(a−t) − t(t−1)]
            + [−2t(t−a) + t(t−1)] + [−t(t−1)] = 3t(a−5)
      （kit G5 が直接構成で厳密検証）から
      [v^{t−1}] Q_poly = 3t^t(a−5)。
      t = 3（陽）: 4A_2 + 12B_2 + [3(a−3)C_2 − 6C_1] − 2D_2 − 6E_2
                   = 81(a−5)。
      t = 2（陽）: 4A_1 + 4B_1 + [2(a−2)C_1 − 4C_0] − 2D_1 − 2E_1
                   = 12(a−5)。
      t = 1（陽）: Q_poly = [3(a−5)]（恒等）。

  (iii) lead は a = 5 のときのみ 0。(i) と合わせて a=5 スライスで
      次数が落ち、それ以外では deg = t−1。

  副次的结果（系）:
  - a ≥ 6（任意の t ≥ 1）で Q_t(a,v) は次数ちょうど t−1 で
    最終的に正。よって NumL_a(a,t,v) = W_t·Q_t は v 大で W_t の
    符号に従う。
  - a = 5 は全 t で deg Q_t < t−1 となる唯一のスライス。
  - K8413/K8414 で使った t=4 lead 768(a−5)、t=5 lead
    9375(a−5) は単一の全称公式 3t^t(a−5) の实例になる。

  文脈（T-FACTOR 恒等式の定義域）: 恒等式 NumL = W_t·Q_poly は
  t ∈ [1,12]、a ∈ [max(t+2,4), t+16]、v ∈ [0,a] の完全格子で
  機械検証（kit G1、2,969 チェック）。領域外の失敗 witness
  (t,a,v) ∈ {(1,2,1), (1,3,2), (2,3,2)} を pin（K8404 の
  T1 境界 a ≥ 4 と整合）。

  検証キット: verify_qlead.py（stdlib のみ・完全厳密・決定論的・
  フェイルクローズド）。8 ゲート 6,276 チェック ~0.4 秒、
  tamper 9/9 検出、出力 JSON は再実行でバイト一致
  (md5 c567894726f3a2022675eb0a8479ba52)。
  機械検証と hand proof の範囲: t ≥ 4・全 a は一様 hand proof
  （代数成分は Vieta 主張 t ∈ [4,12] と 2 変数恒等式を機械検証、
  項列挙は G6 で実際の積と照合）、t ∈ {1,2,3} は陽な有限組立
  （G8、a について線形で a ∈ [1,25] を検証）、
  t ∈ [1,12] × a ∈ [1,25] は補題全文の直接格子検証（G2、
  a についての仿射性（傾き 3t^t・a=5 で零）込みで per-t の
  全 a 主張を独立に証明）。
