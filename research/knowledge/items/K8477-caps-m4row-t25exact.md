---
id: K8477
title: "CAPS クロス除数問題 d₂₅(0) の完全ゼロ集合: Theorem T25-EXACT (全整数 a ≥ 26, v ≥ 0 で d₂₅(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−26)/25⌋、a ≥ 31 で帯外厳密正; 例外行5本を完全特徴化: a=26 は v ∈ {1,2} 負 (−3912534463232372987102073716736000000, −70316583175140387736521267046121472000000) (a=k+1 行21例連続)、a=27 は v ∈ {1,2} 負 (−344510081354730831517946518437888000000, −8957298176675002997321670555045986304000000) — a=k+2 行2負点は17例目、a=28 は v ∈ {1,2} 負 (−20857683895225145098395812823564288000000, −293394584359004501317528102864394649600000000) — **a=k+3 行2負点は史上2例目 (1例目は k=24 の a=27・T24-EXACT で証明済み・K8476 k=25 覗きによる有限観測予報を全称証明で確定・a=k+3 負行自体は12例目)**、a=29 は v=1 のみ負 (−854179021590691529925660269504102400000000) — a=k+4 負行は8例目、a=30 は v=1 のみ負 (−17833854948911654616467575290829209600000000) — a=k+5 行負は4例目、a=k+6 行 (a=31) は清浄 (d₂₅(31,1) = 494717344110315751669197925092478156800000000 > 0) — **w(25)=5・例外帯5行 a=26,27,28,29,30 は史上3例目の5行帯として確定** (K8476 覗き予報どおり・行形状は k=24 と同一: depth-2 ブロック a=k+1..a=k+3 全て2負点)、t=0 列を k ≤ 25 全域で完全確定。**閾値法則の第18予言的消費**: 帯外証明書基底は a ≥ 79 = a₀(25) (K8422 THRESH-FLIP、N=54 が機械確認最小・N=53 は E78_i Taylor 証明書不全 (行 i=24 に2つの負係数)、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79 = a₀(5..25))。機構: K8419 BRACKET-DECOMP の第19消費として B25 = 300d₂₃+4600d₂₂+37950d₂₁+212520d₂₀+885500d₁₉+2884200d₁₈+7571025d₁₇+16343800d₁₆+29418840d₁₅+44574000d₁₄+57203300d₁₃+62403600d₁₂+57946200d₁₁+45762640d₁₀+30644625d₉+17305200d₈+8171900d₇+3187800d₆+1009470d₅+253000d₄+48300d₃+6600d₂+575d₁ (d₂₃ を含む最初のブラケット・再結合は K8475 の d₂₃ 例外行5本 (a=24..28) により a ≥ 29)、PAIR-24-25 (24(25v−m) − 25(24v−m) = m ≥ 0) と新補題 G25-POS (s = 24v−a+24 置換で 24²⁴G₂₅ = 25^{a−25}R₂₅ − 25·24^{a−25}R₂₄′、E79_i = 25⁵⁴P_i − 25·24⁵⁴S_i が a=79 中心の全正 Taylor 証明書で全称正、定数 25·24⁵⁴/25⁵⁴ は a=79 で厳密)。**補題 TT-POS-T25 (TT-POSITIVITY の t=25 拡張)**: NumL(25) の完全ゼロ集合と帯外正性を a ≥ 26 で全称証明 (s = 25v−(a−25) 置換、C25_i の a=27 中心全非負 Taylor 証明書 (per-係数最小基底は {6,12,19,21,23,24,25,26,27} に散らばるが一様基底27 = k+2 が支配) + 例外 (26,25) の s_min=24 全正証明書)。T-FACTOR t=25 は a ≥ 25 で成立 (a ∈ {2..24} は23/23行失敗の有限観測)。Q25 lead は 3·25²⁵(a−5) (K8417 Q-LEAD t=25 インスタンス)。a=51..75 の25スライスは band₂₅=1 の構造的ゼロ {0,1} を持ち shift 2、**a=76,77,78 は band₂₅=2 の構造的ゼロ {0,1,2} で shift 3 — 基底未満スライスで band=2 が3つ同時なのは史上初** (k=23 では1つ・k=24 では2つ・スライス数は 1→3→4→6→7→9→10→12→14→16→18→20→22→24→26→28 と増加・small-a全体53スライス)。**M25 の定性的事実 (t20..t24 と同様)**: M25 の負領域は上位 a で走査窓内に閉じない (a=78 では v=200..700 の窓全体で負)、初回負値ドリフトは 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,4,4,4,4,5,5,5,6,6,7,7,8,9,10,11,13,15,17,20,25,32,44,69,153 (a ∈ [25,78])、a ≥ 79 は G25-POS チェーンでクリーン。**k=26 覗き (有限観測)**: w(26)=5 (史上4例目の5行帯・k=24,25 と同形状)、depth-2 行は3 (a=27 {1,2}, a=28 {1,2}, a=29 {1,2}・a=k+3 2負点は3回目)、a=30 {1}、a=31 {1} (a=k+5 負は4例目)、a=32 清浄 — bandlaws 帯幅則 w(26) = floor(75/13) = 5 と {1,2} 波則 depth2(26) = floor(157/47) = 3 の双方に一致 — T26-EXACT は k=24,25 と同一行形状 (a=27 {1,2}, a=28 {1,2}, a=29 {1,2}, a=30 {1}, a=31 {1}) の例外5行を必要とする。**T24 docstring の計数 erratum**: 出版済み T24 docstring の (4)/(vii) は k=24 の a=27 を「a=k+3 2負点の2例目」としているが、a=27 は実際には1例目 (K8475 キットログの「for the FIRST time」が正しい)・2例目は本定理の a=28。T24-EXACT の数学的内容には影響しない (序数ラベルのみ)"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, five-row-band, m-drift-window, bandlaws-agreement, depth2-wave-law, k26-forecast, t24-counting-erratum]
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
  - extends K8475
  - extends K8476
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
  - depends-on K8475
  - depends-on K8476
