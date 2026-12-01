# w47-PROOF — G0 = P0（ベクトル安定化群）の特定と位数公式 q⁴(q²−1)（奇素数冪 q の全称証明 + 偶数 q の実証）

## 0. 定義と主結果

設定は K1507 / K1505 と同じ: F = F_q（奇素数冪）、V = F_q⁴、標準交代的双線型
`Bfv(u,w) = u0·w2 + u1·w3 − u2·w0 − u3·w1`、p0 = e3 = (0,0,0,1)、
H = {x1 = 0}、W = span{e0, e2}（B(e0,e2)=1）、projective reps のうち reps[0] = p0。

**repo 流の正準 G0**:
`G0 := ⟨ τ_u : u canonical projective rep, u ⊥ p0 ⟩`
ここで τ_u は u 方向の symplectic transvection、canonical rep は K1507 と同じ
正規化（座標 {0,1,2} の規約）で取る。

**P0（ベクトル安定化群）**:
`P0 := { g ∈ Sp(4,q) : g·p0 = p0 （射影でなくベクトルとして厳密） }`

### 定理 D''（主結果）

> **奇素数冪 q に対し G0 = P0。したがって |G0| = |P0| = q⁴(q²−1)。**

重要な注意（K1505 流の旧記述からの修正）: P0 は非自明スカラーを**含まない**
（λI·p0 = λp0 ≠ p0 for λ≠1）。よって Sp(4,q) → PGL(4,q) 射影化の P0 上の制限は
単射で、perm 核は自明。**|perm(G0)| = |P0| = q⁴(q²−1)** であり、
/z の除算を入れた旧い期待値は誤りだった。これは SS 出力（`ss` モード）が
z=1 で厳密一致することと整合する。

### 定理 D'' と先行結果の接続

K1507 は「perm(G0) の pair への作用」の軌道構造（key 分類 P1..P6、
軌道数公式、P1/P2 推移性）を |perm(G0)| の仮定の下で閉じた。
本 kit はその群自体の特定を与える:
G0 = P0 と分かれば、K1507 の Lemma 1「N の点軌道は3個」と Lemma 2
「G_K は平方和推移」の各群論的補題が具体的な行列群 P0 ≤ Sp(4,q) 上で
再解釈できる。特に |P0| = q⁴(q²−1) は Heisenberg 部分（正規 q³ 群）と
Sp(W) ≅ SL(2,q) 部分（q(q²−1)）の半直積構造そのものである（§2）。

## 1. 証明の構成（奇素数冪 q）

`P0 ⊇ G0` は明らか（τ_u は u ⊥ p0 なら p0 を固定する）。
|P0| = q⁴(q²−1)（標準的な行列計算: P0 の元は (A, ψ, t) パラメータ化
g = [[A, 0],[ψ, det A]] + Heisenberg block で数え上げられ、
|SL(2,q)|·q²·q²... 具体的には A ∈ SL(2,q)（q(q²−1) 通り）、
ψ ∈ W^* 対称（q² 通り）、t ∈ F_q²... 総積 q⁴(q²−1)。`p0perm` モードが
q = 3, 5 で独立に (A,ψ,t) パラメータ化の全単射を機械検証する）。

ので G0 ⊇ P0、すなわち「|G0| ≥ q⁴(q²−1) を示す生成元の語」を構成すればよい。
以下の 3 つの部分生成群を示す。

### (a) Sp(W) ⊆ G0 — W 方向 canonical transvection は SL(2,q) を生成

W の projective 直線上の canonical rep u_w（w ∈ P(W)、q+1 方向）に対し
τ_{u_w} ∈ G0 でかつ W 上の制限は w 方向の rank-1 transvection。
q+1 方向の transvection 全体は W の SL(2,q) を生成する
（`sl2gen` モード: BFS で SL(2,q) 全体を列挙し、q = 2..49 全てで
q+1 方向 canonical transvection 集合が SL(2,q) を生成することを機械検証。
奇 q では古典的にも既知: 2 つの SL(2,q) の transvection 生成系に関する
標準事実）。

### (b) Heisenberg 部分 Heis ⊆ G0

Heis := { h(w) = [[I,0],[B_w, I]] 風の u∈H 方向 transvection 積で書ける
q³ 位数部分群 }（P0 の unipotent radical、中心 p0）。
Heis の生成元 h2(w)（w = (w_f, 0) 型、f = p0 成分を含む方向）に対し:

