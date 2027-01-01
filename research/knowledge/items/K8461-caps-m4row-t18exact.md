---
id: K8461
title: "CAPS クロス除数問題 d₁₈(0) の完全ゼロ集合: Theorem T18-EXACT (全整数 a ≥ 19, v ≥ 0 で d₁₈(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−19)/18⌋、a ≥ 23 で帯外厳密正; 例外行4本を完全特徴化: a=19 は v ∈ {1,2} 負 (−3123924351481752698880000, −2701213888416698835468288000) (a=k+1 行14例連続)、a=20 は v ∈ {1,2} 負 (−125455363818472115011584000, −57972437978722801874436096000) — a=k+2 行2負点は2例目、a=21 は v=1 のみ負 (−2829050174805362494930944000) — a=k+3 負行は5例目、a=22 は v=1 のみ負 (−3751170889395244766330880000) — **a=k+4 行が負になる初の k (K8455 k=18 覗きによる有限観測予報を全称証明で確定)**、a=k+5 行 (a=23) は清浄 (d₁₈(23,1) = 2548254980304845493617295360000 > 0) — **w(18)=4・例外帯4行 a=19,20,21,22 は例外帯幅の初の跳躍として確定** (K8437 BANDWIDTH センサスの w=4 段 (k=18 開始) と K8455 覗き予報どおり)、t=0 列を k ≤ 18 全域で完全確定。**閾値法則の第11予言的消費**: 帯外証明書基底は a ≥ 51 = a₀(18) (K8422 THRESH-FLIP、N=33 が機械確認最小・N=32 は E50_i Taylor 証明書不全、基底列 8/10/13/16/19/22/26/29/33/36/40/43/47/51 = a₀(5..18))。機構: K8419 BRACKET-DECOMP の第12消費として B18 = 153d₁₆+1632d₁₅+9180d₁₄+34272d₁₃+92820d₁₂+190944d₁₁+306306d₁₀+388960d₉+393822d₈+318240d₇+204204d₆+102816d₅+39780d₄+11424d₃+2295d₂+288d₁ (d₁₆ を含む最初のブラケット・再結合は K8452 の d₁₆ 例外行3本 (a=17,18,19) により a ≥ 20)、PAIR-17-18 (17(18v−m) − 18(17v−m) = m ≥ 0) と新補題 G18-POS (s = 17v−a+17 置換で 17¹⁷G18 = 18^{a−18}R₁₈ − 18·17^{a−18}R₁₇、E51_i = 18³³P_i − 18·17³³S_i が a=51 中心の全正 Taylor 証明書で全称正、定数 18·17³³/18³³ は a=51 で厳密)。**補題 TT-POS-T18 (TT-POSITIVITY の t=18 拡張)**: NumL(18) の完全ゼロ集合と帯外正性を a ≥ 19 で全称証明 (s = 18v−(a−18) 置換、C18_i の a=20 中心全非負 Taylor 証明書 (per-係数最小基底は {6,11,15,17,18,19,20} に散らばるが一様基底20 = k+2 が支配) + 例外 (19,18) の s_min=17 全正証明書)。T-FACTOR t=18 は a ≥ 18 で成立。a=37..50 の14スライスは band₁₈=1 の構造的ゼロ {0,1} を持ち shift 2 が必要 (スライス数は 1→3→4→6→7→9→10→12→14 と増加)。**k=19 覗き (有限観測)**: d₁₉(23,1) < 0 で a=k+4 行は2例目、d₁₉(24,1) > 0 で a=k+5 行は清浄 — **w(19)=4 は w=4 段の初の反復** (a=20 {1,2}, a=21 {1,2}, a=22 {1}, a=23 {1} は k=18 と同形状) — T19-EXACT は例外4行 (a=20 {1,2}, a=21 {1,2}, a=22 {1}, a=23 {1}) を必要とする"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition, thresh-flip-consumption, tfactor-domain, tt-positivity-extension, near-diagonal-pattern, band-width-growth, band-width-jump, bandwidth-confirmation, t19-forecast]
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
  - related K8456
  - related K8458
