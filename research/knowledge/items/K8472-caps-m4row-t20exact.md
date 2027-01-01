---
id: K8472
title: "CAPS クロス除数問題 d₂₀(0) の完全ゼロ集合: Theorem T20-EXACT (全整数 a ≥ 21, v ≥ 0 で d₂₀(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−21)/20⌋、a ≥ 25 で帯外厳密正; 例外行4本を完全特徴化: a=21 は v ∈ {1,2} 負 (−7454264445702433880801280000, −15666532379867486249686794240000) (a=k+1 行16例連続)、a=22 は v ∈ {1,2} 負 (−389202098807852830965104640000, −788872498466491801857286471680000) — a=k+2 行2負点は4例目、a=23 は v=1 のみ負 (−12631351898864419174864650240000) — a=k+3 負行は7例目、a=24 は v=1 のみ負 (−177177445048239141382048972800000) — **a=k+4 行が負になる3例目の k (K8461/K8471 k=20 覗きによる有限観測予報を全称証明で確定)**、a=k+5 行 (a=25) は清浄 (d₂₀(25,1) = 6428487718370481764875370496000000 > 0) — **w(20)=4・例外帯4行 a=21,22,23,24 は w=4 段の3回連続として確定** (K8461/K8471 覗き予報どおり)、t=0 列を k ≤ 20 全域で完全確定。**閾値法則の第13予言的消費**: 帯外証明書基底は a ≥ 59 = a₀(20) (K8422 THRESH-FLIP、N=39 が機械確認最小・N=38 は E58_i Taylor 証明書不全 (行 i=19)、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59 = a₀(5..20))。機構: K8419 BRACKET-DECOMP の第14消費として B20 = 190d₁₈+2280d₁₇+14535d₁₆+62016d₁₅+193800d₁₄+465120d₁₃+881790d₁₂+1343680d₁₁+1662804d₁₀+1679600d₉+1385670d₈+930240d₇+503880d₆+217056d₅+72675d₄+18240d₃+3230d₂+360d₁ (d₁₈ を含む最初のブラケット・再結合は K8461 の d₁₈ 例外行4本 (a=19..22) により a ≥ 23)、PAIR-19-20 (19(20v−m) − 20(19v−m) = m ≥ 0) と新補題 G20-POS (s = 19v−a+19 置換で 19¹⁹G20 = 20^{a−20}R₂₀ − 20·19^{a−20}R₁₉′、E59_i = 20³⁹P_i − 20·19³⁹S_i が a=59 中心の全正 Taylor 証明書で全称正、定数 20·19³⁹/20³⁹ は a=59 で厳密)。**補題 TT-POS-T20 (TT-POSITIVITY の t=20 拡張)**: NumL(20) の完全ゼロ集合と帯外正性を a ≥ 21 で全称証明 (s = 20v−(a−20) 置換、C20_i の a=22 中心全非負 Taylor 証明書 (per-係数最小基底は {6,11,16,18,19,20,21,22} に散らばるが一様基底22 = k+2 が支配) + 例外 (21,20) の s_min=19 全正証明書)。T-FACTOR t=20 は a ≥ 20 で成立。a=41..58 の18スライスは band₂₀=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12→14→16→18 と増加)。**M20 の新定性的事実**: M20 = NumL(20)−20NumL(19) の負領域は上位 a で走査窓内に閉じない (a=58 では v=223..59999 で負・t19 の窓 (v ≤ 180 で閉じる) と質的に相違)、初回負値ドリフトは 1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,6,7,8,9,10,12,15,19,25,36,63,223 (a ∈ [20,58])、a ≥ 59 は G20-POS チェーンでクリーン — 基底未満ではブラケット B20 が M20 を支配するため小ケース閉包が本質的。**k=21 覗き (有限観測)**: d₂₁(25,1) < 0 で a=k+4 行負は4例目、d₂₁(26,1) > 0 で a=k+5 行は清浄 — **w(21)=4 は w=4 段の4回連続** (a=22 {1,2}, a=23 {1,2}, a=24 {1}, a=25 {1} は k=18,19,20 と同形状) — T21-EXACT は例外4行 (a=22 {1,2}, a=23 {1,2}, a=24 {1}, a=25 {1}) を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, m-drift-window, t21-forecast]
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
  - extends K8471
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
  - depends-on K8471
