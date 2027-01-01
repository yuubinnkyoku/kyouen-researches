---
id: K8471
title: "CAPS クロス除数問題 d₁₉(0) の完全ゼロ集合: Theorem T19-EXACT (全整数 a ≥ 20, v ≥ 0 で d₁₉(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−20)/19⌋、a ≥ 24 で帯外厳密正; 例外行4本を完全特徴化: a=20 は v ∈ {1,2} 負 (−149684816450807324983296000, −202418685598694911285395456000) (a=k+1 行15例連続)、a=21 は v ∈ {1,2} 負 (−6889071158734993477337088000, −7263973987851702960254287872000) — a=k+2 行2負点は3例目、a=22 は v=1 のみ負 (−188928629424564331566071808000) — a=k+3 負行は6例目、a=23 は v=1 のみ負 (−1523686166429469317800132608000) — **a=k+4 行が負になる2例目の k (K8461 k=19 覗きによる有限観測予報を全称証明で確定)**、a=k+5 行 (a=24) は清浄 (d₁₉(24,1) = 133080187088922943372048465920000 > 0) — **w(19)=4・例外帯4行 a=20,21,22,23 は w=4 段の初の反復として確定** (K8461 k=19 覗き予報どおり)、t=0 列を k ≤ 19 全域で完全確定。**閾値法則の第12予言的消費**: 帯外証明書基底は a ≥ 55 = a₀(19) (K8422 THRESH-FLIP、N=36 が機械確認最小・N=35 は E54_i Taylor 証明書不全、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55 = a₀(5..19))。機構: K8419 BRACKET-DECOMP の第13消費として B19 = 171d₁₇+1938d₁₆+11628d₁₅+46512d₁₄+135660d₁₃+302328d₁₂+529074d₁₁+739024d₁₀+831402d₉+755820d₈+554268d₇+325584d₆+151164d₅+54264d₄+14535d₃+2736d₂+323d₁ (d₁₇ を含む最初のブラケット・再結合は K8455 の d₁₇ 例外行3本 (a=18,19,20) により a ≥ 21)、PAIR-18-19 (18(19v−m) − 19(18v−m) = m ≥ 0) と新補題 G19-POS (s = 18v−a+18 置換で 18¹⁸G19 = 19^{a−19}R₁₉ − 19·18^{a−19}R₁₈′、E55_i = 19³⁶P_i − 19·18³⁶S_i が a=55 中心の全正 Taylor 証明書で全称正、定数 19·18³⁶/19³⁶ は a=55 で厳密)。**補題 TT-POS-T19 (TT-POSITIVITY の t=19 拡張)**: NumL(19) の完全ゼロ集合と帯外正性を a ≥ 20 で全称証明 (s = 19v−(a−19) 置換、C19_i の a=21 中心全非負 Taylor 証明書 (per-係数最小基底は {6,11,15,17,18,19,20,21} に散らばるが一様基底21 = k+2 が支配) + 例外 (20,19) の s_min=18 全正証明書)。T-FACTOR t=19 は a ≥ 19 で成立。a=39..54 の16スライスは band₁₉=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12→14→16 と増加)。**k=20 覗き (有限観測)**: d₂₀(24,1) < 0 で a=k+4 行は3例目、d₂₀(25,1) > 0 で a=k+5 行は清浄 — **w(20)=4 は w=4 段の3回連続** (a=21 {1,2}, a=22 {1,2}, a=23 {1}, a=24 {1} は k=18,19 と同形状) — T20-EXACT は例外4行 (a=21 {1,2}, a=22 {1,2}, a=23 {1}, a=24 {1}) を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, t20-forecast]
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
  - extends K8455
  - extends K8461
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
  - depends-on K8455
  - depends-on K8461
  - related K8456
  - related K8458
