# 2026-12-15 高速レーン(s0) 0300z セッション: K2366次課題(a)決着（K2369・定理MIR-THIGH・MIRTHIGH_OK checks=52522 failures=0・3回byte-identical・~0.4s・float不使用）: mirror帯上端T₊=(S−P)/2の全称閉形式・binderはq1+conv_{n−2}（座標(2,−(c+1))がn非依存）・n=1はP=0の2点タイ½・3族すべての帯が両端点とも閉形式で完結

## 背景

K2366 で metallic 3族（前向き・後退・mirror）の帯分類が完了したが、
mirror の上端 T₊ だけが实例ごとの走査 computed だった。K2367 kit の
expected_metallic.json の44 mirror行の amax_hi には顕著なパターンが
あった: **n ≥ 3 すべてで amax = (2, −(c+1))**（c = 2 → −3、
c = 12 → −13、n によらず一定）、n = 1 のみ (2,−(c+1)) と (2,−c)
の2点。このパターンの説明と全称証明が本セッションの課題。

## 成果1（MIR-THIGH・手証明）

S := |conv_{n−2}|²、P := conv_{n−2}·conv_{n−1}（conv_{−1} := (0,1)
と拡張）とおくと:

- **任意 c ≥ 1・奇数 n ≥ 1 で T₊ = (S−P)/2**。
- binder は P > 0（n ≥ 3）なら一意 **q1 + conv_{n−2}**
  （= 2conv_n − (c+1)conv_{n−1}・ミラー座標 (2,−(c+1))）。
  p* − q1 = conv_{n−2}、p* − q2 = conv_{n−2} − conv_{n−1} で
  A_{p*} = S − P。**b 座標 −(c+1) の n 非依存性**がデータの
  パターンの正体。
- n = 1: P = conv_0·conv_{−1} = 0 なので行 x = 1 の argmin は
  対 {−(c+1), −c}（差分 2(tau − c·d2) = 2P = 0 のタイ）。
  binder は q1, q2 の垂直単位隣接点、T₊ = ½。K2368 UNIT-BAND
  と完全整合。**タイ ⟺ P = 0 ⟺ n = 1** で、n ≥ 3 の一意性も
  P > 0 から同じ機構。

手証明の骨子（kit がすべての实例レベル事実を機械検証）:

- (L1) S·d2 − P² = 1（連続収束分数の Lagrange）⟹
  A* = 1/d2 − d2ρ(1−ρ)、ρ = P/d2。
- (L2) A(x,b) = x²/d2 − d2/4 + d2(x·tau/d2 + b + ½)²、
  tau/d2 = c + ρ。行ごとの b 最小化が dist(xρ+½, Z) の
  ディオファントス問題に帰着。
- (L3) 行 x = 1: b 差分の符号（P ≥ 0、P − d2 < 0、P + d2 > 0）
  で argmin 一意 b = −(c+1)。
- (L4) 行 x ≥ 2・c ≥ 2: ρ ∈ (0, ½)（収束分数の成分別正値性）の
  下で二分法: 場合A（xρ(1−ρ) ≥ ¼）は φ₊ 下界で gap ≥ x(x−1)/d2、
  場合B（xρ(1−ρ) < ¼ ⟹ frac(xρ) = xρ）は ε = ½ − xρ が効いて
  **gap ≥ x(x−1)S**。両方 x ≥ 2 で狭義。c = 12, n = 3 では
  場合B は x = 2, 3 のみ（x₁ = 4）で、危険行が少ない理由も
  定量的に説明。
- (L5) c = 1・n ≥ 3 は K2366 golden relabel で fwd(n−1) 帯に
  帰着し、fwd の閉形式上端 (T2′−tau′)/2 は T2′ = S・tau′ = P
  ゆえ**同一の式**。n = 1 は ρ = 0 で L3/L4 がそのまま適用。

## 成果2（系・全称化）

- **COR-NONEMPTY**: mirror 帯は全 c ≥ 1・奇数 n ≥ 3 で非空。
  幅 = (2S + (c−1)(c·d2+2P))/2 > 0（各項正）。K2366 の实例ごと
  機械検証（4d2(T2−tau)+4 > d2²）が両端点閉形式の系として全称化。
  c = 1 では幅 = S は fwd 幅 T2 と一致（relabel 整合）。
