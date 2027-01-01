---
id: K8474
title: "CAPS クロス除数問題 d₂₂(0) の完全ゼロ集合: Theorem T22-EXACT (全整数 a ≥ 23, v ≥ 0 で d₂₂(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−23)/22⌋、a ≥ 27 で帯外厳密正; 例外行4本を完全特徴化: a=23 は v ∈ {1,2} 負 (−20657325999118172954137067520000, −103409073923589938848213063434240000) (a=k+1 行18例連続)、a=24 は v ∈ {1,2} 負 (−1354406084043399002416427827200000, −8271227088335975004657268540047360000) — a=k+2 行2負点は6例目、a=25 は v=1 のみ負 (−58329067639593193271607479500800000) — a=k+3 負行は9例目、a=26 は v=1 のみ負 (−1456358639158233249633703821312000000) — **a=k+4 行が負になる5例目の k (K8472/K8473 k=22 覗きによる有限観測予報を全称証明で確定)**、a=k+5 行 (a=27) は清浄 (d₂₂(27,1) = 3798611127788174995468247787110400000 > 0) — **w(22)=4・例外帯4行 a=23,24,25,26 は w=4 段の5回連続として確定** (K8471/K8472/K8473 覗き予報どおり)、t=0 列を k ≤ 22 全域で完全確定。**閾値法則の第15予言的消費**: 帯外証明書基底は a ≥ 67 = a₀(22) (K8422 THRESH-FLIP、N=45 が機械確認最小・N=44 は E66_i Taylor 証明書不全 (行 i=21)、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67 = a₀(5..22))。機構: K8419 BRACKET-DECOMP の第16消費として B22 = 231d₂₀+3080d₁₉+21945d₁₈+105336d₁₇+373065d₁₆+1023264d₁₅+2238390d₁₄+3979360d₁₃+5819814d₁₂+7054320d₁₁+7113106d₁₀+5969040d₉+4157010d₈+2387616d₇+1119195d₆+421344d₅+124355d₄+27720d₃+4389d₂+440d₁ (d₂₀ を含む最初のブラケット・再結合は K8472 の d₂₀ 例外行4本 (a=21..24) により a ≥ 25)、PAIR-21-22 (21(22v−m) − 22(21v−m) = m ≥ 0) と新補題 G22-POS (s = 21v−a+21 置換で 21²¹G22 = 22^{a−22}R₂₂ − 22·21^{a−22}R₂₁′、E67_i = 22⁴⁵P_i − 22·21⁴⁵S_i が a=67 中心の全正 Taylor 証明書で全称正、定数 22·21⁴⁵/22⁴⁵ は a=67 で厳密)。**補題 TT-POS-T22 (TT-POSITIVITY の t=22 拡張)**: NumL(22) の完全ゼロ集合と帯外正性を a ≥ 23 で全称証明 (s = 22v−(a−22) 置換、C22_i の a=24 中心全非負 Taylor 証明書 (per-係数最小基底は {6,12,17,19,21,22,23,24} に散らばるが一様基底24 = k+2 が支配) + 例外 (23,22) の s_min=21 全正証明書)。T-FACTOR t=22 は a ≥ 22 で成立。a=45..66 の22スライスは band₂₂=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12→14→16→18→20→22 と増加)。**M22 の定性的事実 (t20/t21 と同様)**: M22 = NumL(22)−22NumL(21) の負領域は上位 a で走査窓内に閉じない (a=66 では v=238..700 で負・t19 の窓 (v ≤ 180 で閉じる) と質的に相違)、初回負値ドリフトは 1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,4,4,4,5,5,5,6,7,7,8,9,11,12,14,17,22,29,41,72,238 (a ∈ [22,66])、a ≥ 67 は G22-POS チェーンでクリーン — 基底未満ではブラケット B22 が M22 を支配するため小ケース閉包が本質的。**k=23 覗き (有限観測)**: d₂₃(28,1) < 0 で **a=k+5 行が史上初めて負** (d₂₃(28,1) = −816174030675885199449135399095500800000)、d₂₃(29,1) > 0 で a=k+6 行は清浄 — **w(23)=5・史上初の5行帯** (a=24 {1,2}, a=25 {1,2}, a=26 {1}, a=27 {1}, a=28 {1}・新例外行形状 a=k+5) — bandlaws 帯幅則 w(k) = floor(3(k−1)/13)+[k∈{9,18}] (K8437/K8456/bandlawsキット・センサス k ≤ 723 連続) と一致 (w(23) = floor(66/13) = 5)、4行帯の連続 k=18..22 はここで終了 — T23-EXACT は例外5行を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, m-drift-window, bandlaws-agreement, t23-forecast]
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
  - extends K8472
  - extends K8473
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
  - depends-on K8472
  - depends-on K8473
