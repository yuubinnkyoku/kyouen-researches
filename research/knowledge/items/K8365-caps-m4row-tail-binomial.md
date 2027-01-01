---
id: K8365
title: "CAPS クロス除数問題 m=4 行: 尾序列二項変換正規化 — Lemma TAIL-BINOMIAL (beyond 領域全エントリが尾序列 s_u = NumL_a(M+1+u,v) の二項変換 D(p,n) = Σ(−1)^{n−u}C(p+n,p+u)s_u に帰着・Pascal 漸化式・母関数 (1+x)^{−p−1}S(x/(1+x))) + Lemma ROW-LEIBNIZ (正重み (M+1)!/j!·C(t₀,M+1−j) による g 割合差分展開・ROW0-NEWTON と STAIRCASE-EXT を角の場合として統一) + Theorem ROW-0-DOMINANCE (全行全 beyond エントリが行 0 のエントリの非負係数線形結合・行 0 の正値性が全行に伝播・n*(p) ≥ n*(M+1)) + Corollary COL1-AFFINE (第 1 beyond 列は p のアフィン関数で全行正 ⟺ g(M+2) > g(M+1) の単一不等式) + Lemma TAIL-5TERM (5項恒等式の一般 u 拡張と t5/t6 消滅フロント) — C2 の全行問題が行 0 の Newton 係数符号に帰着し、予想 G-STEP (g(M+2) > g(M+1)) が残る"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem, tail-sequence, binomial-transform, divided-differences, leibniz-rule, newton-expansion, row0-dominance, positive-kernel, antidiagonal, col1-affine, five-term-identity, conjecture-gstep, c2-reduction, front-law-completion]
relations:
  - extends K8358
  - extends K8363
  - related K8331
  - related K8333
  - related K8359
  - related K8360
  - related K8361
  - related K8362
  - related K8364
artifacts:
  - research/experiments/caps-m4row-tail-binomial-20261231/README.md
  - research/experiments/caps-m4row-tail-binomial-20261231/scripts/verify_tail_binomial.py
  - research/experiments/caps-m4row-tail-binomial-20261231/output/tail_binomial_verification.json
  - research/experiments/caps-m4row-tail-binomial-20261231/MANIFEST.sha256
