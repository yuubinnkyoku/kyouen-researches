---
id: K8455
title: "CAPS クロス除数問題 d₁₇(0) の完全ゼロ集合: Theorem T17-EXACT (全整数 a ≥ 18, v ≥ 0 で d₁₇(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−18)/17⌋、a ≥ 21 で帯外厳密正; 例外行3本を完全特徴化: a=18 は v ∈ {1,2} 負 (−67841902168418746368000, −37210599001745649672192000) (a=k+1 行13例連続)、a=19 は v ∈ {1,2} 負 (−2348501308278665379840000, −255190634416747329011712000) — **a=k+2 行が2負点 {1,2} を持つ初の k** (単一負点パターン k=9..16 の8例連続を破る・K8452 覗き予報どおり)、a=20 は v=1 のみ負 (−41800464857986089615360000) — a=k+3 負行は4例目、a=k+4 行 (a=21) は清浄 (d₁₇(21,1) = 291907528030707127418880000 > 0) — **K8452 k=17 覗きによる予報 (w(17)=3・例外3行 a=18,19,20・a=k+2 行2負点) を全称証明で確定** (例外帯幅が事前判明した3例目の k)、t=0 列を k ≤ 17 全域で完全確定。**閾値法則の第10予言的消費**: 帯外証明書基底は a ≥ 47 = a₀(17) (K8422 THRESH-FLIP、N=30 が機械確認最小・N=29 は Taylor 証明書不全、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47 = a₀(5..17))。機構: K8419 BRACKET-DECOMP の第11消費として B17 = 136d₁₅+1360d₁₄+7140d₁₃+24752d₁₂+61880d₁₁+116688d₁₀+170170d₉+194480d₈+175032d₇+123760d₆+68068d₅+28560d₄+8840d₃+1904d₂+255d₁ (d₁₅ を含む最初のブラケット・再結合は K8451 の d₁₅ 例外行3本 (a=16,17,18) により a ≥ 19)、PAIR-16-17 (16(17v−m) − 17(16v−m) = m ≥ 0) と新補題 G17-POS (s = 16v−a+16 置換で 16¹⁶G17 = 17^{a−17}R₁₇ − 17·16^{a−17}R₁₆、E47_i = 17³⁰P_i − 17·16³⁰S_i が a=47 中心の全正 Taylor 証明書で全称正、定数 17·16³⁰/17³⁰ は a=47 で厳密)。**補題 TT-POS-T17 (TT-POSITIVITY の t=17 拡張)**: NumL(17) の完全ゼロ集合と帯外正性を a ≥ 18 で全称証明 (s = 17v−(a−17) 置換、C17_i の a=19 中心全非負 Taylor 証明書 (per-係数最小基底は {6,10,14,16,17,18,19} に散らばるが一様基底19 = k+2 が支配) + 例外 (18,17) の s_min=16 全正証明書)。T-FACTOR t=17 は a ≥ 17 で成立。a=35..46 の12スライスは band₁₇=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12 と増加)。**k=18 覗き (有限観測)**: d₁₈(22,1) = −3751170889395244766330880000 < 0 で **a=k+4 行が負になる初の k** — 例外帯幅の初の跳躍 w(18)=4 (K8437 BANDWIDTH センサスの w=4 段 (k=18 開始) と整合)、a=k+1 行と a=k+2 行がともに2負点 {1,2} — T18-EXACT は例外4行 (a=19 {1,2}, a=20 {1,2}, a=21 {1}, a=22 {1}) を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, band-width-jump, bandwidth-confirmation, t18-forecast]
relations:
  - extends K8406
  - extends K8409
  - extends K8411
  - extends K8413
  - extends K8414
  - extends K8418
  - extends K8420
  - extends K8422
  - extends K8424
  - extends K8426
  - extends K8428
  - extends K8431
  - extends K8433
  - extends K8437
  - extends K8450
  - extends K8451
  - extends K8452
  - depends-on K8404
  - depends-on K8406
  - depends-on K8407
  - depends-on K8409
  - depends-on K8411
  - depends-on K8413
  - depends-on K8414
  - depends-on K8417
  - depends-on K8418
  - depends-on K8419
  - depends-on K8420
  - depends-on K8422
  - depends-on K8423
  - depends-on K8424
  - depends-on K8426
  - depends-on K8428
  - depends-on K8431
  - depends-on K8433
  - depends-on K8437
  - depends-on K8450
  - depends-on K8451
  - depends-on K8452
  - related K8425
  - related K8446
  - related K8449
