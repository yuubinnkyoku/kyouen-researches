# caps-m4row-tail-binomial-20261231

CAPS クロス除数問題 m=4 行・beyond 領域の**尾序列二項変換正規化**の検証キット
(2345z fast lane・provisional K8365)。

## 何が確定したか

構成子・記号は K8331 系譜 (NumL_a・M = ⌊(a−1)/(v+1)⌋・d_k(t,v) = Δ^k NumL_a)。
g := NumL_a(t,v)/t^{(M+1)} (EXT-ZROW (K8358) により多項式)。

1. **Lemma TAIL-BINOMBIAL [全称・手証明]**: p := M+1−t₀ ∈ [0,M+1]・
   n := t₀+k−(M+1) とおくと、beyond 領域の全エントリが尾序列
   s_u := NumL_a(M+1+u, v) の二項変換で書ける:
   D(p,n) = Σ_{u=0}^{n} (−1)^{n−u} C(p+n, p+u) s_u。
   Pascal 漸化式 D(p,n) = D(p−1,n) − D(p,n−1)・境界 D(p,0) = s₀ (BFP-ALL で正)・
   D(0,n) = Δ^n s₀・母関数 Σ_n D(p,n)xⁿ = (1+x)^{−p−1} S(x/(1+x))。
   **C2 (i)–(iii) の全行分が単一序列 s の性質に帰着する。**
2. **Lemma ROW-LEIBNIZ [全称・手証明]**:
   d_k(t₀)/k! = Σ_{j=0}^{min(k,M+1)} (M+1)!/j!·C(t₀, M+1−j)·g[t₀+j..t₀+k]
   (割合差分・連続整数節点)。重みはすべて非負。t₀=0 の角は ROW0-NEWTON
   (K8363) に、反対角線 k = M+1−t₀ は STAIRCASE-EXT (K8358) の定数性に
   帰着する (単一項に崩壊)。
3. **Theorem ROW-0-DOMINANCE [全称・手証明]**: さらに g の M+1 における
   Newton 展開を代入すると、**全行の全 beyond エントリが行 0 のエントリ
   d_{M+1+m}(0) の非負有理係数線形結合**になる (係数 α(p,n,m) ≥ 0・
   トップ係数 α(p,n,n) > 0)。系:
   (i) 行 0 が Newton 位数 n まで正 ⟹ **列 n の全行が正** (行 0 の正値性が
   全行に伝播)、(ii) 行 0 の交差を n₀ とすると列 n < n₀ は全行正で
   **n*(p) ≥ n₀ = n*(M+1)** (行 0 が全行で最初に交差する)。
   **C2 の全行問題が行 0 の Newton 係数符号 (単一の行) に帰着する。**
4. **Corollary COL1-AFFINE [全称・手証明]**: 第 1 beyond 列は
   D(p,1) = (M+1)!·[(M+2)g(M+2) − (p+1)g(M+1)] と p のアフィン関数で、
   全行正 ⟺ g(M+2) > g(M+1) ⟺ Δ^{M+2}Num(0) > 0 (行 0 の第 1 beyond
   エントリが正) の**単一不等式に崩壊**する。
