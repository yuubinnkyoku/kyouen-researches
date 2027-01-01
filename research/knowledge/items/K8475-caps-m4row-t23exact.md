---
id: K8475
title: "CAPS クロス除数問題 d₂₃(0) の完全ゼロ集合: Theorem T23-EXACT (全整数 a ≥ 24, v ≥ 0 で d₂₃(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−24)/23⌋、a ≥ 29 で帯外厳密正; 例外行5本を完全特徴化: a=24 は v ∈ {1,2} 負 (−1146944767085218550055777730560000, −8814201840797563358954798768455680000) (a=k+1 行19例連続)、a=25 は v ∈ {1,2} 負 (−83420499760740366389448057815040000, −840287580794811008974031959826104320000) — a=k+2 行2負点は7例目、a=26 は v=1 のみ負 (−4060505819302335345476640587120640000) — a=k+3 負行は10例目、a=27 は v=1 のみ負 (−122926443158446737746972581350604800000) — a=k+4 負行は6例目、**a=28 は v=1 のみ負 (−816174030675885199449135399095500800000) — a=k+5 行が負になる2例目で初の全称証明 (K8474 k=23 覗きによる有限観測予報を全称証明で確定)**、a=k+6 行 (a=29) は清浄 (d₂₃(29,1) = 155866089479225777014897046282305536000000 > 0) — **w(23)=5・例外帯5行 a=24,25,26,27,28 は史上初の5行帯として確定** (K8474 覗き予報どおり・4行帯の連続 k=18..22 は終了)、t=0 列を k ≤ 23 全域で完全確定。**閾値法則の第16予言的消費**: 帯外証明書基底は a ≥ 71 = a₀(23) (K8422 THRESH-FLIP、N=48 が機械確認最小・N=47 は E70_i Taylor 証明書不全 (行 i=22)、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71 = a₀(5..23))。機構: K8419 BRACKET-DECOMP の第17消費として B23 = 253d₂₁+3542d₂₀+26565d₁₉+134596d₁₈+504735d₁₇+1470942d₁₆+3432198d₁₅+6537520d₁₄+10296594d₁₃+13520780d₁₂+14872858d₁₁+13728792d₁₀+10623470d₉+6864396d₈+3677355d₇+1615152d₆+572033d₅+159390d₄+33649d₃+5060d₂+483d₁ (d₂₁ を含む最初のブラケット・再結合は K8473 の d₂₁ 例外行4本 (a=22..25) により a ≥ 26)、PAIR-22-23 (22(23v−m) − 23(22v−m) = m ≥ 0) と新補題 G23-POS (s = 22v−a+22 置換で 22²²G23 = 23^{a−23}R₂₃ − 23·22^{a−23}R₂₂′、E71_i = 23⁴⁸P_i − 23·22⁴⁸S_i が a=71 中心の全正 Taylor 証明書で全称正、定数 23·22⁴⁸/23⁴⁸ は a=71 で厳密)。**補題 TT-POS-T23 (TT-POSITIVITY の t=23 拡張)**: NumL(23) の完全ゼロ集合と帯外正性を a ≥ 24 で全称証明 (s = 23v−(a−23) 置換、C23_i の a=25 中心全非負 Taylor 証明書 (per-係数最小基底は {6,12,18,20,21,22,23,24,25} に散らばるが一様基底25 = k+2 が支配) + 例外 (24,23) の s_min=22 全正証明書)。T-FACTOR t=23 は a ≥ 23 で成立。a=47..69 の23スライスは band₂₃=1 の構造的ゼロ {0,1} を持ち shift 2、**a=70 は band₂₃=2 の構造的ゼロ {0,1,2} で shift 3 — 基底未満スライスで band=2 は史上初** (スライス数は 1→3→4→6→7→9→10→12→14→16→18→20→22→24 と増加)。**M23 の定性的事実 (t20/t21/t22 と同様)**: M23 = NumL(23)−23NumL(22) の負領域は上位 a で走査窓内に閉じない (a=70 では v=212..700 で負)、初回負値ドリフトは 1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,3,3,3,3,3,4,4,4,5,5,5,6,7,7,8,9,10,11,13,15,19,23,30,43,73,212 (a ∈ [23,70])、a ≥ 71 は G23-POS チェーンでクリーン。**k=24 覗き (有限観測)**: d₂₄(27,2) < 0 で **a=k+3 行が史上初めて2負点** — depth-2 行数が史上初めて3に到達 (a=25 {1,2}, a=26 {1,2}, a=27 {1,2}, a=28 {1}, a=29 {1}・a=30 清浄・w(24)=5) — bandlaws {1,2} 波則 depth2(k) = floor((7k−25)/47) (K8456/bandlawsキット・k ∈ [11,110]・k=111 で位相転移) の予言 depth2(24) = floor(143/47) = 3 と一致、帯幅則 w(24) = floor(69/13) = 5 とも一致 — T24-EXACT は新例外行形状 (a=k+3 2負点) を含む例外5行を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, five-row-band, m-drift-window, bandlaws-agreement, depth2-wave-law, t24-forecast]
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
  - extends K8474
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
  - depends-on K8474