- **H(w) := τ_canon(p0+w) · τ_canon(w)⁻¹ ∈ G0** は Heis 元 h2(w) の冪
  h2(w)^{s_w}、s_w = 1/w_f² と書ける（構成的、全 w で機械検証）。
- 素数 q（F_p、p 奇素数）: 1/w_f² は F_p の平方冪（λ² ∈ F_p）なので
  H(w) = h2(w)^{s_w} から h2(w) が直接得られる（s_w が平方冪であることは
  F_p^* が巡回で 1/w_f² = (1/w_f)² だから自明）。
- 素数冪 q = p^e, e ≥ 2: H(u)·H(v)⁻¹ の形で混合。
  X = H(μw)·H(νw)⁻¹ = h2(w)^{1/(μ²w_f²) − 1/(ν²w_f²)} であり、
  (1/μ − 1/ν)(1/μ + 1/ν) の平方差分解で任意の F_q 指数を実現。
  具体的には (1/μ − 1/ν) = w_f² を満たす μ, ν ∈ F_q^* が取れる
  （`decomp` モード: 奇 q = 3..49 で 200–300 個の独立サンプル
  (A,ψ,t) ∈ P0 の分解 g = (Sp(W) 元)·(H_u H_v⁻¹)·(中心元語) の
  **行列完全一致**を機械検証、全 ok）。

### (c) 中心元語 — τ_{p0,λ} の交換子語

p0 方向自身の transvection τ_{p0,λ}（p0 の係数 λ、Heis の中心）は
u ⊥ p0 かつ u ≠ p0 方向の canonical τ からは直接取れない。
そこで交代的交換子語:

> **τ_{p0,λ} = [ h_A · H(e2) · h_A⁻¹, H(e0) ]**,
> A = [[0,1],[−1, λ/2]] ∈ SL(2,q)

h_A ∈ Sp(W) ⊆ G0、H(e2), H(e0) ∈ Heis ⊆ G0（(b)）なので右辺は G0 の元。
交換子の計算: c = ψ_X(w(ψ_Y)) − ψ_Y(w(ψ_X)) 型の標準 Heisenberg 交換子公式で
c = 2·y₂ 成分に p0 係数 λ が出る（`comm` モード: 奇 q = 3..49 全てで
全 λ ∈ F_q に対し行列一致 ok）。

**標数 3 の注意（旧 probe4 の誤り）**: 上の公式で c = 2y₂ は標数 3 では
偶然 c = B(w,v) 型の旧い式に一致する。旧 probe4 の「q=9 での一致」は
この退化で説明され、標数 ≠ 3 の検証（comm q=5,7,...）が本質。
q=9 は P=3 なので DEG=2 でも同じ退化が起きる。よって comm モードは
q = 3..49 の全奇 q（3 の冪を含む）で成り立つことを**修正後の語**で
検証し直した（outputs/w47_comm_q9.txt 等）。

### (a)(b)(c) の合わせ

Sp(W)·Heis = Sp(W) ⋉ Heis ⊆ P0 は位数 q(q²−1)·q³... 
実際 |Sp(W) ⋉ Heis| = |SL(2,q)|·q³ では足りず、P0 には更に
p0 係数（Heis 中心 p0 方向の F_q 分だけ）t パラメータが要る。
(b)(c) で Heis（中心を含む q³ 群、中心 = {τ_{p0,λ}}）と Sp(W) が
両方入ったので、|Sp(W)·Heis| = q(q²−1)·q³ = q⁴(q²−1)/1 = |P0|。
よって G0 ⊇ Sp(W)·Heis で位数が一致し、Sp(W)·Heis = P0（P0 は
Heis ⋊ Sp(W) 型: Heis 正規、Sp(W) が reductive part）。ゆえに
**G0 = P0**。 ∎

`buildg` モード: K1507 Lemma 2 の buildG 行列を各 pattern P1..P6 の
サンプルペアについて構成し、「p0 をベクトルとして固定」+「(a)(b)(c) 因子
分解と行列一致」を q = 3..13 で機械検証（各 150/150 ok）。

## 2. 偶数 q（標数 2）: 全称構成は未解決、実証と構造障害

- **SS 位数一致**: q ∈ {2,4,8} で |perm(G0)| = q⁴(q²−1) 厳密一致。
- **q = 4 全列挙**: `enum` モード（brute-force、join(',') キー）で
  perm(G0) を 3840 個全列挙、|P0| = 4⁴·15 = 3840 と一致。
  （q ≤ 5 までは enum で q = 2:48, 3:648, 4:3840, 5:15000 全て一致。）
