---
id: K8418
title: "CAPS クロス除数問題 d₆(0) の完全ゼロ集合: Theorem T6-EXACT (全整数 a ≥ 8, v ≥ 0 で d₆(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−7)/6⌋、帯外厳密正; a=7 例外は完全特徴化: v=0 のみゼロ・v ∈ {1,2} で負 (−643680, −924480)・v ≥ 3 で正) — K8406 DK-ZEROS の k=6 逆方向 (帯外に追加ゼロなし) を全称証明し、t=0 列を k ≤ 6 全域で完全確定。新機構2つ: (1) ブラケット分解 B6 = 15d₄+40d₃+45d₂+24d₁ (d₆ の低次ブラケットが既証明 T_j-EXACT (j ≤ 4) の正結合で書ける)、(2) ペアリング不等式 PAIR-65 (5(6v−m) − 6(5v−m) = m ≥ 0) と新補題 G6-POS (s = 5v−a+5 置換で 5⁵G6 = 6^{a−6}R₆ − 6·5^{a−6}R₅、s-係数の支配 E10_i = 216P_i − 625S_i が a=10 中心の全正 Taylor 証明書で全称正、定数 625/216 = 6(5/6)⁴ は a=10 で厳密)。k=5 と同型の a=k+1 例外 (a=7, v ∈ {1,2}) を含み、K-EXACT-FIXED パターンの k=6 スライスを全称定理に昇格"
kind: theorem
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, beyond-tier, universal-theorem, t0-column, sign-structure, structural-zero, zero-set, hand-proof, taylor-certificate, threshold-substitution, pairing-inequality, k8406-converse, k-exact-fixed, small-case-closure, bracket-decomposition]
relations:
  - extends K8406
  - extends K8409
  - extends K8411
  - extends K8413
  - extends K8414
  - depends-on K8404
  - depends-on K8406
  - depends-on K8407
  - depends-on K8409
  - depends-on K8411
  - depends-on K8413
  - related K8417
scope: |
  t=0 列の k=6 スライス d₆(0)|(a,v) のゼロ集合と帯外符号を
  完全に決定する。K8406 DK-ZEROS は全 k で帯内ゼロを与えるが
  逆向き (帯外追加ゼロなし) は与えない。K8409 (k=2)・K8411
  (k=3)・K8413 (k=4)・K8414 (k=5) に続き k=6 を全称解決し、
  t=0 列を k ≤ 6 全域で完全確定する。k=6 は k=5 と同じく
  a=k+1 (a=7) に例外 (v ∈ {1,2} で負) を持つが、a ≥ 8 では
  完全にクリーンであることを全称証明する。k=6 では
  K8414 の E_a chain ブラケット機構に代わる新機構
  (ブラケット分解) を導入し、一般 k への道を開く。