scope: |
  t=0 列の k=22 スライス d₂₂(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8473 (k=21) に続き k=22 を全称解決し、t=0 列を
  k ≤ 22 全域で完全確定する。k=22 は (1) **K8471/K8472/K8473 k=22
  覗き予報の全称確定** (例外帯4行 a=k+1..k+4 と a=k+1/a=k+2 行の
  2負点 {1,2}、a=k+4 行の単一負点が予報どおり — w=4 段の
  5回連続)、(2) 証明書基底が K8422 THRESH-FLIP の法則の第15予言的
  消費 (a₀(22) = 67、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/
  51/55/59/63/67 = a₀(5..22) が15例連続で予言的中、N=45 の最小性も
  機械確認)、(3) K8419 ブラケット係数公式の k=22 インスタンス
  B22 が d₂₀ を初めて含み、d₂₀ の再結合定義域が K8472 の例外行4本
  (a=21..24) により a ≥ 25 になる (d₁₄→…→d₁₉→d₂₀ と
  スキップ構造が更に1つ上の k に移動)、(4) 基底直下の非例外
  スライスが band₂₂=1 を持つのが22スライス (a=45..66) になる
  (スライス数 1→3→4→6→7→9→10→12→14→16→18→20→22)、(5) **M22 の
  負領域が走査窓内で閉じない**という t20/t21 と同様の定性的事実の
  再確認 (a=66 で v=238..700 負・ブラケット B22 が支配)、
  (6) **k=23 覗きで w(23)=5・史上初の5行帯** (a=k+5 行が史上初めて
  負・4行帯の連続 k=18..22 が終了・bandlaws 帯幅則 floor(66/13)=5
  と一致・新例外行形状 a=k+5 単一負点) を有限観測で pinned、の6点で
  構造的に新しい。証明は t20/t21 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 →
  小ケース多項式閉包) で、全物体 (Q22C, C22, C22_TAY24,
  EXC2222, P, S, E67, S_TAY67, E_TAY67, D22_a×44, B22_COEFF) を
  新規生成し、決定論的検証キット (8ゲート 142,813
  チェック・tamper 10/10 fail-closed) で機械検証。
proof-sketch: |
  d₂₂ = NumL(22) − 22NumL(21) + 231NumL(20) − 1540NumL(19)
      + 7315NumL(18) − … + 231NumL(2) − 22NumL(1) (交互二項、
      NumL(0)=0)。band₂₂ = (a−23)//22。
  (i) v ≤ band₂₂: DK-ZEROS k=22 (K8406) と BOARD-ZEROS。
  (ii) band₂₂ < v ≤ band₂₁: NumL(1..21)=0 なので d₂₂ = NumL(22)
      > 0 (TT-POS-T22)。
  (iii) v ≥ band₂₁+1, a ≥ 67: d₂₂ = M₂₂ + B₂₂ (K8419)。
      B₂₂ = 231d₂₀ + … + 440d₁ ≥ 0 (T20..T1-EXACT、d₂₀ は
      K8472 例外行 a=21..24 により a ≥ 25、使用は a ≥ 67)。
      PAIR-21-22 (21(22v−m) − 22(21v−m) = m ≥ 0) より
      M₂₂ ≥ W₂₁G₂₂/(21^{a−22}(21v−a+22))。
      G22-POS: s = 21v−a+21, u = a−21+s = 21v とおくと
      21²¹G₂₂ = 22^{a−22}R₂₂ − 22·21^{a−22}R₂₁′ で、
      a ≥ 67 では 22(21/22)^{a−22} ≤ 22·21⁴⁵/22⁴⁵ (a=67 で
      厳密相等・K8422 THRESH-FLIP 第15消費) と S_i(a) > 0 から
      c_i = 22^{a−22}P_i − 22·21^{a−22}S_i ≥ 22^{a−67}E67_i > 0
      (E67_i = 22⁴⁵P_i − 22·21⁴⁵S_i、S_i と E67_i は a=67 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {27..66} (基底 a₀(22)=67 未満): per-a 完全多項式
      恒等式。a ∈ {27..44} は v=1 シフト全正、a ∈ {45..66} は
      band₂₂=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452/K8455/K8461/K8471/K8472/K8473 の前例構造の
      22スライス版)。恒等式チェックは v = 0..a+1 (a+2 点) で
      次数 a 多項式に対して完全。
  (v)-(viii) 例外行 a=26 (p(w+2) 全正・a=k+4 は5例目)、a=25
      (p(w+2) 全正)、a=24 (p(w+3) 全正・2負点)、a=23
      (p(w+3) 全正・2負点)。
  TT-POS-T22: s = 22v−(a−22) 置換で P₂₂(a,s) =
      22²¹Q₂₂(a,(a−22+s)/22) の係数 C22_i (deg_a ≤ 22) が
      a=24 中心全非負 Taylor 証明書 (const > 0) を持ち、例外
      (23,22) は P₂₂(23, 21+w) の s_min=21 全正証明書で閉じる
      (v=1 で s=21)。
evidence: |
  検証キット caps-m4row-t22exact-20270101 (research/experiments/
  caps-m4row-t22exact-20270101/)。scripts/verify_t22exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (142,813 チェック ~51.0 秒、再実行で md5 同一
  (75740788fa266caafa785442d5226c87))。tamper 10/10
  検出 (band, q22lead, p0lead, tay-e, tay-s, engine-t22,
  d2223, e67id, b22coeff, c22tt)。k=23 覗きピン (d₂₃(24..30,
  v∈{1,2}) 13点) は G5 に有限観測として収め、全称主張とは
  明確に区別。エンジンブロックと Q21 セクションは出版済み
  K8473 検証器 (verify_t21exact.py, 3fff5c72) から verbatim 再用し、
  T22 全物体は独立ジェネレータ (builder_t22) が K8473 出版
  テーブル全件を第一原理から厳密再現 (VALIDATE_T21_ALL_MATCH)
  してから生成 (interp_poly 分母の転写バグ xs[i+1]→xs[i+j] を
  出版テーブル照合が即捕捉)。11×11 空盤は UNKNOWN のまま、
  verdicts 不消費。