scope: |
  t=0 列の k=20 スライス d₂₀(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8471 (k=19) に続き k=20 を全称解決し、t=0 列を
  k ≤ 20 全域で完全確定する。k=20 は (1) **K8461/K8471 k=20 覗き
  予報の全称確定** (例外帯4行 a=k+1..k+4 と a=k+1/a=k+2 行の
  2負点 {1,2}、a=k+4 行の単一負点が予報どおり — w=4 段の
  3回連続)、(2) 証明書基底が K8422 THRESH-FLIP の法則の第13予言的
  消費 (a₀(20) = 59、基底列 8/10/13/16/19/22/26/29/33/36/40/43/
  47/51/55/59 = a₀(5..20) が13例連続で予言的中、N=39 の最小性も
  機械確認)、(3) K8419 ブラケット係数公式の k=20 インスタンス
  B20 が d₁₈ を初めて含み、d₁₈ の再結合定義域が K8461 の例外行4本
  (a=19..22) により a ≥ 23 になる (d₁₃→d₁₄→d₁₅→d₁₆→d₁₇→d₁₈ と
  スキップ構造が更に1つ上の k に移動)、(4) 基底直下の非例外
  スライスが band₂₀=1 を持つのが18スライス (a=41..58) になる
  (スライス数 1→3→4→6→7→9→10→12→14→16→18)、(5) **M20 の
  負領域が走査窓内で閉じない**という t19 との質的相違の発見
  (a=58 で v=223..59999 負・ブラケット B20 が支配)、(6) **k=21
  覗きで w(21)=4 が4回連続** (a=k+4 行負は4例目、a=k+5 行清浄、
  k=18,19,20 と同形状) を有限観測で pinned、の6点で構造的に
  新しい。証明は t19 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 →
  小ケース多項式閉包) で、全物体 (Q20C, C20, C20_TAY22,
  EXC2020, P, S, E59, S_TAY59, E_TAY59, D20_a×38, B20_COEFF)
  を新規生成し、決定論的検証キット (8ゲート 125,784
  チェック・tamper 10/10 fail-closed) で機械検証。
proof-sketch: |
  d₂₀ = NumL(20) − 20NumL(19) + 190NumL(18) − 1140NumL(17)
      + 4845NumL(16) − … − 20NumL(1) (交互二項、NumL(0)=0)。
  band₂₀ = (a−21)//20。
  (i) v ≤ band₂₀: DK-ZEROS k=20 (K8406) と BOARD-ZEROS。
  (ii) band₂₀ < v ≤ band₁₉: NumL(1..19)=0 なので d₂₀ = NumL(20)
      > 0 (TT-POS-T20)。
  (iii) v ≥ band₁₉+1, a ≥ 59: d₂₀ = M₂₀ + B₂₀ (K8419)。
      B₂₀ = 190d₁₈ + … + 360d₁ ≥ 0 (T18..T1-EXACT、d₁₈ は
      K8461 例外行 a=19..22 により a ≥ 23、使用は a ≥ 59)。
      PAIR-19-20 (19(20v−m) − 20(19v−m) = m ≥ 0) より
      M₂₀ ≥ W₁₉G₂₀/(19^{a−20}(19v−a+20))。
      G20-POS: s = 19v−a+19, u = a−19+s = 19v とおくと
      19¹⁹G₂₀ = 20^{a−20}R₂₀ − 20·19^{a−20}R₁₉′ で、
      a ≥ 59 では 20(19/20)^{a−20} ≤ 20·19³⁹/20³⁹ (a=59 で
      厳密相等・K8422 THRESH-FLIP 第13消費) と S_i(a) > 0 から
      c_i = 20^{a−20}P_i − 20·19^{a−20}S_i ≥ 20^{a−59}E59_i > 0
      (E59_i = 20³⁹P_i − 20·19³⁹S_i、S_i と E59_i は a=59 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {25..58} (基底 a₀(20)=59 未満): per-a 完全多項式
      恒等式。a ∈ {25..40} は v=1 シフト全正、a ∈ {41..58} は
      band₂₀=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452/K8455/K8461/K8471 の前例構造の
      18スライス版)。
  (v)-(viii) 例外行 a=24 (p(w+2) 全正・a=k+4 は3例目)、a=23
      (p(w+2) 全正)、a=22 (p(w+3) 全正・2負点)、a=21
      (p(w+3) 全正・2負点)。
  TT-POS-T20: s = 20v−(a−20) 置換で P₂₀(a,s) = 19¹⁹…正確には
      20¹⁹Q₂₀(a,(a−20+s)/20) の係数 C20_i (deg_a ≤ 20) が a=22
      中心全非負 Taylor 証明書 (const > 0) を持ち、例外 (21,20)
      は P₂₀(21, 19+w) の s_min=19 全正証明書で閉じる (v=1 で
      s=19)。
evidence: |
  検証キット caps-m4row-t20exact-20270101 (research/experiments/
  caps-m4row-t20exact-20270101/)。scripts/verify_t20exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (125,784 チェック ~37.2 秒、再実行で byte-identical、
  出力 md5 4156b817645fe13e31c458b1f566e59e)。tamper 10/10
  検出 (band, q20lead, p0lead, tay-e, tay-s, engine-t20,
  d2021, e59id, b20coeff, c20tt)。k=21 覗きピン (d₂₁(22..26,
  v∈{1,2,3}) 18点) は G5 に有限観測として収め、全称主張とは
  明確に区別。11×11 空盤は UNKNOWN のまま、verdicts 不消費。