scope: |
  t=0 列の k=18 スライス d₁₈(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8455 (k=17) に続き k=18 を全称解決し、t=0 列を
  k ≤ 18 全域で完全確定する。k=18 は (1) **K8455 k=18 覗き予報の
  全称確定** (例外帯4行 a=k+1..k+4 と a=k+1/a=k+2 行の2負点 {1,2}、
  a=k+4 行の単一負点が予報どおり — 例外帯幅の跳躍 w(18)=4 が
  事前判明した最初の k)、(2) 証明書基底が K8422 THRESH-FLIP の
  法則の第11予言的消費 (a₀(18) = 51、基底列 8/10/13/16/19/22/26/
  29/33/36/40/43/47/51 = a₀(5..18) が11例連続で予言的中、N=33 の
  最小性も機械確認)、(3) K8419 ブラケット係数公式の k=18
  インスタンス B18 が d₁₆ を初めて含み、d₁₆ の再結合定義域が
  K8452 の例外行3本 (a=17,18,19) により a ≥ 20 になる
  (d₁₃→d₁₄→d₁₅→d₁₆ とスキップ構造が更に1つ上の k に移動)、
  (4) 基底直下の非例外スライスが band₁₈=1 を持つのが14スライス
  (a=37..50) になる (スライス数 1→3→4→6→7→9→10→12→14)、
  (5) **k=19 覗きで w(19)=4 が反復** (a=k+4 行負は2例目、
  a=k+5 行清浄、k=18 と同形状 — w=4 段の初の反復) を有限観測で
  pinned、の5点で構造的に新しい。K8456 shapewave センサス
  (1500z レーン、off ≤ 14) は4行すべての形状と一致。証明は
  t17 キットと完全同型 (TT-POS 置換 → BRACKET-DECOMP → PAIR
  不等式 → G-POS Taylor 証明書 → 小ケース多項式閉包) で、
  全物体 (Q18C, C18, C18_TAY20, EXC1918, P, S, E51, S_TAY51,
  E51_TAY51, D18_a×32, B18_COEFF) を新規生成し、決定論的検証
  キット (8ゲート 104,627 チェック・tamper 10/10 fail-closed)
  で機械検証。
proof-sketch: |
  d₁₈ = NumL(18) − 18NumL(17) + 153NumL(16) − 816NumL(15)
      + 24480NumL(14) − … − 18NumL(1) (交互二項、NumL(0)=0)。
  band₁₈ = (a−19)//18。
  (i) v ≤ band₁₈: DK-ZEROS k=18 (K8406) と BOARD-ZEROS。
  (ii) band₁₈ < v ≤ band₁₇: NumL(1..17)=0 なので d₁₈ = NumL(18)
      > 0 (TT-POS-T18)。
  (iii) v ≥ band₁₇+1, a ≥ 51: d₁₈ = M₁₈ + B₁₈ (K8419)。
      B₁₈ = 153d₁₆ + … + 288d₁ ≥ 0 (T16..T1-EXACT、d₁₆ は
      K8452 例外行 a=17,18,19 により a ≥ 20、使用は a ≥ 51)。
      PAIR-17-18 (17(18v−m) − 18(17v−m) = m ≥ 0) より
      M₁₈ ≥ W₁₇G₁₈/(17^{a−18}(17v−a+18))。
      G18-POS: s = 17v−a+17, u = a−17+s = 17v とおくと
      17¹⁷G₁₈ = 18^{a−18}R₁₈ − 18·17^{a−18}R₁₇ で、
      a ≥ 51 では 18(17/18)^{a−18} ≤ 18·17³³/18³³ (a=51 で
      厳密相等・K8422 THRESH-FLIP 第11消費) と S_i(a) > 0 から
      c_i = 18^{a−18}P_i − 18·17^{a−18}S_i ≥ 18^{a−51}E51_i > 0
      (E51_i = 18³³P_i − 18·17³³S_i、S_i と E51_i は a=51 中心
      の全正 Taylor 証明書を持つ)。
  (iv) a ∈ {23..50} (基底 a₀(18)=51 未満): per-a 完全多項式
      恒等式。a ∈ {23..36} は v=1 シフト全正、a ∈ {37..50} は
      band₁₈=1 の構造的ゼロ {0,1} で shift 2 (K8431/K8437/
      K8450/K8451/K8452/K8455 の前例構造の14スライス版)。
  (v)-(viii) 例外行 a=22 (p(w+2) 全正・初の a=k+4)、a=21
      (p(w+2) 全正)、a=20 (p(w+3) 全正・2負点)、a=19
      (p(w+3) 全正・2負点)。
  TT-POS-T18: s = 18v−(a−18) 置換で P₁₈(a,s) = 18¹⁷Q₁₈(a,(a−18+s)/18)
      の係数 C18_i (deg_a ≤ 18) が a=20 中心全非負 Taylor 証明書
      (const > 0) を持ち、例外 (19,18) は P₁₈(19, 17+w) の
      s_min=17 全正証明書で閉じる (v=1 で s=17)。
evidence: |
  検証キット caps-m4row-t18exact-20270101 (research/experiments/
  caps-m4row-t18exact-20270101/)。scripts/verify_t18exact.py は
  stdlib 仅・決定論的・fail-closed、8ゲート ALL PASS
  (104,627 チェック ~23.5 秒、再実行で byte-identical、
  出力 md5 37a83af6435e4116714ad8e197903ee6)。tamper 10/10
  検出 (band, q18lead, p0lead, tay-e51, tay-s, engine-t18,
  d1819, e51id, b18coeff, c18tt)。k=19 覗きピン (d₁₉(20..24,
  v∈{1,2}) 10点) は G5 に有限観測として収め、全称主張とは
  明確に区別。11×11 空盤は UNKNOWN のまま、verdicts 不消費。

---

**番号変更 (2027-01-01 1615z レーン)**: 本項目は当初 K8459 として出版
(commit c5239234・16:29:32Z) したが、並走レーンが63秒早く (16:28:29Z・
commit 08fc46db) 同番号で K8459-uniform-two-column-profile-n4-n9 を出版
していたことが判明したため、K8461 に付け直した (先着を尊重)。t18 キット
README の参照も更新済み。旧ファイル K8459-caps-m4row-t18exact.md は削除。