- **COR-LAM0**: λ₀ < T₊ が AM-GM（P(d2−P) ≤ d2²/4）で一行証明。
  λ₀-witness ⟺ margin′ > 0 はそのまま、幾何的読みが完成。
- これで **3族すべての帯が両端点とも閉形式**（前向き: K2366、
  後退: 空・K2366、mirror: K2366 下端 + K2369 上端）。
  任意の metallic 収束分数ペアの witness λ 許容範囲が O(1) で
  読める。11×11 長期レーンのペア枝刈り（K2367/K2368 の F(a,b)
  証明書）の metallic 側が完全閉形式化。

## 成果3（kit・独立検証）

- kit: research/experiments/metallic-mirror-thigh-closedform-0300z-20261215/
  （README.md、MANIFEST-sha256、scripts/mir_thigh_closedform.py、
  data/{expected,bandlog}-mir-44.json、output/run{1,2,3}.{log,err}、
  output/mir-thigh-log.json）。
- MIRTHIGH_OK checks=52522 failures=0、3回実行 byte-identical
  （log・JSON の sha256 一致・stderr 空）、~0.4s/run、float 不使用。
- part E: K2366 方式の走査 engine を移植し c ∈ 1..12 × 奇数
  n ∈ 1..11 の72实例で t_high = (S−P)/2・amax 予測集合を完全再現。
- part F: 出版44行（K2367 expected_metallic.json・K2366
  band-log.json、data/ に verbatim 同梱・両ファイルの相互一致も
  検証）の t_high・t_low・amax_hi・nonempty・lam0_in・margin が
  閉形式・幅公式・margin 則と全行一致。
- part C/D: 行 x = 1 の広窓 argmin 72实例、行 x = 2..64+ の精确な
  行最小値と場合A/B分類・certified bound（gap ≥ x(x−1)/d2 または
  x(x−1)S）を全行検証。c = 1, n = 1 の min_gap = 2 は bound
  x(x−1)S = 2 でちょうど tight（kit の certified bound が
  達成されている実例）。
- 開発中バグなし。幅公式のローカル事前検証でテストコード側の
  括弧ミス（[S + (c−1)(cd2+2P)]/2 とすべき所を [2S+…] の分子
  括弧を落とした）を kit 作成前に発見・修正。c = 12, n = 5 の
  t_high = −34251599/2 は手計算でも確認（前セッション要約の
  「−34251599」は正しく、S−P = 3090529 − 37342128 = −34251599）。

## 残務・次への接続

- K2369 次課題 (a): unimodular 極小ペア基底への一般化（L4 の
  場合A/B二分の頑健性）。
- K2368 (a) の前向き側 blocker 両側挟み、(b) in-game 枝刈り実効
  測定、(c) 原点 E-論法の一般化は継続。
- KNOWLEDGE.md（ローカル）に前セッション（K2368 出版）と本
  セッションの記録を追記。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・開示）。
  パソコン到達不可（scheduled task 実行）。

## 成果2（同一セッション追記）: K2371 UNIMOD-THIGH 一般化定理

K2369 次課題 (a) を同一セッション内で決着。K2369 の証明が
連続性と det = ±1 しか使わないことに着目し、**任意の向き付き
基底ペア {q1, q2}（det(q1, q2) = −1）**への一般化を手証明。

- **定理 UNIMOD-THIGH**: (q1, d) 基底で c = ⌊τ/d²⌋・ρ = τ/d² − c・
  w = q1 − c·d・S = |w|²・P = w·d とおくと、**f の B > 0 側
  格子全体最小値は (S−P)/2、binder は 2q1 − c·d（座標 (2, −c)、
  ρ > 0 で一意・ρ = 0 で2点タイ）**。任意の定義域 D で
  T₊(D) = (S−P)/2 ⟺ binder ∈ D——定義域非依存の O(1) 証明書。
  m-反射より B < 0 側格子最大値は (P−S)/2。