scope: |
  t=0 列の k=17 スライス d₁₇(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8452 (k=16) に続き k=17 を全称解決し、t=0 列を
  k ≤ 17 全域で完全確定する。k=17 は (1) **K8452 k=17 覗き予報の
  全称確定** (例外帯3行 a=k+1, k+2, k+3 と a=k+2 行の2負点 {1,2}
  が予報どおり — 例外帯幅が前の k と同じである事前に判明した
  3例目の k)、(2) 証明書基底が K8422 THRESH-FLIP の法則の第10予言的
  消費 (a₀(17) = 47、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47 =
  a₀(5..17) が10例連続で予言的中、N=30 の最小性も機械確認)、
  (3) K8419 ブラケット係数公式の k=17 インスタンス B17 が d₁₅ を
  初めて含み、d₁₅ の再結合定義域が K8451 の例外行3本 (a=16,17,18)
  により a ≥ 19 になる (d₁₂→d₁₃→d₁₄→d₁₅ とスキップ構造が更に
  1つ上の k に移動)、(4) 基底直下の非例外スライスが band₁₇=1 を
  持つのが12スライス (a=35..46) になる (スライス数 1→3→4→6→7→
  9→10→12)、(5) **k=18 覗きで a=k+4 行が初めて負** (d₁₈(22,1) <
  0) — 例外帯幅の初の跳躍 w(18)=4 を有限観測で pinned、の5点で
  構造的に新しい。証明は t16 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 → 小ケース
  多項式閉包) で、全物体を新規生成し、決定論的検証キット
  (8ゲート 100,485 チェック・tamper 10/10 fail-closed) で機械検証。
proof-sketch: |
  d₁₇ = NumL(17) − 17NumL(16) + 136NumL(15) − … + 17NumL(1)
  (交互二項、NumL(0)=0)。band₁₇ = (a−18)//17。
  (i) v ≤ band₁₇: DK-ZEROS k=17 (K8406) と BOARD-ZEROS。
  (ii) band₁₇ < v ≤ band₁₆: NumL(1..16)=0 なので d₁₇ = NumL(17)
      > 0 (TT-POS-T17)。
  (iii) v ≥ band₁₆+1, a ≥ 47: d₁₇ = M₁₇ + B₁₇ (K8419)。
      B₁₇ = 136d₁₅ + … + 255d₁ ≥ 0 (T15..T1-EXACT、d₁₅ は
      K8451 例外行 a=16,17,18 により a ≥ 19、使用は a ≥ 47)。
      PAIR-16-17 (16(17v−m) − 17(16v−m) = m ≥ 0) より
      M₁₇ ≥ W₁₆G₁₇/(16^{a−17}(16v−a+17))。
      G17-POS: s = 16v−a+16, u = a−16+s = 16v とおくと
      16¹⁶G₁₇ = 17^{a−17}R₁₇ − 17·16^{a−17}R₁₆ で、
      a ≥ 47 では 17(16/17)^{a−17} ≤ 17·16³⁰/17³⁰ (a=47 で
      厳密相等・K8422 THRESH-FLIP 第10消費) と S_i(a) > 0 から
      c_i = 17^{a−17}P_i − 17·16^{a−17}S_i ≥ 17^{a−47}E47_i > 0
      (E47_i = 17³⁰P_i − 17·16³⁰S_i、S_i と E47_i は a=47 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {21..46} (基底 a₀(17)=47 未満): per-a 完全多項式
      恒等式。a ∈ {21..34} は v=1 シフト全正、a ∈ {35..46} は
      band₁₇=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452 の前例構造の12スライス版)。
  (v)-(vii) 例外行 a=20 (p(w+2) 全正)、a=19 (p(w+3) 全正・
      2負点)、a=18 (p(w+3) 全正・2負点)。
  TT-POS-T17: s = 17v−(a−17) 置換で P₁₇(a,s) = 17¹⁶Q₁₇(a,(a−17+s)/17)
      の係数 C17_i (deg_a ≤ 17) が a=19 中心全非負 Taylor 証明書
      (const > 0) を持ち、例外 (18,17) は P₁₇(18, 16+w) の
      s_min=16 全正証明書で閉じる (v=1 で s=16)。
evidence: |
  検証キット caps-m4row-t17exact-20270101 (research/experiments/
  caps-m4row-t17exact-20270101/)。scripts/verify_t17exact.py は
  stdlib 仅・決定論的・fail-closed、8ゲート ALL PASS
  (100,485 チェック ~19.0 秒、再実行で byte-identical、
  出力 md5 dd29336968802220113d771fe74881db)。tamper 10/10
  検出 (band, q17lead, p0lead, tay-e47, tay-s, engine-t17,
  d1817, e47id, b17coeff, c17tt)。k=18 覗きピン (d₁₈(19..23,
  v∈{1,2}) 10点) は G5 に有限観測として収め、全称主張とは
  明確に区別。11×11 空盤は UNKNOWN のまま、verdicts 不消費。
