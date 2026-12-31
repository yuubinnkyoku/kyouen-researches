---
id: K8331
title: "CAPS クロス除数問題 m=4 行: 定理SEED-T (d_0 播種則の全称証明 NumL_a(4,v) = 0 ⟺ a ≥ 4v+5) + 定理BFP (境界正値 NumL_a(M+1,v) > 0、5項恒等式とオフセット優越による3サブケース証明) による **定理FRONT-DEPTH** d_k(4,v) = 0 ⟺ k ≤ M−4 (M = ⌊(a−1)/(v+1)⌋) の確定 — K8325 L1 播種則・L2 寿命則が系として全称統一され各年の d_0 等号集合 {2..⌊(a−5)/4⌋} とゼロ前面 {0..M−4} が全 a で完全予測可能、Z-ROW 構造ゼロ補題・崩壊恒等式 d_{M−3}=Num(M+1) 併証"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, seed-law-universal-proof, d0-equality-set-fully-predictable, factorization-identity, dominance-bound, structural-zero-lemma, collapse-identity, front-depth-theorem, bfp-boundary-positivity, five-term-identity, offset-domination, l1-l2-unification, k8325-l1-promoted, k8325-l2-promoted, phase-verifier-g3-universal, independent-cross-verification]
relations:
  - extends K8287
  - extends K8319
  - extends K8325
  - extends K8326
  - extends K8327
  - extends K8328
  - extends K8329