- **核となる新発見（K2369 L4 の撤廃）**: Diff 恒等式
  Diff = x(xρ(1−ρ) − f(1−f)) = (x−1)(f − m/(x−1))² +
  m·x·(x−1−m)/(x−1) ≥ 0（u = xρ = m+f）が**全 ρ ∈ [0,1) で
  場合分けなしに非負**。行 x ≥ 2 の行最小値は精確な恒等式
  rowmin − xA* = x(x−1)/d2 + d2·Diff/x を満たし、すべての
  x ≥ 2 で厳密に正。K2369 の場合A/B二分と ρ ≤ ½ 補題は不要。
- **統一包含**: K2366 BAND-FWD 上端（c = 0特殊情况・binder (2,0)）、
  K2369 MIR-THIGH（c = C−1・w = conv_{n−2}・golden c = 1 は
  relabel なし直接）、K2368 UNIT-BAND の det = −1 部分
  （T₊ = ½・垂直 binder 2点タイ）がすべて一般定理の特殊情况。
  出版 mirror 44 行・fwd 68 行を一般定理経由で完全再現。
- **スコープ境界**: 非 basis ペア（det ∉ {±1}）では (A, B) が
  index |det| 部分格子上のみを動き本手法が破綻——K2366 次課題
  (b)（連続でない収束分数ペア）が難しい理由の機構解明。
- kit: research/experiments/unimod-thigh-general-0330z-20261215/
  （618 実例 = metallic 3族 156 + 単位基底 11 + 傾斜 11 +
  高ρ 40 + seeded ランダム 400）。
  UNIMODTHIGH_OK checks=563418 failures=0、3回 byte-identical、
  ~1.4s/run、float 不使用。開発中バグ1件（part E の ρ = 0 タイ時
  の反射 binder 除外漏れ）を初回成功実行前に発見・修正。
- K2366・K2369 item に K2371 マーカー追記。
- 残務: K2371 次課題 (a) 非 basis 部分格子問題（K2366 (b) 本体）、
  (b) 単位ペア一般で T₊ = ½ が成り立つ機構、(c) K2368 (b) への
  O(1) 証明書併用。エピステミック状態は不変（11×11 UNKNOWN・
  verdicts 不消費・check.py/build.py 未実行・開示どおり）。
- **番号衝突と訂正（開示）**: 本成果は最初 K2370 として出版
  （a446f227）したが、並走の長期レーン 0238z セッションが同名
  番号 K2370（ingame-blocker-pruning・9aead402）を先に出版して
  いたため K2371 に改名・旧 item ファイルを削除して訂正コミット。
  変更は番号参照のみ（計算・出力・run log は byte-identical・
  改名後に3回再実行で確認）。教訓: path 指定 list_commits は
  完全一致しか見ないため、K 番号の空き確認は knowledge/items に
  touch した最近のコミットのファイル一覧で行う必要がある。

## 成果3（同一セッション追記）: K2372 PRIM-THIGH 原始ペア一般化

K2371 次課題 (a)(b) を同一セッション内で決着。K2371 出版直後の
再検討で、格子問題の並進不変性（p ↦ u = p−q1 で A = u·(u−d)・
B = v·u は q1 非依存）と正規直交解 u₁（v·u₁ = 1・0 ≤ u₁·d < d²）
に気づき、**(u₁, d) は原始 d に対して常に向き付き基底**である
ことから、K2371 の basis 条件が格子値には不要だと判明。

- **定理 PRIM-THIGH**: g = 1 の任意ペアで
  **T₊^lat = (1/d² − d²ρ(1−ρ))/2**（ρ = σ₁/d²・σ₁ = u₁·d）、
  binder = q1 + u₁（一意・ρ = 0 は2点タイ）、T₋^lat = −T₊^lat、
  定義域非依存 O(1) 証明書、**値は d のみで決まる**（ペアの det
  は格子値に無関係・335グループで確認）。
- **系 TIE-ONLY-UNIT**: 2点タイ ⟺ d² = 1（ρ = 0 ⟺ u₁ ∥ v
  ⟺ t·d² = 1）。**系 UNIT-RECOVER**: 全単位ペアで T₊ = ½
  （K2368 UNIT-BAND の機構: d² = 1 がモジュラー参数を消す）。