scope: |
  4つの全称補題・定理と 1つの予想を含む (等級を混同しない)。量化域は
  全 v ≥ 2・全 a ≥ 6。記号は K8331 系譜 (NumL_a・M = ⌊(a−1)/(v+1)⌋・
  d_k(t,v) = Δ^k_t NumL_a(t,v))・g := NumL_a(t,v)/t^{(M+1)} (K8358
  EXT-ZROW により多項式)・s_u := NumL_a(M+1+u, v)。

  **(1) Lemma TAIL-BINOMIAL (全称・手証明)**: p := M+1−t₀ ∈ [0, M+1]・
  n := t₀+k−(M+1) と座標変換すると (n = 0 は反対角線・n ≥ 1 は beyond)、
  EXT-ZROW のゼロ窓 [0,M] のため差分の二項和で窓内節点がすべて消え、
  **D(p,n) := d_{p+n}(M+1−p, v) = Σ_{u=0}^{n} (−1)^{n−u} C(p+n, p+u) s_u**。
  (i) Pascal 漸化式 D(p,n) = D(p−1,n) − D(p,n−1)・境界 D(p,0) = s₀
  (= Num(M+1) > 0・K8362 BFP-ALL)・D(0,n) = Δⁿs₀。
  (ii) 母関数 Σ_n D(p,n)xⁿ = (1+x)^{−p−1} S(x/(1+x)) (S(y) = Σ_u s_u y^u)。
  **C2 (i)–(iii) の全行分 (K8359 予想) が単一整数序列 s の性質に帰着する。**

  **(2) Lemma ROW-LEIBNIZ (全称・手証明)**: 積の割合差分に対する Leibniz 則
  (fg)[x₀..x_k] = Σ_{j=0}^{k} f[x₀..x_j]·g[x_j..x_k] を f = w = t^{(M+1)}
  に適用し、w = (M+1)!·C(t, M+1) と hockey-stike 恒等式
  Δ^j C(t, m) = C(t, m−j) から w[t₀..t₀+j] = (M+1)!·C(t₀, M+1−j)/j! を得る:
  **d_k(t₀)/k! = Σ_{j=0}^{min(k,M+1)} (M+1)!/j!·C(t₀, M+1−j)·g[t₀+j..t₀+k]**
  (割合差分は連続整数節点上・C(t₀,m) = 0 for m ∉ [0,t₀])。重みはすべて
  非負。角の場合として t₀ = 0 は j = M+1 の単一項に崩壊 (= K8363
  ROW0-NEWTON)、反対角線 k = M+1−t₀ は j = p の単一項に崩壊して
  d = (M+1)!·g(M+1) = Num(M+1) (= K8358 STAIRCASE-EXT の定数反対角線)。
  **2つの既存全称結果がこの 1 つの補題の角の場合として統一される。**

  **(3) Theorem ROW-0-DOMINANCE (全称・手証明)**: g の M+1 における Newton
  展開 g(t) = Σ_m Δ^m g(M+1)·C(t−M−1, m) を (2) に代入すると
  hockey-stick により節点 x = t₀+j ≥ M+1 で二項係数 C(j−p, m−(k−j)) ≥ 0:
  **D(p,n) = Σ_{m=0}^{n} α(p,n,m)·d_{M+1+m}(0)**・
  α(p,n,m) = k!·m!/(M+1+m)!·Σ_j (M+1)!/j!·C(t₀,M+1−j)·C(j−p, m−(k−j))/(k−j)!
  (k = p+n)・**α ≥ 0 かつ α(p,n,n) > 0** (j = p・m = n の単一項 C(0,0) = 1)。
  行 0 のエントリは d_{M+1+m}(0) = (M+1+m)!·g[M+1..M+1+m] (ROW0-NEWTON)。
  系: (i) **行 0 が Newton 位数 n まで正 (d_{M+1+m}(0) > 0 for m ≤ n) ならば
  列 n の全行が正** (行 0 の正値性が正重みで全行に伝播)。
  (ii) 行 0 の最初の負 Newton 係数を n₀ とすると列 n < n₀ は全行正で、
  各行の反転点は **n*(p) ≥ n₀ = n*(M+1)** (行 0 が全行で最初に交差)。
  (iii) **C2 の全行問題 (K8359 予想・K8361 センサス) が行 0 の Newton 係数
  符号 (単一の行・a−M+1 個の値) と交差列 n ≥ n₀ の解析に帰着する。**
  K8360 の交差二分法 (M ≥ 4 で A > 0 ⟹ 行 0 全正予期 ⟹ 全行全正) は
  この伝播の系として機械的に実現する。

  **(4) Corollary COL1-AFFINE (全称・手証明)**: (2) の k = p+1 特殊化で
  **D(p,1) = (M+1)!·[(M+2)g(M+2) − (p+1)g(M+1)] = Num(M+2) − (p+1)Num(M+1)**。
  第 1 beyond 列は p のアフィン関数で、全行正 ⟺ **g(M+2) > g(M+1)** ⟺
  **Δ^{M+2}Num(0) > 0** (行 0 の第 1 beyond エントリが正) の単一不等式に
  崩壊する (g(M+1) > 0 は BFP-ALL)。M+2 個の行命題が 1 個の不等式になる。

  **(5) Lemma TAIL-5TERM (全称・手証明)**: K8331/K8362 の 5項恒等式の
  一般 u 拡張。a−1 = M(v+1)+r・c := v−r・N(u) = a+c+u(v+1)・tv(u) = a−1+c−M+uv
  として **s_u = P_u·[4Q3'_u + 2(t−1)t·Q2'_u + t·R3'_u·((M−2)v+r−u)]
  − 2t5(u) − t6(u)** (t = M+1+u・P_u = Π_{j=4}^{a−1}(N(u)−j) > 0・
  R3'_u = Π_{j=1}^{3}(N(u)−j)・Q3'_u = Π_{i=0}^{3}(tv(u)−i)・
  Q2'_u = Π_{i=0}^{2}(tv(u)−i))。t3・t4 の合流は t·(t−a+2v) =
  t·((M−2)v+r−u) による。**消滅フロント**: t5(u) = 0 ⟺ uv ≤ M−c・
  t6(u) = 0 ⟺ uv ≤ M−c−1 (0 ≤ B+uv ≤ a−1 resp. a−2・B := a−1+c−M・
  M = 0 かつ u = 0 では (t−1)t 因子も)。K8362 の場合分け (サブケース
  A/B/C) の u = 0 版がこの一般式の特殊ケース。

  **(6) 予想 G-STEP (conjecture・未証明)**: **g(M+2) > g(M+1)** (全 v ≥ 2・
  a ≥ 6)。有限証拠: a ∈ [6,80] × v ∈ [2,20] で s₁ > (M+2)s₀ が 0 違反
  (等価形)・最悪ケース (a,v,M) = (7,2,2) で s₁/s₀ = 3836/195 ≈ 19.7
  (M+2 = 4)。成立すれば第 1 beyond 列が全行で正値確定する。深い行
  (2v ≤ M+r−1) では (5) により t5 = t6 = 0 で s_u = P_u·Br_u に帰着し、
  積不等式 P₁/P₀ ≥ Π_{m=c+1}^{(M+1)(v+1)−4}(m+v+1)/m の評価に還元可能。
  浅い M は BFP-ALL 型の閉形式処理が必要 (未着手)。

  **観測 (grade: observation・法としては未提出)**: (a) g の尾 (整数
  t ≥ M+1) は単峰で、v = 2 では g の最大は出口 e の 2..4 手前・(29,3)
  では 7 手前・A > 0 (v ≥ 4 の深い行) では掃引範囲 (cap 8a+200) 全体で
  単調増加。g の符号反転位置は Num の出口 e と一致 (t ≥ M+1 で
  w = t^{(M+1)} > 0 のため従属的事実)。(b) (p,n) 交差 census: n*(p) は
  単調非増加・s* = M+1+n* は各値高々 2 行が共有 (K8359 (iv) と整合)・
  交差列 n₀ 自身の p 方向符号列も +...+− の単一交差。

  スコープ外: G-STEP の全称証明、交差列 n ≥ n₀ の解析 (C2-ii 残り)・
  行 0 の Newton 係数符号の全称決定 (K8364 の g 根構造・骨格摂動と接続)、
  C2-i の非消滅そのもの (交差列でのキャンセル除外)、k*(t₀) 閉形式・
  停滞年列 (K8363 スコープ)、t=3・行内位置、11×11 判定 (11×11 空盤は
  UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch)。
evidence: |
  手証明 (上記・初等: 二項和の座標変換・Leibniz 割合差分則・hockey-stick
  恒等式・Newton 展開の一意性・項整理のみ・浮動小数点なし) + 機械対照
  scripts/verify_tail_binomial.py (標準ライブラリのみ・厳密整数/Fraction・
  fail-closed・@gate 構成・決定論的・外部データ非依頼): **10 ゲート
  166,179 チェック・0 失敗・ALL GATES PASS (13.8秒・再実行で完全一致)**。
  G1 TAIL-BINOMIAL 式 vs 直接差分表 (a=6..30 × v=2..8 全 (p,n)) 16,643 /
  G2 Pascal 構成 + 境界 (反対角線正値・D(0,n) = Δⁿs₀) 18,043 / G3 母関数
  恒等式 (級数係数直接計算・(1+x)^{−q} の係数 (−1)^m C(q+m−1,m)) 5,089 /
  G4 ROW-LEIBNIZ (割合差分・a=6..25 × v=2..8 全 (t₀,k)) 10,324 / G5
  ROW-0-DOMINANCE (α ≥ 0・等式・トップ係数正・a=6..25 × v=2..8 全
  beyond エントリ) 87,281 / G6 COL1-AFFINE + 崩壊 (a=6..40 × v=2..12) 2,282 /
  G7 TAIL-5TERM + 消滅フロント (a=6..50 × v=2..12・u ≤ 15) 22,572 / G8
  G-STEP census (a=6..80 × v=2..20・最悪マージン (7,2,2) 記録) 1,425 / G9
  条件付き正値性 (n*(p) ≥ n₀・a=6..40 × v=2..10) 663 / G10 出版値回帰
  (SEED-T・m(2)(85)=72・e(2)(29)=66・k*(0)(85)=75・反対角線定数性・
  BFP-ALL 浅い M) 1,857。check.py / build.py は未実行 (PC 到達不可・
  repo tooling への network なし)。
---

# K8365: 尾序列二項変換正規化 — beyond 領域の全行が行 0 に従属する

K8358 でゼロ窓 [0,M] と定数反対角線が全称確定し、K8362 で反対角線の正値が
全 M ≥ 0 で閉じた後の残る本体は C2 (beyond 領域・全行) だった。本項は
その**還元構造**を確定する: (1) ゼロ窓のため、どの行の差分も窓の外の
節点 (t ≥ M+1) の値だけを見る。そこで尾序列 s_u = Num(M+1+u) を基底に
取ると、全行の全 beyond エントリが s の二項変換 D(p,n) = Σ(−1)^{n−u}
C(p+n,p+u)s_u に書ける (TAIL-BINOMIAL)。(2) 割差分の Leibniz 則を
w = t^{(M+1)} に適用すると、同じエントリが g = Num/w の尾節点での
割合差分の**非負重み付き和**になる (ROW-LEIBNIZ)。重み (M+1)!/j!·
C(t₀,M+1−j) は hockey-stick 恒等式による二項係数で、t₀ = 0 の角は
K8363 ROW0-NEWTON に、反対角線は K8358 STAIRCASE-EXT の定数性に崩壊する
(2つの既存定理が 1 つの補題の角の場合になる)。(3) さらに g の Newton
展開を代入すると、**全行の全 beyond エントリが行 0 のエントリの非負
係数線形結合**であることが従う (ROW-0-DOMINANCE)。行 0 の正値性は
正重みを通じて全行に伝播し、行 0 の交差列 n₀ の左側は全行正、どの行の
反転点も n*(p) ≥ n₀ (行 0 が最初に交差) になる。**C2 の全行問題が
行 0 のみに帰着した**。(4) 第 1 beyond 列に限ればさらに強く、D(p,1) は
p のアフィン関数で、全行正が単一不等式 g(M+2) > g(M+1) (行 0 の第 1
beyond エントリが正) と同値になる (COL1-AFFINE)。(5) K8362 の 5項恒等式は
一般 u に拡張でき (TAIL-5TERM)、t5/t6 の消滅フロント (uv ≤ M−c resp.
M−c−1) も確定する — G-STEP の深い行の場合の証明の部品。

**残る予想**: G-STEP (g(M+2) > g(M+1))。これが閉じると第 1 beyond 列が
全行正値確定する。深い行では TAIL-5TERM による積不等式に還済可能だが、
浅い M は BFP-ALL 型の閉形式処理が残る。交差列 n ≥ n₀ の解析
(行ごとの単一交差の完結) は行 0 の Newton 係数符号 (K8363/K8364 の
g 根構造) と接続する。

次標的: (1) G-STEP の全称証明 (深い行: 積不等式・浅い M: 閉形式)、
(2) 交差列 n ≥ n₀ の解析 (C2-ii 完結)、(3) 行 0 の Newton 係数符号の
全称決定 (K8364 骨格摂動との接続)、(4) C2-i の非消滅 (交差列での
キャンセル除外)。

**更新 (2026-12-31 2345z lane)**: 予想 (6) G-STEP は**深い行
(2v ≤ M+r−1) で全称証明された** (K8366 Theorem G-STEP-DEEP・
系 COR1-DEEP: 深い行では第 1 beyond 列が全行正)。上記の積不等式還元
がそのまま実行され、W := P₁/P₀ の hockey-stick 望遠鏡
Π_{i=0}^{v}(N₀−3+i)/(c+1+i) と下界 W ≥ ((M+1)/2)^{v+1} > M+2・
Br の成分別単調性 (part3 証明書 4w₀−(M+5) ≥ M(4v−5)−1) で完結。
**浅い行 (2v ≥ M+r) は未解決** (census 最悪 (7,2,2,0) マージン 4.92 倍・
t5(1) ≠ 0 の補正項の定量評価が必要)。

**更新 (2345z lane・第3報)**: 予想 (6) G-STEP は **M ≥ c+1 行全体で
全称証明された** (K8367 G-STEP-S1・K8366 を厳密に含む)。残る開放
集合は **M ≤ c (M+r ≤ v) のみ** (census 全点で成立・最悪 (7,2,2,0)
マージン 4.92 倍)。

**更新 (2345z lane・第4報)**: 予想 (6) G-STEP は**全称解決**した
(K8368 Theorem G-STEP-OPEN が残る開放集合 M ≤ c を 3 スライス
M0/M1/M2C で完全被覆・K8367 と合わせて全行閉包)。これにより
COL1-AFFINE (4) の単一不等式が全 (v, a) で成立し、**第 1 beyond 列
D(p,1) = Num(M+2) − (p+1)Num(M+1) は全行正値確定**した (C2 の第 1
beyond 列全行正値性は完全解決)。11×11 空盤は UNKNOWN のまま・
verdicts 不消費・全行 adoption-pending scratch。