scope: |
  t=0 列の k=19 スライス d₁₉(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8461 (k=18) に続き k=19 を全称解決し、t=0 列を
  k ≤ 19 全域で完全確定する。k=19 は (1) **K8461 k=19 覗き予報の
  全称確定** (例外帯4行 a=k+1..k+4 と a=k+1/a=k+2 行の2負点 {1,2}、
  a=k+4 行の単一負点が予報どおり — w=4 段の初の反復)、
  (2) 証明書基底が K8422 THRESH-FLIP の法則の第12予言的消費
  (a₀(19) = 55、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55
  = a₀(5..19) が12例連続で予言的中、N=36 の最小性も機械確認)、
  (3) K8419 ブラケット係数公式の k=19 インスタンス B19 が d₁₇ を
  初めて含み、d₁₇ の再結合定義域が K8455 の例外行3本
  (a=18,19,20) により a ≥ 21 になる (d₁₃→d₁₄→d₁₅→d₁₆→d₁₇ と
  スキップ構造が更に1つ上の k に移動)、(4) 基底直下の非例外
  スライスが band₁₉=1 を持つのが16スライス (a=39..54) になる
  (スライス数 1→3→4→6→7→9→10→12→14→16)、(5) **k=20 覗きで
  w(20)=4 が3回連続** (a=k+4 行負は3例目、a=k+5 行清浄、
  k=18,19 と同形状) を有限観測で pinned、の5点で構造的に
  新しい。証明は t18 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 →
  小ケース多項式閉包) で、全物体 (Q19C, C19, C19_TAY21,
  EXC2019, P, S, E55, S_TAY55, E_TAY55, D19_a×35, B19_COEFF)
  を新規生成し、決定論的検証キット (8ゲート 114,329
  チェック・tamper 10/10 fail-closed) で機械検証。
proof-sketch: |
  d₁₉ = NumL(19) − 19NumL(18) + 171NumL(17) − 969NumL(16)
      + 3876NumL(15) − … + 19NumL(1) (交互二項、NumL(0)=0)。
  band₁₉ = (a−20)//19。
  (i) v ≤ band₁₉: DK-ZEROS k=19 (K8406) と BOARD-ZEROS。
  (ii) band₁₉ < v ≤ band₁₈: NumL(1..18)=0 なので d₁₉ = NumL(19)
      > 0 (TT-POS-T19)。
  (iii) v ≥ band₁₈+1, a ≥ 55: d₁₉ = M₁₉ + B₁₉ (K8419)。
      B₁₉ = 171d₁₇ + … + 323d₁ ≥ 0 (T17..T1-EXACT、d₁₇ は
      K8455 例外行 a=18,19,20 により a ≥ 21、使用は a ≥ 55)。
      PAIR-18-19 (18(19v−m) − 19(18v−m) = m ≥ 0) より
      M₁₉ ≥ W₁₈G₁₉/(18^{a−19}(18v−a+19))。
      G19-POS: s = 18v−a+18, u = a−18+s = 18v とおくと
      18¹⁸G₁₉ = 19^{a−19}R₁₉ − 19·18^{a−19}R₁₈′ で、
      a ≥ 55 では 19(18/19)^{a−19} ≤ 19·18³⁶/19³⁶ (a=55 で
      厳密相等・K8422 THRESH-FLIP 第12消費) と S_i(a) > 0 から
      c_i = 19^{a−19}P_i − 19·18^{a−19}S_i ≥ 19^{a−55}E55_i > 0
      (E55_i = 19³⁶P_i − 19·18³⁶S_i、S_i と E55_i は a=55 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {24..54} (基底 a₀(19)=55 未満): per-a 完全多項式
      恒等式。a ∈ {24..38} は v=1 シフト全正、a ∈ {39..54} は
      band₁₉=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452/K8455/K8461 の前例構造の16スライス版)。
  (v)-(viii) 例外行 a=23 (p(w+2) 全正・a=k+4 は2例目)、a=22
      (p(w+2) 全正)、a=21 (p(w+3) 全正・2負点)、a=20
      (p(w+3) 全正・2負点)。
  TT-POS-T19: s = 19v−(a−19) 置換で P₁₉(a,s) = 19¹⁸Q₁₉(a,(a−19+s)/19)
      の係数 C19_i (deg_a ≤ 19) が a=21 中心全非負 Taylor 証明書
      (const > 0) を持ち、例外 (20,19) は P₁₉(20, 18+w) の
      s_min=18 全正証明書で閉じる (v=1 で s=18)。
evidence: |
  検証キット caps-m4row-t19exact-20270101 (research/experiments/
  caps-m4row-t19exact-20270101/)。scripts/verify_t19exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (114,329 チェック ~29.3 秒、再実行で byte-identical、
  出力 md5 35a04d1f2ed309be6528c3304b677ace)。tamper 10/10
  検出 (band, q19lead, p0lead, tay-e, tay-s, engine-t19,
  d1920, e55id, b19coeff, c19tt)。k=20 覗きピン (d₂₀(21..25,
  v∈{1,2}) 10点) は G5 に有限観測として収め、全称主張とは
  明確に区別。11×11 空盤は UNKNOWN のまま、verdicts 不消費。