- **K2371 の「スコープ境界」主張は格子レベルで撤回**（非 basis
  でも (u₁,d) 基底で同じ閉形式。残るのは D の行分解のみ）。
  出版 mirror 44 行・fwd 68 行を d だけからの新経路で全行再現
  （mirror で u₁ = conv_{n−2}・fwd で u₁ = t1）。
- kit: research/experiments/prim-thigh-general-0330z-20261215/
  （507ペア = rnd 300 + basis 100 + 単位 22 + 非basis 31 +
  metallic 54。brute box 272实例が min/max・第二最小/最大まで
  完全独立検証）。PRIMTHIGH_OK checks=330354 failures=0・
  3回 byte-identical・~1.2s/run・float 不使用。開発中バグ2件を
  開示（反射 binder の座標混起で kit 自身の brute が検出・
  u₁ 探索の brute force を拡張ユークリッド互除法へ修正）。
- 残務: g ≥ 2 の格子閉形式（行 t ∈ gZ・間隔 d/g・Z/g 間隔の
  ディオファントス構造）、非 basis 定義域ブックキーピング、
  IGPRUNE pruner への O(1) binder 証明書組み込み。
  エピステミック状態は不変（11×11 UNKNOWN・verdicts 不消費・
  check.py/build.py 未実行・開示どおり）。

## 成果4（同一セッション追記）: K2373 GEN-THIGH 任意g統一閉形式

K2372 次課題 (a)（g ≥ 2 の格子閉形式）を同一セッション内で決着。
行分解を d' = d/g（原始）基準でやり直すと、K2372(a) が懸念した
Kronecker 型ディオファントス構造は不要で、**単一の統一閉形式が
全 g ≥ 1 で成立**。