artifacts:
  - research/experiments/caps-m4row-seed-theorem-20261231/README.md
  - research/experiments/caps-m4row-seed-theorem-20261231/scripts/verify_seed_theorem.py
  - research/experiments/caps-m4row-seed-theorem-20261231/scripts/explore_seed_theorem.py
  - research/experiments/caps-m4row-seed-theorem-20261231/scripts/explore_front_law.py
  - research/experiments/caps-m4row-seed-theorem-20261231/output/seed_theorem_verification.json
  - research/experiments/caps-m4row-seed-theorem-20261231/output/front_law_grid_report.json
  - research/experiments/caps-m4row-seed-theorem-20261231/MANIFEST.sha256
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/README.md
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/scripts/verify_front_xcheck_degen.py
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/output/front_xcheck_degen_verification.json
  - research/experiments/caps-m4row-front-xcheck-degen-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal theorem、手証明 + 機械対照 877,221 チェック)。**3定理併証**。

  **定理SEED-T — 全 v ≥ 2・全 a ≥ 6 で NumL_a(4,v) = d_0(4,v) = 0 ⟺ a ≥ 4v+5**。
  K8325 L1 播種開始則 seed(v) = 4v+5 (掃引 a=6..60 の観測) の全 a 昇格。証明は4
  ステップ: (S1) 因数分解恒等式 NumL_a(4,v) = P4(a,v)·F(a,v)、P4 = Π_{j=4}^{a−1}
  (4v+4−j) (6構成子項すべてが t=4 で P4 を因数に持つ。t3, t4 の P1 = R3·P4、
  t5, t6 の U5 = P4·W4・U6 = P4·W3)、F(a,v) = 768(a−5)v³ − 192(a²−10a+27)v² +
  32(a³−12a²+50a−72)v − 2(a⁴−16a³+89a²−218a+216) (v については3次・v⁴項は消
  える・bivariate 展開14項)。(S2) P4 = 0 ⟺ 因子 j = 4v+4 が [4, a−1] に入る ⟺
  a ≥ 4v+5 (v ≥ 2 で 4v+4 ≥ 8)、a ≤ 4v+4 では全因子 ≥ 4v+5−a ≥ 1 > 0 で
  P4 > 0 → 定理は F > 0 on {v ≥ 2, 6 ≤ a ≤ 4v+4} と同値。**播種の構造的理由:
  t=4 では N = t(v+1) = 4v+4 なので積 Π_{j=4}^{a−1}(N−j) は j = 4v+4 が範囲に入る
  瞬間 (a = 4v+5) に消滅因子を得る — 「4年ごとに1個」の成長はこの因子構造の
  直接の帰結**。(S3) F > 0 の場合分け (s := 4v+4−a): Case A (0 ≤ s ≤ 2v):
  F ≥ 4Q3 − 2(2v)⁴ − 12(2v)³ = GA(v) = 32v(31v³−51v²+22v−3) > 0 (h(2) = 85 > 0・
  h'(v) = 93v²−102v+22 ≥ v(93v−102) > 0 for v ≥ 2 で単調増加)。Case B
  (2v < s ≤ 4v−2 ⟺ 6 ≤ a ≤ 2v+3): v の3次式として A3 = 768(a−5) > 0・A2 < 0・
  A1 > 0 (a ≥ 6)・A0 = −2(a⁴−16a³+89a²−218a+216)。a ∈ {6,7} は閉形式3次式が
  v ≥ 2 で増加 (F(6,2) = 4,704・F(7,2) = 9,864 > 0)。a ≥ 8 は F = v²(A3v − |A2|) +
  A1v + A0 とくくり v ≥ (a−3)/2 を代入: A3v − |A2| ≥ 192(a²−6a+3) > 0 で
  F ≥ GB(a) = 62a⁴−784a³+3502a²−6572a+4320、GB(8) = 28,416 > 0・GB'(8) = 25,908
  > 0・GB''(8) = 16,988 > 0・GB'''(8) = 7,200 > 0・GB'''' = 1,488 > 0 の単調性連鎖
  で GB(a) > 0 (a ≥ 8)。(S4) 結論: a ≥ 4v+5 → P4 = 0 → Num = 0、a ≤ 4v+4 →
  P4 > 0 かつ F > 0 → Num > 0。**帰結: 各年の d_0 等号集合は全 a ≥ 6 で
  {v ≥ 2 : 4v+5 ≤ a} = {2, …, ⌊(a−5)/4⌋}** (a=29, 30 で {2..6}、a=33 で {2..7}・
  v=8 播種は a=37)。位相検証器 (L(31)+) の G3 は d_0 等号構造を有限掃引に頼らず
  定理として引用可能 (d_0 の正値化境界 nb は ⌊(a−5)/4⌋+1 に等しい)。

  **定理BFP (境界正値・1815z 追加証明) — 全 v ≥ 2・a ≥ 6 で M := ⌊(a−1)/(v+1)⌋
  ≥ 4 のとき NumL_a(M+1, v) > 0**。パラメータ化 a−1 = M(v+1)+r (r ∈ [0, v])、
  τ := M+1。(B1) τ−a = −(Mv+r)、P := Π_{j=4}^{a−1}(τ(v+1)−j) > 0 (最小因子
  v+1−r ≥ 1)、Q3' = Π_{i=0}^{3}(τv−i) > 0、Q2' = Π_{i=0}^{2}(τv−i) > 0、
  R3' = Π_{j=1}^{3}(τ(v+1)−j) > 0。(B2) 消滅分類: t5 = 0 ⟺ v ≤ M+r、t6 = 0 ⟺
  v ≤ M+r−1 → 3サブケース A (v ≤ M+r−1)・B (v = M+r)・C (v > M+r)。(B3) 5項
  恒等式 Num(τ) = P·[4Q3' + 2(τ−1)τ·Q2' + τ·R3'·((M−2)v+r)] − 2·t5 − t6
  (t3・t4 が t=τ で共通因数 R3'·P を持ち合流)。(B4) サブケースA: t5 = t6 = 0・
  ブラケット全因子正 ((M−2)v+r ≥ 2v > 0 for M ≥ 4) → 即正。(B5) オフセット
  優越 (サブケースB・C): オフセット多重集合 D_P3 = {τ−j : j ∈ [4,a−1]} ∪
  {0,−1,−2,−3} は D_U5 = {0,…,−(a−1)} を、D_P2 = {τ−j : j ∈ [4,a−1]} ∪
  {0,−1,−2} は D_U6 = {0,…,−(a−2)} をソート後 position-wise 支配 (各閾値 x で
  の #≥x counting 論法、x=0 で厳密) → P·Q3' > U5・P·Q2' > U6 (U 非ゼロ時)。
  サブケースB: 2(τ−1)τPQ2' > 2t6 > t6。サブケースC: 4PQ3' > 4U5 = 2·(2t5) かつ
  2(τ−1)τPQ2' > 2t6 > t6。両サブケースで Num(τ) > 0。M = 3 の境界 (k=0) は
  定理SEED-T が既に対応。

  **定理FRONT-DEPTH — 全 v ≥ 2・a ≥ 6 で d_k(4,v) = 0 ⟺ k ≤ M−4、
  M = ⌊(a−1)/(v+1)⌋、すなわち v のゼロ前面は丁度 max(M−3, 0) レベル
  {0, …, M−4}**。⟸ は Z-ROW、境界 k = M−3 は崩壊恒等式 + 定理BFP。**K8325
  L1 播種則 (前面出現 ⟺ M ≥ 4 ⟺ a ≥ 4v+5) と L2 寿命則 (M は商構造で丁度
  v+1 年ごとに1増加・every-3/every-4 前進則) が系として全称統一される**。
  a=8..30 の全観測前面 (v=2..7) を完全レトロディクション (a=29: v=2 M=9 →
  6レベル・v=3 M=7 → {0,1,2,3}・v=4 M=5 → {0,1}・v=5,6 M=4 → {0}・v=7 M=3 →
  前面なし。a=30 も K8328 と完全一致)。L(31) 予測 (K8325 と一致): v=2 M=10 →
  7レベル {0..6} 前進・v=3 {0,1,2,3} 維持・v=4 M=6 → {0,1,2} 前進・v=5 M=5 →
  {0,1} 前進・v=6 {0} 維持・v=7 前面なし。グリッド対照 542,158 チェック 0 失敗
  (a=6..200 × v=2..50 × k ≤ min(60, a−4) + 境界 k=M−3、前面ゼロパターン
  499,016 + Z-ROW 34,118 + 崩壊 4,512 + 境界正値 4,512)。

  **追加の厳密結果 (bonus、同時証明)**: (Z-ROW 構造ゼロ補題) 全整数 m ∈ [4, M]
  で NumL_a(m, v) = 0 — N 系項 (t1..t4) は因子 j = m(v+1)、tv 系項 (t5, t6) は
  因子 i = mv を持ち消滅。(崩壊恒等式) d_{M−3}(4,v) = NumL_a(M+1, v) (厳密、
  二項和が Z-ROW で崩壊)。

  **独立交叉検証 (1820z fast lane 追加)**: 上記3定理が別ルートで再証明された —
  普遍窓分解 Num = R4·G1 − ΠA·W (G1 = 4S3 + 2(t−1)tS2 − (B−1)(B−2)(B−3)(A(2−t)+tu)、
  W = (t−1)(t−2)+2u)、G1 の u 線形性 (傾き −t(B−1)(B−2)(B−3))、Case I (u ≤ t−2)
  は ΠA = 0 で Num = R4·G1 かつ両端点が正 (G1(v) 3項正値形・G1(t−2) = t·H で
  H(4+s,2+w) の 25 係数全正)、Case II (u ≥ t−1) は Num = (A!/u!)·J、
  J = N·G1 − W·D の優越連鎖 (N ≥ A^{t−4}、S3 ≥ (625/4096)A⁴、W ≤ t²+A/2、
  D ≤ (A/4)^{t−1}、スカラー則 (625·4^{t−1}−512)A > 1024t² は A ≥ t(t−1) から
  成立)。SEED-T 側は F の (s,r) shift 展開 (s = a−6, r = 4v−a+4) 14 係数全正
  (定数 240) で F > 0 を場合分けなしで一括処理。**F の閉形式は 1815z の v-形式
  と係数まで完全一致** (独立導出の相互確認)。

  スコープ外: **k > M−3 の非消滅** (FRONT 則の完全化・d_k ≠ 0 for M−3 < k ≤
  a+1、単一交叉構造との接続)、L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ の全称証明、
  e(2) グリッチの鎖・対構造 (次の対 (60,61))、m(2) 停滞の8年周期の説明、
  v*(a) = v_A(a) の一般 a 証明、退化域成長の a−2 素因数分解則 (新点 =
  {(t,v) : tv = a−2, t ≥ 4, v ≥ 2}) の全称化 (→ K8334 で確定)、d_1 以降の前面深化の t ≥ 5 での
  構造 (→ K8333 STAIRCASE で確定)、t=3、行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、d=1/d ≥ 3 側、
  L(31) の完全分類 (→ K8335 EXITL33-P)。
evidence: |
  検証器 verify_seed_theorem.py (標準ライブラリのみ、fail-closed、@gate 構成、
  60.8秒): G1 恒等式 (構成子 vs 独立積形式、a=6..60 × v=2..40 厳密整数) 2,145 /
  G2 P4 ゼロ則 (a,v ≤ 100) 9,405 / G3 F 閉形式 == 積形式 (a,v ≤ 120) 13,685 /
  G4 F > 0 on 三角形 (稠密 a,v ≤ 300 + 疏 a ≤ 5000, v ≤ 6000) 77,716 / G5 Case A
  (F ≥ GA グリッド + GA 閉形式 32v(31v³−51v²+22v−3) + GA > 0 grid v ≤ 200,000 +
  h 単調性の厳密証明書 (h(2)=85・h'−v(93v−102) = 22 > 0・93·2−102 = 84 > 0) +
  h 単調 grid v ≤ 200,000) 449,992 / G6 Case B a ∈ {6,7} (閉形式 + 導関数分解
  証明書 (F' − 1152v(2v−1) = 384 resp. 1056 > 0) + F(6,2)=4,704・F(7,2)=9,864)
  20,001 / G7 Case B a ≥ 8 (F ≥ GB グリッド v ≥ (a−3)/2 + GB グループ形 == 閉形式
  a ≤ 5,000 + 多項式微分による GB'〜GB'''' 係数証明書 + GB(8)=28,416・GB'(8)=25,908・
  GB''(8)=16,988・GB'''(8)=7,200 + GB 増加 grid a ≤ 200,000) 277,392 / G8 定理文の
  構成子グリッド直接照合 2,145 / G9 Z-ROW (Num(m,v)=0 for m ∈ [4,M]、a ≤ 80 ×
  v ≤ 30) 2,929 / G10 崩壊恒等式 d_{M−3} = Num(M+1) (a ≤ 70 × v ≤ 25) 450 /
  **G11 定理BFP (1815z 追加)**: 消滅分類 (t5 = 0 ⟺ v ≤ M+r・t6 = 0 ⟺
  v ≤ M+r−1) + 5項恒等式 (Num(τ) = P·[4Q3' + 2(τ−1)τQ2' + τR3'((M−2)v+r)] −
  2t5 − t6 の構成子厳密照合) + 成分正値 (P, Q3', Q2', R3', (M−2)v+r) +
  オフセット優越 (P·Q3' > U5・P·Q2' > U6) + 境界正値 Num(M+1,v) > 0、
  a=6..120 × v=2..30 (M ≥ 4) 16,632 / **G12 定理FRONT-DEPTH end-to-end
  (1815z 追加)**: ゼロ窓 d_k(4,v) = 0 for k ≤ M−4 + 境界 d_{M−3}(4,v) =
  Num(M+1,v) > 0 + M ≤ 3 で d_0 = Num(4,v) > 0 (SEED)、a=6..80 × v=2..25
  (有限差分で d_k を直接計算) 4,729。
  **計 877,221 チェック・0 失敗・ALL GATES PASS**。
  FRONT グリッド explore_front_law.py: 542,158 チェック 0 失敗 (23.8秒、積形式 ==
  構成子のスポット照合 t=4,7,11 付き)。半直線符号判定は単変量多項式の支配境界と
  単調性連鎖 (浮動小数点なし)。出版値との独立照合: d_0(4,7) at a=29 =
  184,150,121,038,718,278,032,024,403,968,000,000 (K8327 出版値と完全一致)・
  a=60 の d_0 等号集合 {2..13} (K8325 掃引と完全一致)・v=2 播種 a=13 (K8319)・
  v=6 播種 a=29 (K8327)・v=7 播種予測 a=33 (K8325/K8328) すべて定理どおり・
  L(30) の全前面 (K8328) は M = ⌊29/(v+1)⌋ と完全一致。check.py / build.py は
  未実行 (PC 到達不可)。
  **1820z 独立交叉検証 (verify_front_xcheck_degen.py、X-gates 823,129 チェック・
  0 失敗・ALL PASS)**: X1 構成子 vs 6項積形式 (独立評価系) 4,165 / X2 F 閉形式
  (x-形式、1815z v-形式と係数一致) 2,560 / X3 F (s,r) shift 展開 14 係数全正
  (ハードコード照合・多項式恒等式で検証、sympy 不使用) 1,832 / X4 P4 ゼロ則
  9,555 / X5 SEED-T end-to-end 3,650 / X6 Z-ROW 6項個別消滅 + mv ≤ a−1−m 補題
  1,252 / X7a 普遍窓分解恒等式 1,596 / X7b G1 u 線形性 32,946 / X7c G1(v) 3項
  恒等式・G1(t−2) = t·H・H 25 係数全正・Case I G1 > 0 センサス 192,985 /
  X7d Case II 恒等式 Num = (A!/u!)·J 9,064 / X7e Case II 優越連鎖全ステップ +
  境界正値センサス 558,589 / X8 BFP end-to-end 1,624 / X9 FRONT-DEPTH 差分表
  end-to-end + Newton 形 (次数 a+1 まで) 3,311。
---

# K8331: CAPS m=4 行 定理SEED-T + 定理BFP → 定理FRONT-DEPTH — K8325 L1・L2 の全称統一

**定理SEED-T (全称)**: 全 v ≥ 2・a ≥ 6 で NumL_a(4,v) = 0 ⟺ a ≥ 4v+5。K8325 が掃引 a=6..60 で観測した L1 播種開始則 seed(v) = 4v+5 が全 a で定理になった。**播種の構造的理由は初等的**: t=4 では N = 4v+4 なので積 Π_{j=4}^{a−1}(N−j) は j = 4v+4 が範囲 [4, a−1] に入る瞬間 (a = 4v+5) に消滅因子を得る — v の播種が4年ごとに1個ずつ成長する観測はこの因子構造の直接の帰結で、**各年の d_0 等号集合が全 a で {2..⌊(a−5)/4⌋} と完全予測可能** (位相検証器 G3 はもう有限掃引に頼らず定理を引用できる)。

**定理BFP (境界正値・全称、1815z 追加)**: 全 v ≥ 2・a ≥ 6 で M := ⌊(a−1)/(v+1)⌋ ≥ 4 のとき NumL_a(M+1,v) > 0。パラメータ化 a−1 = M(v+1)+r (r ∈ [0,v])・τ = M+1 で、(B1) 全成分正 (P の最小因子 v+1−r ≥ 1)、(B2) 消滅分類 t5 = 0 ⟺ v ≤ M+r・t6 = 0 ⟺ v ≤ M+r−1 の3サブケース、(B3) 5項恒等式 Num(τ) = P·[4Q3' + 2(τ−1)τQ2' + τR3'((M−2)v+r)] − 2t5 − t6 (t3・t4 が t=τ で共通因数 R3'·P を持って合流するのが鍵)、(B4) サブケースA は即正、(B5) サブケースB・C はオフセット多重集合の position-wise 優越 (counting 論法) で P·Q3' > U5・P·Q2' > U6 → 支配。

**定理FRONT-DEPTH (全称)**: d_k(4,v) = 0 ⟺ k ≤ M−4 — **v のゼロ前面は丁度 {0..M−4} が定理として確定** (⟸: Z-ROW、境界: 崩壊恒等式 + BFP)。**K8325 L1 播種則と L2 寿命則はこの定理の系** (前面出現 ⟺ M ≥ 4 ⟺ a ≥ 4v+5、M は商構造で v+1 年ごとに1増加)。a=8..30 の全観測前面を完全レトロディクション、L(31) では v=2 が7レベル {0..6} に、v=4 が {0,1,2} に、v=5 が {0,1} に前進すると予測 (K8325 予測と一致)。残る開放部分は k > M−3 の非消滅のみ (グリッド 542,158 チェック 0 失敗、全称証明は未着手)。

検証器 877,221 チェック・ALL GATES PASS (G11 境界構造 16,632 + G12 end-to-end 4,729 を含む)。d_0(4,7) at a=29 は K8327 出版値と完全一致、a=60 の等号集合 {2..13} は K8325 掃引と完全一致 (独立再現)。

**独立交叉検証 (1820z fast lane)**: 別ルート (G1 の u 線形性 + 端点 shift-positivity (F: (s,r) 展開 14係数正・H: (s,w) 展開 25係数正) + Case II 優越連鎖 (625/1024 則)) による再証明。verify_front_xcheck_degen.py X-gates 823,129 チェック 0 失敗 ALL PASS。**F の閉形式が両導出で係数まで完全一致** — SEED-T・BFP・FRONT-DEPTH は2つの独立ルートで二重検証された。

次標的: k > M−3 の非消滅 (FRONT 則の完全化・単一交叉構造との接続)、L3 停滞則 m(2)(a) = a−5−⌊(a−22)/8⌋ の全称証明、e(2) グリッチの鎖・対構造 (次の対 (60,61))、v*(a) = v_A(a) の一般 a 証明、退化域成長の a−2 素因数分解則の全称化 (→ K8334 で確定)、L(31) 完全分類 (定理FRONT-DEPTH予測の判定)。