scope: |
  t=0 列の k=23 スライス d₂₃(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8474 (k=22) に続き k=23 を全称解決し、t=0 列を
  k ≤ 23 全域で完全確定する。k=23 は (1) **K8474 k=23 覗き予報の
  全称確定** (例外帯5行 a=k+1..k+5・史上初の5行帯・a=k+5 行形状の
  初の全称証明 — 4行帯の連続 k=18..22 の終了を確定)、(2) 証明書基底が
  K8422 THRESH-FLIP の法則の第16予言的消費 (a₀(23) = 71、基底列
  8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71 =
  a₀(5..23) が16例連続で予言的中、N=48 の最小性も機械確認)、
  (3) K8419 ブラケット係数公式の k=23 インスタンス B23 が d₂₁ を
  初めて含み、d₂₁ の再結合定義域が K8473 の例外行4本 (a=22..25)
  により a ≥ 26 になる (d₂₀→d₂₁ とスキップ構造が更に1つ上の k に
  移動)、(4) 基底直下の非例外スライスが band₂₃ ≥ 1 を持つのが
  24スライス (a=47..70) になり、**a=70 は band₂₃=2 の構造的ゼロ
  {0,1,2} を持つ最初のスライス** (shift 3 が必要・スライス数
  1→3→4→6→7→9→10→12→14→16→18→20→22→24)、(5) **M23 の負領域が
  走査窓内で閉じない**という t20/t21/t22 と同様の定性的事実の再確認
  (a=70 で v=212..700 負・ブラケット B23 が支配)、(6) **k=24 覗きで
  a=k+3 行が史上初めて2負点・depth-2 行数が3に到達** (w(24)=5・
  bandlaws 帯幅則 floor(69/13)=5 と {1,2} 波則 depth2(24)=
  floor(143/47)=3 の双方に一致・新例外行形状 a=k+3 2負点) を有限観測で
  pinned、の6点で構造的に新しい。証明は t20/t21/t22 キットと完全同型
  (TT-POS 置換 → BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 →
  小ケース多項式閉包) で、全物体 (Q23C, C23, C23_TAY25, EXC2323,
  P, S, E71, S_TAY71, E_TAY71, D23_a×47, B23_COEFF) を新規生成し、
  決定論的検証キット (8ゲート 154,115 チェック・tamper 10/10
  fail-closed) で機械検証。
proof-sketch: |
  d₂₃ = NumL(23) − 23NumL(22) + 253NumL(21) − 1771NumL(20)
      + 8855NumL(19) − … + 253NumL(2) − 23NumL(1) (交互二項、
      NumL(0)=0)。band₂₃ = (a−24)//23。
  (i) v ≤ band₂₃: DK-ZEROS k=23 (K8406) と BOARD-ZEROS。
  (ii) band₂₃ < v ≤ band₂₂: NumL(1..22)=0 なので d₂₃ = NumL(23)
      > 0 (TT-POS-T23)。
  (iii) v ≥ band₂₂+1, a ≥ 71: d₂₃ = M₂₃ + B₂₃ (K8419)。
      B₂₃ = 253d₂₁ + … + 483d₁ ≥ 0 (T21..T1-EXACT、d₂₁ は
      K8473 例外行 a=22..25 により a ≥ 26、使用は a ≥ 71)。
      PAIR-22-23 (22(23v−m) − 23(22v−m) = m ≥ 0) より
      M₂₃ ≥ W₂₂G₂₃/(22^{a−23}(22v−a+23))。
      G23-POS: s = 22v−a+22, u = a−22+s = 22v とおくと
      22²²G₂₃ = 23^{a−23}R₂₃ − 23·22^{a−23}R₂₂′ で、
      a ≥ 71 では 23(22/23)^{a−23} ≤ 23·22⁴⁸/23⁴⁸ (a=71 で
      厳密相等・K8422 THRESH-FLIP 第16消費) と S_i(a) > 0 から
      c_i = 23^{a−23}P_i − 23·22^{a−23}S_i ≥ 23^{a−71}E71_i > 0
      (E71_i = 23⁴⁸P_i − 23·22⁴⁸S_i、S_i と E71_i は a=71 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {29..70} (基底 a₀(23)=71 未満): per-a 完全多項式
      恒等式。a ∈ {29..46} は v=1 シフト全正、a ∈ {47..69} は
      band₂₃=1 の構造的ゼロ {0,1} で shift 2、a=70 は band₂₃=2 の
      構造的ゼロ {0,1,2} で shift 3 (基底未満で band=2 は史上初・
      K8431..K8474 の前例構造の24スライス版)。恒等式チェックは
      v = 0..a+1 (a+2 点) で次数 a 多項式に対して完全。
  (v)-(ix) 例外行 a=28 (p(w+2) 全正・a=k+5 は2例目で初の全称証明)、
      a=27 (p(w+2) 全正・a=k+4 は6例目)、a=26 (p(w+2) 全正・
      a=k+3 は10例目)、a=25 (p(w+3) 全正・2負点)、a=24
      (p(w+3) 全正・2負点)。
  TT-POS-T23: s = 23v−(a−23) 置換で P₂₃(a,s) =
      23²²Q₂₃(a,(a−23+s)/23) の係数 C23_i (deg_a ≤ 23) が
      a=25 中心全非負 Taylor 証明書 (const > 0) を持ち、例外
      (24,23) は P₂₃(24, 22+w) の s_min=22 全正証明書で閉じる
      (v=1 で s=22)。
evidence: |
  検証キット caps-m4row-t23exact-20270101 (research/experiments/
  caps-m4row-t23exact-20270101/)。scripts/verify_t23exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (154,115 チェック ~60 秒、再実行で md5 同一
  (2cbb705e18ae1d02861fe4a0e3b8725b))。tamper 10/10
  検出 (band, q23lead, p0lead, tay-e, tay-s, engine-t23,
  d2324, e71id, b23coeff, c23tt)。k=24 覗きピン (d₂₄(25..30,
  v∈{1,2}) + d₂₄(31,1) の13点) は G5 に有限観測として収め、
  全称主張とは明確に区別。エンジンブロックと Q22 セクションは
  出版済み K8474 検証器 (verify_t22exact.py, 70516780、
  blob SHA ab781b02 を fetch 時に照合) から verbatim 再用し、
  T23 全物体は独立ジェネレータ (builder_t23) が K8474 出版
  テーブル全件を第一原理から厳密再現 (VALIDATE_T22_ALL_MATCH)
  してから生成。ゲートグリッドは K8474 G4 修正の lesson に従い
  前キットの数値範囲をコピーせず新次数 (deg_a ≤ 23 → 24点) から
  再計算。11×11 空盤は UNKNOWN のまま、verdicts 不消費。