scope: |
  t=0 列の k=25 スライス d₂₅(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8476 (k=24) に続き k=25 を全称解決し、t=0 列を
  k ≤ 25 全域で完全確定する。k=25 は (1) **K8476 k=25 覗き予報の
  全称確定** (例外帯5行 a=k+1..k+5・史上3例目の5行帯・行形状は
  k=24 と同一の depth-2 ブロック構成)、(2) 証明書基底が K8422
  THRESH-FLIP の法則の第18予言的消費 (a₀(25) = 79、基底列
  8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79 =
  a₀(5..25) が18例連続で予言的中、N=54 の最小性も機械確認
  (N=53 は E78_i に行 i=24 の2負係数))、(3) K8419 ブラケット係数
  公式の k=25 インスタンス B25 が d₂₃ を初めて含み、d₂₃ の再結合
  定義域が K8475 の例外行5本 (a=24..28) により a ≥ 29 になる
  (d₂₂→d₂₃ とスキップ構造が更に1つ上の k に移動)、(4) 基底直下の
  非例外スライスが band₂₅ ≥ 1 を持つのが28スライス (a=51..78)
  になり、**a=76,77,78 は band₂₅=2 の構造的ゼロ {0,1,2} を持つ
  最初の3スライス** (shift 3 が必要・k=23 では1つ・k=24 では
  2つ・スライス数 1→3→…→26→28)、(5) **M25 の負領域が走査窓内で
  閉じない**という t20..t24 と同様の定性的事実の再確認 (a=78 で
  v=200..700 の窓全体が負・ブラケット B25 が支配)、(6) **k=26 覗き
  で w(26)=5 (史上4例目の5行帯)・depth-2 行3 (a=k+3 2負点は
  3回目)・a=k+5 負4例目**を有限観測で pinned、bandlaws 帯幅則
  floor(75/13)=5 と {1,2} 波則 depth2(26)=floor(157/47)=3 の双方に
  一致、T26-EXACT は k=24,25 と同一行形状の例外5行を必要とする、
  (7) **出版済み T24 docstring の a=k+3 計数 erratum の明示的修正**
  (a=27 は1例目であり2例目ではない・2例目は本定理の a=28)、の7点で
  構造的に新しい。証明は t20..t24 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 → 小ケース
  多項式閉包) で、全物体 (Q25C, C25, C25_TAY27, EXC2525, P, S,
  E79, S_TAY79, E_TAY79, D25_a×53, B25_COEFF) を新規生成し、
  決定論的検証キット (8ゲート 177,225 チェック・tamper 10/10
  fail-closed) で機械検証。