content: |
  **Theorem T6-EXACT (全称・hand proof)**:
  (1) 全整数 a ≥ 8, v ≥ 0: d₆(0)|(a,v) = 0 ⟺ 0 ≤ v ≤ ⌊(a−7)/6⌋、
  帯外厳密正。
  (2) a = 7: d₆(0)|(7,0) = 0、d₆(0)|(7,1) = −643680 < 0、
  d₆(0)|(7,2) = −924480 < 0、v ≥ 3 で厳密正。
  特に全平面 (a ≥ 7) でゼロ集合は帯と厳密一致し、帯外の
  非正値は (7,1), (7,2) の2点のみ。

  証明 (5 レジーム、d₆ = NumL(6) − 6NumL(5) + 15NumL(4)
  − 20NumL(3) + 15NumL(2) − 6NumL(1)、band := ⌊(a−7)/6⌋、
  band₅ := ⌊(a−6)/5⌋、band₄ := ⌊(a−5)/4⌋):
  (i) 帯内 v ≤ band (a ≥ 7): DK-ZEROS k=6 (K8406)。NumL(6) の
  6項は各々消滅 (v=0 は tv 因子、v ≥ 1 は j = 6v+6 ∈ [4,a−1]
  (t1/t2)・[1,a−1] (t3/t4)、i = 6v ∈ [0,a−1] (t5)・[0,a−2)
  (t6)、6v ≤ a−7 を使用)。NumL(t ≤ 5) も band ≤ band_t より
  消滅 (BOARD-ZEROS、K8406)。d₆ = 0。
  (ii) 中間 band < v ≤ band₅ (a ≥ 8): NumL(1..5) = 0 より
  d₆ = NumL(6) > 0 (TT-POSITIVITY-T18 t=6、K8407、a ≥ 7 を
  要求)。
  (iii) 帯外 v ≥ band₅+1 (a ≥ 10): **ブラケット分解 (新機構)**:
  d₆ = [NumL(6) − 6NumL(5)] + B6、
  B6 = 15NumL(4) − 20NumL(3) + 15NumL(2) − 6NumL(1)
     = 15d₄ + 40d₃ + 45d₂ + 24d₁ (係数検算: 15d₄+40d₃+45d₂+24d₁
  = 15NumL(4)−20NumL(3)+15NumL(2)−6NumL(1))。T4-EXACT (K8413)・
  T3-EXACT (K8411)・T2-EXACT (K8409)・T1 (K8404) より各 d_j ≥ 0
  (a ≥ 6 全平面) かつ v ≤ band_j で d_j = 0。よって
  band₅ < v ≤ band₄ では B6 = 0、v ≥ band₄+1 では
  B6 ≥ 15d₄ > 0。主比較は新ペアリング PAIR-65:
  5(6v−m) − 6(5v−m) = m ≥ 0 と因子正値性 (5v−m ≥ 2・6v−m ≥
  0.2a+1) より W₆ ≥ (6/5)^{a−6}W₅/(5v−a+6)、Q₆ > 0
  (TT-POSITIVITY t=6 + W₆ > 0 + T-FACTOR) で
  NumL(6) − 6NumL(5) ≥ W₅·G6_a(v)/(5^{a−6}(5v−a+6))、
  G6_a(v) := 6^{a−6}Q₆(v) − 6·5^{a−6}(5v−a+6)Q₅(v)。

  **Lemma G6-POS (新規・a ≥ 10 全称)**: s = 5v−a+5 ≥ 0・
  u = a−5+s = 5v で 5⁵G6 = 6^{a−6}R₆(a,s) − 6·5^{a−6}R₅(a,s)、
  R₆ = 5⁵Q₆(a,u/5)・R₅ = 5⁵(s+1)Q₅(a,u/5) は s の五次、
  s-係数 P_i(a)/S_i(a) (a の ≤6/≤5 次整数多項式、閉形式特定済み)。
  a ≥ 10 で 6(5/6)^{a−6} ≤ 625/216 (a=10 で厳密等号) かつ
  S_i(a) > 0 より各 s-係数
  c_i = 6^{a−6}P_i − 6·5^{a−6}S_i ≥ 6^{a−6}E10_i(a)/216、
  E10_i = 216P_i − 625S_i。S_i・E10_i とも a=10 中心の全正
  Taylor 証明書 (例: S₅ = 234375+46875(a−10)、
  E10₅ = 4681065+936213(a−10) = 936213(a−5)) ⟹ 実数 a ≥ 10 で
  全称正 ⟹ 全 c_i > 0 ⟹ 5⁵G6 > 0 for s ≥ 0 ⟹ 帯外で
  NumL(6) − 6NumL(5) > 0。**構造的観察**: 定数 625/216 =
  6(5/6)⁴ は a=10 (= 2k−2) の値に厳密一致し、K8414 の
  320/125 = 5(4/5)³ (a=8 = 2k−2) と同型。K8417 Q-LEAD の
  全称 lead 3t^t(a−5) は q₅(a) = 139968(a−5) = 3·6⁶(a−5) として
  現れ、s⁵ 支配 E10₅ = 936213(a−5) > 0 に直結。

  (iv) a = 8, 9 (G6-POS レジーム外: M65 = NumL(6)−6NumL(5) は
  a=8 で v ≥ 2、a=9 で v ≥ 8 で負、陽多項式閉鎖が本質):
  d₆(0)|(8,v) = −187200v+352800v²+2109600v³+735120v⁴−5184000v⁵+
  4147920v⁶+1723680v⁷ (per-a 完全恒等式)、p(w+1) =
  3697920+20820960w+57668400w²+96497280w³+97362720w⁴+
  55900800w⁵+16213680w⁶+1723680w⁷ 全係数正 ⟹ v ≥ 1 で正。
  d₆(0)|(9,v) = 1071360v−3366720v²−8029440v³+11550240v⁴+
  51187680v⁵−55046880v⁶+43535520v⁷+22861440v⁸、p(w+1) =
  63763200+429747840w+1282386240w²+2253094560w³+2565829440w⁴+
  1915392960w⁵+889822080w⁶+226427040w⁷+22861440w⁸ 全係数正 ⟹
  v ≥ 1 で正。いずれもゼロ集合は {0} = band、負値なし。
  (v) a = 7: d₆(0)|(7,v) = 43200v+32400v²−362880v³−641520v⁴+
  194400v⁵+90720v⁶ (per-a 完全恒等式)、p(w+3) = 52034400+
  132157440w+124837200w²+58423680w³+14521680w⁴+1827360w⁵+
  90720w⁶ 全係数正 ⟹ v ≥ 3 で正、v ∈ {1,2} は陽な負値。

  **帰結 (K-EXACT-FIXED)**: t=0 列は k ≤ 6 で完全確定
  (K8409・K8411・K8413・K8414・K8418)。k ≥ 2 で a=k+1 に
  負値例外を持つのは k=5 (a=6, v ∈ {1,2}) と k=6 (a=7,
  v ∈ {1,2}) のみと確定 (k ∈ {2,3,4} は例外なし・k=6 で
  a=k+2=8 は例外なし)。ブラケット分解は一般 k への道を開く
  (d_{k+1} のブラケットが d_1..d_{k−1} の正結合で書けるかが
  鍵、開放)。

  **開放課題**: k=7 EXACT (ブラケット B7 = 21NumL(5)−… が
  d_1..d₅ の正結合で書けるか、PAIR-76・証明書基底 a=12 = 2k−2・
  定数 7(6/7)⁵、a ∈ {9,10,11} は陽多項式閉鎖が必要か)、
  一般 k のブラケット係数公式、TT-POSITIVITY t ≥ 9。