- **定理 GEN-THIGH**: 任意ペア {q1, q1+d}（d ≠ 0・g = gcd(d)）
  で **T₊^lat = [1/d'² − d²/4 + d'²·dist(ρ'−g/2, Z)²]/(2g)**
  （d' = d/g・w は v'·w = 1 の解・σ₁ = w·d' mod d'²・ρ' = σ₁/d'²）、
  binder = q1 + w + s₁·d'・T₋^lat = −T₊^lat・定義域非依存 O(1)
  証明書・値は d のみで決まる。g = 1 で K2372 の公式に逐語一致。
- **行 t' ≥ 2 の厳密敗北（g ≥ 2）**: A_min(t') − t'·A_min(1) ≥
  d'²(3t'−4)/4 > 0。δ(t')² ≥ 0 と t'δ₁² ≤ t'/4 だけで
  (t'−1)d²/4 項が支配し、ディオファントス揺らぎは効かない。
  「s = 1 は常に勝つ」。
- **系 TIE-CLASS-ALLG**: 2点タイ ⟺ (g 奇数 ∧ d'² = 1) ∨
  (g 偶数 ∧ d'² = 2)。g 偶数側は直交分解 2w = d' + (2/d'²)v' が
  d'² | 2 を強制。g = 1 で TIE-ONLY-UNIT を回収。
- **系 BAND-EMPTY-G2**: g ≥ 2 では T₊^lat ≤ 0（等号は
  d ∈ {±(2,0),±(0,2)} のみ）で格子帯は空。定義域帯は上位集合
  なので K2368 midrow killer は定義域レベルの正しい道具のまま。
- kit: research/experiments/gen-thigh-allg-0330z-20261215/
  （308ペア = rnd 150 + edge 26 + unitg 16 + diag 16 + g1 100・
  census 168 d・brute box 208ペア 73601点 skip 0）。
  GENTHIGH_OK checks=148416 failures=0・3回 byte-identical・
  ~0.35s/run・float 不使用。開発中バグ1件を開示（ラベル交換
  binder 検証の座標フレーム混在——全ペアで fail し検出・修正。
  誤 PASS なし）。throwaway 大窓独立検査（R ≤ 40・9实例・
  タイ全族含む）も全一致。
- **これで全ペア（g 任意）の格子帯端点・binder・タイ分類が
  d だけの O(1) 計算で閉じた**。K2371/K2372/K2369/K2366/
  K2368 単位部はすべて統一公式の特殊ケース。
  残務: (a) 定義域ブックキーピング全 g 実装、(b) IGPRUNE
  pruner 統合と reject 率測定、(c) r 人・d 次元版への移植。
  エピステミック状態は不変（11×11 UNKNOWN・verdicts 不消費・
  check.py/build.py 未実行・開示どおり）。

## 成果5（同一セッション追記）: K2374 LATTICE-2TIE-CLASSIFICATION

K2372/K2373の閉形式を合成し、**非制限格子（Z²全体・定義域制限
なし）でのexact 2-tieの完全分類**を導出。THIGH系列の格子レベル
での完結。

- **TRICHOTOMY**: T₊^lat > 0 ⟺ d ∈ {±(1,0),(0,±1)}（値½）・
  T₊^lat = 0 ⟺ d ∈ {(±1,±1)} ∪ {±(2,0),(0,±2)}・
  T₊^lat < 0（その他全部）。g=1側は T₊ = (1−σ₁(d²−σ₁))/(2d²) の
  因数分解（σ₁=0⟺d²=1 は K2372 TIE-ONLY-UNIT・積=1⟺σ₁=1∧d²=2・
  それ以外積≥2）。g≥2側は K2373 BAND-EMPTY-G2。
- **LATTICE-2TIE-CLASS**: exact 2-tie が存在 ⟺ d が軸単位ベクトル
  （許容帯 (−½,½)）。T₊ < 0 なら全λで円の内部に格子点（binder/
  反射binderがO(1) violator・witness円は1つも存在しない）。
  T₊ = 0 の対角は λ=0 で4点タイ・軸2倍は midrow killer が
  全λで内部（K2368 洞察の境界ケース）。
- **TIEDIR(Z²) = TIEDIR2(Z²) = 4軸方向**。H1の対角・H2の(1,2)・
  metallic族の同着はすべて本質的に定義域現象（定義域が
  binder/midrow/反射の違反点を除外してはじめて成立）。
  K2362のRAT-HS系列と接続し Z² は最小元。
- **COR-BOARD-220**: 11×11盤面のPOSクラス220が盤面グラフの軸
  隣接ペアと集合完全一致（K2367 B1の盤面非空帯220の正体・
  盤面カウント POS 220/ZERO 398/NEG 6642・g≥2 2768・g=1 4492 は
  K2367 B1出版値と一致）。
- kit: research/experiments/lattice2tie-classification-0330z-20261215/
  （census 288 d・admissibility brute 32ペア×13λ・盤面7260ペア）。
  LATTICE2TIE_OK checks=2513 failures=0・3回 byte-identical・
  ~1.4s/run・float 不使用。開発中の期待バグ2件を開示
  （①g=2軸2倍のλ=0は4点タイと期待したが midrow killer が全λで
  円の内部——kit自身のbruteが検出・midrow事実を明示assertへ修正、
  ②盤面カウントのd非正規化796→398。誤 PASS なし）。
- 残務: (a) 定義域側の一般理論（binder/midrow/反射除外時の帯端点
  O(1)計算・K2373(a)と統合）、(b) TIEDIR(D)の一般則
  （Z²=下端とRAT-HS有限性=上端の間）、(c) Z^nへの拡張。
  エピステミック状態は不変（11×11 UNKNOWN・verdicts 不消費・
  check.py/build.py 未実行・開示どおり）。

## 成果6（同一セッション追記）: K2375 ZN-2TIE + LAT-BAND-CRITERION

K2374次課題(c)の次元側を決着。非制限格子の2-tie分類を**任意次元
n≥1**へ拡張し、過程で一般ランク2格子の帯判定閉形式を得た。

- **ROW-IDENTITY**: 一般ランク2格子 L = Zd + Zu（d原始）で
  A(tu+kd) = d²(k+tρ−½)² + t²h² − d²/4（ρ=(u·d)/d²・
  h²=|u|²−(u·d)²/d²）。k平方完成はu代表取り替え不変・
  ambient次元非依存（Z²・Z³で機械検証）。
- **F-SYMMETRY**: dist(x±½, Z) = ½ − dist(x, Z) ⟹ M(−t)=M(t)・
  帯は対称 T₋=−T₊。
- **LAT-BAND-CRITERION**: L上の帯は**非空 ⟺ ∀t≥1（t²h²≤d²/4）:
  d²(½−dist(tρ,Z))² + t²h² > d²/4**（有限判定）。T₊は独立brute
  （行列式整除で格子所属判定・row機構不使用）と完全一致。
- **COR-THALES-ONLY**: ランク2格子ではwitnessが存在すれば
  Thales円が常にwitness（帯の0対称性から）。非Thales witnessは
  決して必要ない。
- **ZN-2TIE（主定理・任意n≥1）**: **exact 2-tie ⟺ d²=1**。
  (⟸) Thales・マージン½。(⟹) 明示O(1)証明書: g≥2はmidrow
  killer（φ_w=A<0 for all w）。g=1・d²≥2は任意のd_i≠0に対し
  L=Zd+Ze_i（e_i∦d）の行±1最小点 p±=q1±e_i+k*±d が
  A=1−|d_i|≤0・ペア外で、**和恒等式 φ_w(p₊)+φ_w(p₋)=2(1−a)≤0
  が全w⊥dを一括処理**（p₊+p₋−2q1−d ∥ d）。a=1（符号ベクトル）
  は両方追加タイ・a≥2は厳格violator。**TIEDIR(Z^n)=2n軸方向**。
- **SHORTEST-CONVERSE-FALSE**: 「d最短⟹帯非空」の逆は偽。
  反例 L=Z(2,0)+Z(0,1)・対{0,(2,0)}: 帯(−¼,¼)非空なのに
  (0,1)の方が短い。直交族 Z(D,0)+Z(0,h) は常に非空
  （T₊=h/(2D)）。同じ対はZ²ではmidrow (1,0)に殺される:
  **部分格子への移行が2-tieを創出**（K2374定義域現象の格子版）。
- **crosswalk**: 原始d∈Z²でcriterion T₊=K2372閉形式と完全一致・
  n=2 censusesがK2374 TRICHOTOMYを第三経路で再現・
  Z² box-bruteで帯非空⟺d²=1。
- kit: research/experiments/zn2tie-lattice-general-0330z-20261215/
  （ZN2TIE_OK checks=612448 failures=0・3回byte-identical・
  ~6.2s/run・float不使用）。開発中バグ2件を開示（①extgcd負入力
  でg=−1→符号正規化、②並進スポットチェックの座標フレーム混在。
  ともにkit自身のassertが検出・誤PASSなし）。
- 残務: (a) 定義域D⊂Z^nの帯端点O(1)計算へのp±証明書統合、
  (b) r人対戦版の格子レベル分類、(c) 部分格子の同着方向論
  （TIEDIR(L)一般則）。エピステミック状態は不変。

## 成果7（同一セッション追記）: K2376 R-TIE-Z2/R-TIE-Z3 + PARITY-BOUND

K2375次課題(b)のr側をZ²・Z³で決着。2-tie分類（K2374/K2375）を
任意rへ拡張し、次元非依存のPARITY-BOUNDを獲得。

- **CHORD-MIDPOINT/PARITY-BOUND**: 球上の格子点p,qの弦中点は
  |m−c|² = R² − |p−q|²/4 < R²（常に内部）⟹ 同パリティペアは
  空球を殺す ⟹ **空球の境界点は互いに異なるパリティ・r ≤ 2^n**。
  等号は軸k超立方体（2^k点・n≤4で検証）。
- **R-TIE-Z2**: **Z²の達成可能rはちょうど{2, 4}**。r=2は軸隣接
  ペアのみ——**K2374主定理の第三の独立証明**（被覆半径: 空円は
  R ≤ √2/2・任意3境界点の2乗距離は{1,2}で単位正方形の3頂点に
  強制・16組の完全列挙で確認）。r=4は単位正方形の4頂点
  （COR-KYOEN: 共円ゲームの名の由来の配置がタイト4点円として
  唯一）。r=3・r≥5は不可能。対角ペアは中心(t,1−t)でt≠½なら
  正方形の隅が厳格内部。
- **R-TIE-Z3**: **Z³の達成可能rはちょうど{2, 4, 8}**。r=4は軸平面
  単位正方形（0を頂点に持つ12個）・r=8は単位立方体（0を頂点に
  持つ8個全部・rank-3共球集合・正方形族の立方体位置・{1,2,3}型
  立方体三角形族（空区間が立方体位置の1点）の3経路から到達）。
  r∈{3,5,6,7}は不可能（3境界点の2乗辺長は{1,1,2}か{1,2,3}のみ・
  他はパリティ/内積整合性/弦中点で排除・完全列挙で確認）。
- kit: research/experiments/rtie-classification-0330z-20261215/
  （RTIE_OK checks=1672 failures=0・3回byte-identical・~2.5s/run・
  float不使用）。開発中バグ2件を開示（①r=8 witnessの期待が
  正立方体のみだった→0を頂点に持つ8個が正しい、②三角形補題の
  網羅数閾値50→真値16。ともに誤PASSなし）。
- 残務: (a) 一般n予想r∈{2}∪{2^k}の証明（Z⁴完全列挙が最初の
  テスト）、(b) 有界定義域でのr-tie（盤面が単位正方形・軸ペア
  以外に何を許すか・K2374(a)と統合）、(c) r人対戦のゲーム理論側
  （exact r-tieの最適性証明書としての十分条件）。
  エピステミック状態は不変。

## 成果8（同一セッション追記）: K2377 R-TIE-ZN-ALLN

K2376(a)の一般n予想を、Z⁴列挙どころか全n≥1で一括決着。
Voronoi立方体の座標分解による数行の初等証明で、K2376の
Z²/Z³完全列挙をn=2,3の特殊ケースとして包含。

- **CELL-NEC**: 空球で0が境界 ⟹ 全座標|c_j|≤½
  （|c_j|>½なら±e_jが厳格内部）。
- **DECOMP（核心）**: |c_j|≤½なら
  |p−c|²−|c|²=Σ_j(p_j²−2p_jc_j)≥0で、各項の等号は
  p_j=0（|c_j|<½）またはp_j∈{0,ε_j}（c_j=ε_j/2）のみ。
  よって球は常に空でon集合は軸単位k超立方体の頂点集合
  （S={j: |c_j|=½}・r=2^|S|）。
- **R-TIE-ZN-ALLN（主定理・全n≥1）**: 達成可能r（r≥2）は
  **ちょうど{2^k: 1≤k≤n}**・on集合は軸単位k超立方体のみ
  （並進を除き一意）・中心族はVoronoi立方体の(n−k)面の
  相対内部。**K2376(a)予想の全n決着（Z⁴はr∈{2,4,8,16}）**。
- **COR-2TIE-FOURTH**: r=2ケース=exact 2-tie⟺軸単位ペア
  ——**K2374/K2375主定理の第四の独立証明**（TIEDIR(Z^n)=2n
  も従う）。**COR-PARITY-EQ**: r=2^n⟺単位n立方体
  （PARITY-BOUND等号ケース特徴付け完了）。**COR-THALES-MIN**:
  R²=k/4+Σ_free c_j²で外接球（自由座標0）が最小witness
  （K2374許容帯(−½,½)=自由座標範囲・K2375 COR-THALES-ONLY
  と完全整合）。備考: on集合の層=Voronoi面格子と双対・
  一般格子ではDelaunay胞頂点集合（K2375部分格子でr∈{2,4}再現）。
- kit: research/experiments/zn-rtie-alln-0335z-20261215/
  （ZNRTIE_OK checks=18884 failures=0・3回byte-identical・
  ~4.5s・float不使用。n≤4全7^n中心sweep・n=5層代表+census
  （r=2^k→C(n,k)2^k個・n=3で12正方形/8立方体=K2376完全一致）・
  n≤6 witness・K2374帯crosswalk・Fraction直接交差検証）。
  開発中バグ1件開示（集計パッチがsweep次元引数を破壊→
  zero-on assertが即検出→カウンタ分離で修正・誤PASSなし）。
- 残務: (a) 定義域D側への入力（on集合=単位立方体確定で
  定義域タイの候補構造が「D∩単位立方体」に帰着）、
  (b) 一般格子LのDelaunay胞頂点数としてのr分類、
  (c) r人対戦のゲーム理論側（K2376(c)）。
  エピステミック状態は不変。