proof-sketch: |
  d₂₅ = NumL(25) − 25NumL(24) + 300NumL(23) − 2300NumL(22)
      + 12650NumL(21) − 53130NumL(20) + 177100NumL(19)
      − 480700NumL(18) + 1081575NumL(17) − 2042975NumL(16)
      + 3268760NumL(15) − 4457400NumL(14) + 5200300NumL(13)
      − 5200300NumL(12) + 4457400NumL(11) − 3268760NumL(10)
      + 2042975NumL(9) − 1081575NumL(8) + 480700NumL(7)
      − 177100NumL(6) + 53130NumL(5) − 12650NumL(4)
      + 2300NumL(3) − 300NumL(2) + 25NumL(1) (交互二項、
      NumL(0)=0)。band₂₅ = (a−26)//25。
  (i) v ≤ band₂₅: DK-ZEROS k=25 (K8406) と BOARD-ZEROS。
  (ii) band₂₅ < v ≤ band₂₄: NumL(1..24)=0 なので d₂₅ = NumL(25)
      > 0 (TT-POS-T25)。regime は a=49 で初めて非空。
  (iii) v ≥ band₂₄+1, a ≥ 79: d₂₅ = M₂₅ + B₂₅ (K8419)。
      B₂₅ = 300d₂₃ + … + 575d₁ ≥ 0 (T23..T1-EXACT、d₂₃ は
      K8475 例外行 a=24..28 により a ≥ 29、使用は a ≥ 79)。
      PAIR-24-25 (24(25v−m) − 25(24v−m) = m ≥ 0) より
      M₂₅ ≥ W₂₄G₂₅/(24^{a−25}(24v−a+25))。
      G25-POS: s = 24v−a+24, u = a−24+s = 24v とおくと
      24²⁴G₂₅ = 25^{a−25}R₂₅ − 25·24^{a−25}R₂₄′ で、
      a ≥ 79 では 25(24/25)^{a−25} ≤ 25·24⁵⁴/25⁵⁴ (a=79 で
      厳密相等・K8422 THRESH-FLIP 第18消費) と S_i(a) > 0 から
      c_i = 25^{a−25}P_i − 25·24^{a−25}S_i ≥ 25^{a−79}E79_i > 0
      (E79_i = 25⁵⁴P_i − 25·24⁵⁴S_i、S_i と E79_i は a=79 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {31..78} (基底 a₀(25)=79 未満): per-a 完全多項式
      恒等式。a ∈ {31..50} は v=1 シフト全正、a ∈ {51..75} は
      band₂₅=1 の構造的ゼロ {0,1} で shift 2、a=76,77,78 は
      band₂₅=2 の構造的ゼロ {0,1,2} で shift 3 (基底未満で
      band=2 が3スライス同時なのは史上初・K8431..K8476 の前例
      構造の28スライス版)。恒等式チェックは v = 0..a+1 (a+2 点)
      で次数 a 多項式に対して完全。
  (v)-(ix) 例外行 a=30 (p(w+2) 全正・a=k+5 は4例目)、
      a=29 (p(w+2) 全正・a=k+4 は8例目)、a=28 (p(w+3) 全正・
      2負点・a=k+3 2負点は史上2例目で2回目の全称証明)、a=27
      (p(w+3) 全正・2負点・17例目)、a=26 (p(w+3) 全正・2負点)。
  TT-POS-T25: s = 25v−(a−25) 置換で P₂₅(a,s) =
      25²⁴Q₂₅(a,(a−25+s)/25) の係数 C25_i (deg_a ≤ 25) が
      a=27 中心全非負 Taylor 証明書 (const > 0) を持ち、例外
      (26,25) は P₂₅(26, 24+w) の s_min=24 全正証明書で閉じる
      (v=1 で s=24)。
evidence: |
  検証キット caps-m4row-t25exact-20270101 (research/experiments/
  caps-m4row-t25exact-20270101/)。scripts/verify_t25exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (177,225 チェック ~79 秒、再実行で md5 同一
  (1af4992899e797153947bad94decd0b3))。tamper 10/10
  検出 (band, q25lead, p0lead, tay-e, tay-s, engine-t25,
  d2526, e79id, b25coeff, c25tt)。k=26 覗きピン (d₂₆(27..32,
  v∈{1,2}) + d₂₆(33,1) の13点) は G5 に有限観測として収め、
  全称主張とは明確に区別。エンジンブロックと Q24 セクションは
  出版済み K8476 検証器 (verify_t24exact.py, 4d578c41) から
  verbatim 再用し、T25 全物体は独立ジェネレータ (builder_t25)
  が K8476 出版テーブル全件を第一原理から厳密再現
  (VALIDATE_T24_ALL_MATCH) してから生成。ゲートグリッドは
  K8474 G4 修正の lesson に従い前キットの数値範囲をコピーせず
  新次数 (deg_a ≤ 25 → 26点) から再計算。T24 docstring の
  a=k+3 計数 erratum は docstring・README に明示的に記録。
  11×11 空盤は UNKNOWN のまま、verdicts 不消費。