5. **Lemma TAIL-5TERM [全称・手証明]**: 5項恒等式 (K8331/K8362) の
   一般 u 拡張: s_u = P_u·[4Q3'_u + 2(t−1)t·Q2'_u + t·R3'_u·((M−2)v+r−u)]
   − 2t5(u) − t6(u) と t5/t6 の消滅フロント (t5(u)=0 ⟺ uv ≤ M−c・
   t6(u)=0 ⟺ uv ≤ M−c−1・c := v−r)。
6. **Conjecture G-STEP [予想・有限証拠]**: g(M+2) > g(M+1) (全 v ≥ 2・a ≥ 6)。
   掃引 a ∈ [6,80] × v ∈ [2,20] で 0 違反、最悪ケース (a,v,M) = (7,2,2)
   で s₁/s₀ = 3836/195 ≈ 19.7 vs M+2 = 4。成立すれば第 1 beyond 列
   (M+2 個の行命題) が一挙に正値確定する。

## 観測 (grade: observation・法としては未提出)

- g の尾 (整数 t ≥ M+1) は単峰: v=2 では最大値は e の 2..4 手前、
  (29,3) では 7 手前。A > 0 (v ≥ 4・深い行) では掃引範囲全体で単調増加。
  g の符号反転は Num の出口 e と一致 (w = t^{(M+1)} > 0 のため当然)。
- (p,n) 座標の交差 census: n*(p) は p について単調非増加・s* = M+1+n* は
  各値高々 2 行が共有 (K8359 (iv) の M ≥ 4 観測と整合)。
- 交差列 n₀ 自身の p 方向符号も単一交差 (+...+−)。

## 検証

`scripts/verify_tail_binomial.py` (標準ライブラリのみ・厳密整数/Fraction・
浮動小数点なし・fail-closed・決定論的): **10 ゲート 166,179 チェック
ALL GATES PASS (13.8秒・再実行で完全一致)**。

| gate | 内容 | checks |
|---|---|---|
| G1 | TAIL-BINOMIAL 式 vs 直接差分表 (a=6..30 × v=2..8 全 (p,n)) | 16,643 |
| G2 | Pascal 構成 + 境界 (反対角線正値・D(0,n)=Δⁿs₀) | 18,043 |
| G3 | 母関数恒等式 (級数係数直接計算) | 5,089 |
| G4 | ROW-LEIBNIZ (割合差分・a=6..25 × v=2..8 全 (t₀,k)) | 10,324 |
| G5 | ROW-0-DOMINANCE (α ≥ 0・等式・トップ係数正、8 万点) | 87,281 |
| G6 | COL1-AFFINE + 単一不等式への崩壊 (a=6..40 × v=2..12) | 2,282 |
| G7 | TAIL-5TERM + 消滅フロント (a=6..50 × v=2..12・u ≤ 15) | 22,572 |
| G8 | G-STEP census (a=6..80 × v=2..20・最悪マージン記録) | 1,425 |
| G9 | 条件付き正値性 (列 n < n₀ 全行正・n*(p) ≥ n₀) | 663 |
| G10 | 出版値回帰 (SEED-T・m(2)(85)=72・e(2)(29)=66・k*(0)(85)=75・反対角線定数性・BFP-ALL) | 1,857 |

## 手証明の骨子

- TAIL-BINOMIAL: d_k(t₀) = Σ_i (−1)^{k−i}C(k,i)Num(t₀+i) のうち窓
  [0,M] 内の節点は EXT-ZROW で消える。残る節点を u = t₀+i−M−1 で
  番号付け直すと二項係数は C(k, k−n+u) = C(p+n, p+u)。Pascal は
  Δ^k f(t₀) = Δ^{k−1}f(t₀+1) − Δ^{k−1}f(t₀) の座標変換。GF は
  Σ_m C(q+m−1,m)(−x)^m = (1+x)^{−q}。
- ROW-LEIBNIZ: 積の割合差分に対する Leibniz 則
  (fg)[x₀..x_k] = Σ_j f[x₀..x_j]·g[x_j..x_k] で f = w = t^{(M+1)}。
  w = (M+1)!·C(t, M+1) と hockey-stick Δ^j C(t,m) = C(t, m−j) より
  w[t₀..t₀+j] = (M+1)!·C(t₀, M+1−j)/j!。
- ROW-0-DOMINANCE: g の Newton 展開 g(t) = Σ_m Δ^m g(M+1)·C(t−M−1, m)
  を割合差分に代入すると hockey-stick で二項係数 C(x−M−1, m−j) が
  現れ、節点 x = t₀+j ≥ M+1 ですべて非負。トップ係数は j = p・m = n の
  単一項 (C(0,0) = 1)。
- COL1-AFFINE: ROW-LEIBNIZ の k = p+1 特殊化 (j ∈ {p, p+1})。
- TAIL-5TERM: t3・t4 が共通因数 R3'·P を持ち、t·(t−a+2v) = t·((M−2)v+r−u)
  (a−1 = M(v+1)+r を使用) で合流する項整理。K8331 の τ = M+1 の場合の
  係数がそのまま u に波及するだけ。

## スコープ外

G-STEP の全称証明 (深い行は積不等式で還元可能・浅い M は BFP-ALL 型の
閉形式が必要)、交差列 n ≥ n₀ の解析 (C2-ii の残り・行 0 の Newton 係数
符号は K8364 の g 根構造と接続)、C2-i の非消滅そのもの (交差列での
キャンセル除外)、t=3・行内位置、11×11 判定 (11×11 空盤は UNKNOWN の
まま・verdicts 不消費・全行 adoption-pending scratch)。

check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
