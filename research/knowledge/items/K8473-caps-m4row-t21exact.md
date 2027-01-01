---
id: K8473
title: "CAPS クロス除数問題 d₂₁(0) の完全ゼロ集合: Theorem T21-EXACT (全整数 a ≥ 22, v ≥ 0 で d₂₁(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−22)/21⌋、a ≥ 26 で帯外厳密正; 例外行4本を完全特徴化: a=22 は v ∈ {1,2} 負 (−385362103097915139786670080000, −1252474143511191516073133015040000) (a=k+1 行17例連続)、a=23 は v ∈ {1,2} 負 (−22630570056764572157482106880000, −81433575849263476570909749411840000) — a=k+2 行2負点は5例目、a=24 は v=1 のみ負 (−852337471657900193808069427200000) — a=k+3 負行は8例目、a=25 は v=1 のみ負 (−16699519353390806534368473907200000) — **a=k+4 行が負になる4例目の k (K8471/K8472 k=21 覗きによる有限観測予報を全称証明で確定)**、a=k+5 行 (a=26) は清浄 (d₂₁(26,1) = 255017801182619410476750707097600000 > 0) — **w(21)=4・例外帯4行 a=22,23,24,25 は w=4 段の4回連続として確定** (K8471/K8472 覗き予報どおり)、t=0 列を k ≤ 21 全域で完全確定。**閾値法則の第14予言的消費**: 帯外証明書基底は a ≥ 63 = a₀(21) (K8422 THRESH-FLIP、N=42 が機械確認最小・N=41 は E62_i Taylor 証明書不全 (行 i=20)、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63 = a₀(5..21))。機構: K8419 BRACKET-DECOMP の第15消費として B21 = 210d₁₉+2660d₁₈+17955d₁₇+81396d₁₆+271320d₁₅+697680d₁₄+1424430d₁₃+2351440d₁₂+3174444d₁₁+3527160d₁₀+3233230d₉+2441880d₈+1511640d₇+759696d₆+305235d₅+95760d₄+22610d₃+3780d₂+399d₁ (d₁₉ を含む最初のブラケット・再結合は K8471 の d₁₉ 例外行4本 (a=20..23) により a ≥ 24)、PAIR-20-21 (20(21v−m) − 21(20v−m) = m ≥ 0) と新補題 G21-POS (s = 20v−a+20 置換で 20²⁰G21 = 21^{a−21}R₂₁ − 21·20^{a−21}R₂₀′、E63_i = 21⁴²P_i − 21·20⁴²S_i が a=63 中心の全正 Taylor 証明書で全称正、定数 21·20⁴²/21⁴² は a=63 で厳密)。**補題 TT-POS-T21 (TT-POSITIVITY の t=21 拡張)**: NumL(21) の完全ゼロ集合と帯外正性を a ≥ 22 で全称証明 (s = 21v−(a−21) 置換、C21_i の a=23 中心全非負 Taylor 証明書 (per-係数最小基底は {6,11,16,19,20,21,22,23} に散らばるが一様基底23 = k+2 が支配) + 例外 (22,21) の s_min=20 全正証明書)。T-FACTOR t=21 は a ≥ 21 で成立。a=43..62 の20スライスは band₂₁=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12→14→16→18→20 と増加)。**M21 の定性的事実 (t20 と同様)**: M21 = NumL(21)−21NumL(20) の負領域は上位 a で走査窓内に閉じない (a=62 では v=245..59999 で負・t19 の窓 (v ≤ 180 で閉じる) と質的に相違)、初回負値ドリフトは 1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,4,4,4,5,5,5,6,7,8,9,10,11,13,16,20,27,39,68,245 (a ∈ [21,62])、a ≥ 63 は G21-POS チェーンでクリーン — 基底未満ではブラケット B21 が M21 を支配するため小ケース閉包が本質的。**k=22 覗き (有限観測)**: d₂₂(26,1) < 0 で a=k+4 行負は5例目、d₂₂(27,1) > 0 で a=k+5 行は清浄 — **w(22)=4 は w=4 段の5回連続** (a=23 {1,2}, a=24 {1,2}, a=25 {1}, a=26 {1} は k=18..21 と同形状) — T22-EXACT は例外4行 (a=23 {1,2}, a=24 {1,2}, a=25 {1}, a=26 {1}) を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, bandwidth-confirmation, m-drift-window, t22-forecast]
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
scope: |
  t=0 列の k=21 スライス d₂₁(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8472 (k=20) に続き k=21 を全称解決し、t=0 列を
  k ≤ 21 全域で完全確定する。k=21 は (1) **K8471/K8472 k=21 覗き
  予報の全称確定** (例外帯4行 a=k+1..k+4 と a=k+1/a=k+2 行の
  2負点 {1,2}、a=k+4 行の単一負点が予報どおり — w=4 段の
  4回連続)、(2) 証明書基底が K8422 THRESH-FLIP の法則の第14予言的
  消費 (a₀(21) = 63、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/
  51/55/59/63 = a₀(5..21) が14例連続で予言的中、N=42 の最小性も
  機械確認)、(3) K8419 ブラケット係数公式の k=21 インスタンス
  B21 が d₁₉ を初めて含み、d₁₉ の再結合定義域が K8471 の例外行4本
  (a=20..23) により a ≥ 24 になる (d₁₄→d₁₅→d₁₆→d₁₇→d₁₈→d₁₉ と
  スキップ構造が更に1つ上の k に移動)、(4) 基底直下の非例外
  スライスが band₂₁=1 を持つのが20スライス (a=43..62) になる
  (スライス数 1→3→4→6→7→9→10→12→14→16→18→20)、(5) **M21 の
  負領域が走査窓内で閉じない**という t20 と同様の定性的事実の
  再確認 (a=62 で v=245..59999 負・ブラケット B21 が支配)、
  (6) **k=22 覗きで w(22)=4 が5回連続** (a=k+4 行負は5例目、
  a=k+5 行清浄、k=18..21 と同形状) を有限観測で pinned、の6点で
  構造的に新しい。証明は t20 キットと完全同型 (TT-POS 置換 →
  BRACKET-DECOMP → PAIR 不等式 → G-POS Taylor 証明書 →
  小ケース多項式閉包) で、全物体 (Q21C, C21, C21_TAY23,
  EXC2021, P, S, E63, S_TAY63, E_TAY63, D21_a×41, B21_COEFF)
  を新規生成し、決定論的検証キット (8ゲート 137,633
  チェック・tamper 10/10 fail-closed) で機械検証。
proof-sketch: |
  d₂₁ = NumL(21) − 21NumL(20) + 210NumL(19) − 1330NumL(18)
      + 5985NumL(17) − … + 21NumL(1) (交互二項、NumL(0)=0)。
  band₂₁ = (a−22)//21。
  (i) v ≤ band₂₁: DK-ZEROS k=21 (K8406) と BOARD-ZEROS。
  (ii) band₂₁ < v ≤ band₂₀: NumL(1..20)=0 なので d₂₁ = NumL(21)
      > 0 (TT-POS-T21)。
  (iii) v ≥ band₂₀+1, a ≥ 63: d₂₁ = M₂₁ + B₂₁ (K8419)。
      B₂₁ = 210d₁₉ + … + 399d₁ ≥ 0 (T19..T1-EXACT、d₁₉ は
      K8471 例外行 a=20..23 により a ≥ 24、使用は a ≥ 63)。
      PAIR-20-21 (20(21v−m) − 21(20v−m) = m ≥ 0) より
      M₂₁ ≥ W₂₀G₂₁/(20^{a−21}(20v−a+21))。
      G21-POS: s = 20v−a+20, u = a−20+s = 20v とおくと
      20²⁰G₂₁ = 21^{a−21}R₂₁ − 21·20^{a−21}R₂₀′ で、
      a ≥ 63 では 21(20/21)^{a−21} ≤ 21·20⁴²/21⁴² (a=63 で
      厳密相等・K8422 THRESH-FLIP 第14消費) と S_i(a) > 0 から
      c_i = 21^{a−21}P_i − 21·20^{a−21}S_i ≥ 21^{a−63}E63_i > 0
      (E63_i = 21⁴²P_i − 21·20⁴²S_i、S_i と E63_i は a=63 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {26..62} (基底 a₀(21)=63 未満): per-a 完全多項式
      恒等式。a ∈ {26..42} は v=1 シフト全正、a ∈ {43..62} は
      band₂₁=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452/K8455/K8461/K8471/K8472 の前例構造の
      20スライス版)。
  (v)-(viii) 例外行 a=25 (p(w+2) 全正・a=k+4 は4例目)、a=24
      (p(w+2) 全正)、a=23 (p(w+3) 全正・2負点)、a=22
      (p(w+3) 全正・2負点)。
  TT-POS-T21: s = 21v−(a−21) 置換で P₂₁(a,s) =
      21²⁰Q₂₁(a,(a−21+s)/21) の係数 C21_i (deg_a ≤ 21) が
      a=23 中心全非負 Taylor 証明書 (const > 0) を持ち、例外
      (22,21) は P₂₁(22, 20+w) の s_min=20 全正証明書で閉じる
      (v=1 で s=20)。
evidence: |
  検証キット caps-m4row-t21exact-20270101 (research/experiments/
  caps-m4row-t21exact-20270101/)。scripts/verify_t21exact.py は
  stdlib のみ・決定論的・fail-closed、8ゲート ALL PASS
  (137,633 チェック ~46.2 秒、再実行で md5 同一
  (1fad2af5d178ac2cd0ef0609c70c75d7))。tamper 10/10
  検出 (band, q21lead, p0lead, tay-e, tay-s, engine-t21,
  d2122, e63id, b21coeff, c21tt)。k=22 覗きピン (d₂₂(23..27,
  v∈{1,2}) 10点) は G5 に有限観測として収め、全称主張とは
  明確に区別。11×11 空盤は UNKNOWN のまま、verdicts 不消費。
  独立組立 xcheck (2027-01-01 1850z fast lane、caps-m4row-
  t21exact-xcheck-20270101): 並行セッションが独立のジェネレータ・
  アセンブラで組み立てた第二の T21-EXACT 証明書 (8ゲート ALL PASS
  131,824 チェック、決定論的 md5 2f9e5ef7d0cc3ec896d18269ca30d225、
  tamper 10/10 fail-closed) と本キットの突き合わせが ALL PASS
  (7ゲート 20,983 チェック、fail-closed): エンジン格子 11,400+4,140
  点完全一致、独立生成テーブル定数 (Q5C..Q21C, C21, C21_TAY23,
  EXC (EXC2121/EXC2021), P, S, E63, S_TAY63, E_TAY63, B21_COEFF,
  D21_a×41) が全て厳密一致、例外値7点と k=22 覗きピン11点
  (d₂₂(28,1) 含む) を双方のエンジンが再現。同一作者の並行組立
  xcheck であり第三者実装ではないが、組立段階のバグ (テーブル
  破損・転写・ゲート配線・エンジン回帰) はこの照合で排除された。