evidence: |
  専用 kit research/experiments/caps-m4row-t6exact-20270101/
  (README.md + scripts/verify_t6exact.py +
  output/t6_verification.json + MANIFEST.sha256):
  8 ゲート ALL PASS (~2.6 秒・60,955 チェック)・決定論的
  (再実行で byte-identical、md5 254c1d0f431b828c8cf3df0304879dde、
  timing は hash 対象外)・stdlib のみ・完全数 (Fraction)・
  fail-closed。
  G1-REG 6,618 (T-FACTOR t ∈ {2..6} を per-a 完全証明、t=6 形式
  NumL(6) = W₆Q₆ は本項目が新規に確立・Q₆ 閉形式を K8406
  Q_poly(a,6) と双変数完全格子 (deg_a 6 × deg_v 5 → 7×6) で照合・
  Q₂〜Q₅ 再タイ) / G2-BAND 3,510 (NumL(6) 6項消滅機構) /
  G3-MID 472 / G4-OUT 32,861 (PAIR-65 因子恒等式・レジーム符号・
  積不等式・s-分解 per-a 完全格子 (R₆/R₅ 直接構成照合)・P/S
  support・E10 恒等式・a=10 中心 Taylor 証明書を完全格子で再現し
  全係数正を assert・216·6·5^{a−6} ≤ 625·6^{a−6} (a ∈ [10,300])・
  c_i > 0 直接 support・主 chain M65 ≥ W₅G6/(5^{a−6}(5v−a+6)) > 0・
  B6 分解恒等式・d_j ≥ 0 再タイ・sub-range 構造 (B6=0 / d₄>0)・
  d₆ = M65+B6 split) / G5-CENSUS 1,274 (a ∈ [7,30] × v ∈ [0,50] +
  {50,100}・a=7 例外値) / G5X-EXT 8,154 (a ∈ [7,60] × v ∈ [0,150]) /
  G6-SMALL 183 (a=7,8,9 陽多項式: per-a 完全恒等式・shift 全正
  形式・taylor_shift 再現・例外値) / G7-DKX 7,883 (DK-ZEROS
  k ∈ {1..6} 交差タイ + EXACT 逆方向 k ∈ {2..6} 相互整合)。
  捏造テスト 9 種 fail-closed 確認 (帯境界 +1・Q₆ lead +1・
  P₀ lead +1・Taylor E10₀ 定数 +1・Taylor S₀ 定数 +1・engine
  t=6 選択的 +1・D6₇ v-係数 +1・E10₅ 定数 +1・B6 係数 40→41、
  いずれも検出・exit 1)。
  check.py/build.py は PC 到達不可のため未実行。
verdict: |
  Theorem T6-EXACT は hand proof 付き全称定理。エピステミック
  階層: (i) レジーム (i)/(ii) は K8404・K8406・K8407 の既証明
  全称定理の上に構成、(ii) レジーム (iii) の PAIR-65・G6-POS・
  ブラケット分解は hand proof (機械は因子的恒等式・s-分解・
  P/S/E10 閉形式・Taylor 証明書・積不等式・主 chain・有限ピンを
  完全数で支持)、ブラケット分解の d_j ≥ 0 依存は K8404/K8409/
  K8411/K8413 の既証明全称定理、(iii) レジーム (iv)/(v) の
  a=7,8,9 は固定 a の1変数多項式の per-a 完全恒等式 + shift
  全正係数形式 (機械検証済み、w ≥ 0 で自明に正)、(iv) G5/G5X
  ゼロ集合厳密一致は有限センサス (全称性は hand proof が担う)。
  G6-POS の全称段階は「a=10 中心全正 Taylor 係数 ⟹ 実数 a ≥ 10
  で正」のみ (機械検証済み)。verdicts は不消費。全行
  adoption-pending scratch。WIN/LOSS 判定は chain owner 専権。