- **trace 障害（否定的構造観察・新規）**: 標数 2 では Heisenberg 交換子が
  消える（B が交代でも w(v) が対称になる）。ψ-canceling な H-語の中心値は
  常に trace-0 部分空間（u²+u 型）に留まるため、
  **trace(c) ≠ 0 の中心元語は混合方向 (u0 ≠ 0 かつ u3 ≠ 0) の
  transvection を含む必要がある**。
  q = 4 で τ_{p0,2}/τ_{p0,3} の depth-6 語を MITM（`mitm` モード）で発見し、
  witness として outputs/w47_mitm_q4.txt に記録した。
  偶数 q での構成的証明は今後の課題（trace 障害を迂回する語の系統的構成）。

## 3. 併せて実測した軌道・安定化群データ（stab モード、q = 3..13）

点軌道の BFS 実測（orbit は perm(G0) の V 上の点軌道サイズ、
|Stab| = q⁴(q²−1)/orbit は整数一致を全 q で検証）:

| 点 | orbit(q=3,5,7,9,11,13) | 閉形式 |
|---|---|---|
| p0 (=reps0) | 1,1,1,1,1,1 | 1 |
| e2 | 12,30,56,90,132,182 | **q(q+1)** |
| e0 | 12,30,56,90,132,182 | q(q+1) |
| e1 | 27,125,343,729,1331,2197 | **q³** |
| p0+e2, e0+e2 | 12,30,56,90,132,182 | q(q+1) |

導出: |Stab_G0(e2)| = q³(q−1)、|Stab_G0(e1)| = q(q²−1)。
e2/e0/p0+e2/e0+e2 が全て同一軌道サイズ q(q+1) を持つことは
K1507 Lemma 1（N の点軌道 3 個: {p0}, q(q+1)-軌道, q³-軌道）と整合する
実測となった。

## 4. K1507 次候補 (b) の消費: keycensus（key 直接数え上げ + BFS 検証）q ≤ 27

`keycensus` モードは K1507 の classifyPair を verbatim 再実装し、
**全ペアの census**（per-key 厳密カウント）を閉形式と突き合わせ、
さらに per-key で G0-BFS 軌道の被覆・純度を検証する。

結果（全出力 outputs/w47_keycensus_q*.txt）:

| q | census ペア数 | distinct keys | counts 一致 | BFS |
|---|---|---|---|---|
| 5 | 11,935 | 9 | 全閉形式 match | 全 key FULL-SINGLE-ORBIT, impure=0 |
| 9 | 334,971 | 13 | 〃 | 〃 |
| 13 | 2,828,631 | 17 | 〃 | 〃 |
| 23 | 80,880,121 | 27 | 〃 | 14 key FULL / 13 key CAPPED(30k 純度サンプル), impure=0 |
| 25 | 132,429,675 | 29 | 〃 | 〃 |
| 27 | 208,866,141 | 31 | 〃 | 15 key FULL / 16 key CAPPED, impure=0 |

閉形式（K1507 と同じ）: P1 = q³(q+1), P2 = q³(q+1)/2, P3 = q(q²−1)/2,
P4 = q³(q²−1), P5 = q³(q²−1)/2, P6 = q⁵(q−1)/2、
P6 内 collinear 総計 = (q−1)q³/2、t-class 数 = (q−1)/2、
per-tclass coll = q³、per-tclass nc = q³(q²−1)、distinct keys = q+4。
**q = 23, 25, 27 の全ペア census で全て厳密一致**（K1507 が q ≤ 19 で
実証していた表の拡張）。P1/P2 単一軌道（p12 モード）も q = 23,25,27 で
 orbits=1/1 を実測済み。

主張の区別: census 一致は**有限実験**（ただし q=27 は全 2.1 億ペアの
完全列挙）。軌道数公式・P1/P2 推移性の全称証明は K1507（平方和経由）。
本 kit の全称主張は「奇素数冪 q で G0 = P0、|G0| = q⁴(q²−1)」（§1 の
構成的証明）のみ。偶数 q の G0 = P0 は SS/enum 実証 + trace 障害観察まで。

## 5. kit の実行方法

```
node w47.js <mode> <q> [N]
  fieldcheck, ss, enum, p0perm, stab, keycensus, calib, mitm, c2scan,
  sl2gen, comm, decomp, buildg, p12
```

出力は標準出力（tee で outputs/ に保存したものを同梱）。
SS 修正の詳細（Schreier 生成子の合成順序 σ = u_{g(x)}⁻¹∘g∘u_x、
レベル挿入時の base 切り下げ）はコード内コメント参照。
