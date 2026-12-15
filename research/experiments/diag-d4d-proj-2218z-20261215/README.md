# diag-d4d-proj-2218z-20261215 (K2471): D4d族奇数mの真射影on-setの全称決定 (D4D-PROJ) — 射影足のrelint帰属・on-set普遍性の全称機械証明・Delaunay胞f-vectorの明示的組合せ証明

## スコープ

K2469（D4D-FACE）は relint on-set スペクトラム（重心規約）を全称決定し、
真射影統計 {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26} は
m∈{3..25} の12値census止まりだった（次課題(a)）。またDelaunay胞の
f-vector (5,10,10,5)/(8,24,32,16) は標準帰結としての文書化のみだった
（次課題(c)）。本kitはこの2点を1つの検証器で決着する:

1. **K2469(a)決着 — 真射影on-setの全称化**: 各面F（dim≥1・284面）の
   0からaff(F)への射影足 p_F(M)（M=m²）を**記号多項式** P/(2Δ)
   （Cramer・Frac係数・Mの多項式）で閉形式化し、
   **on-set(p_F(m²)) == W*_F（m=3のon-set）for ALL odd m ≥ 3**
   を機械証明する。帰結として真射影統計
   {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26} が全称確定し、
   射影足のrelint帰属（196面=80辺+90四角+26 facet がrelint・
   88面=64辺+24三角形 が非relint）もM非依存で確定する。
2. **K2469(c)決着 — Delaunay胞f-vectorの明示的組合せ証明**:
   40単体胞は重心座標関数 φ_i（5×5厳密解）で u_T = Σ_{i∉T}φ_i の
   argmin=conv(T)（全31非空部分集合が露出顔）、16交叉多面体胞は
   λ(x)=G⁻¹(x−c) で f_{S,ε}=Σ_{i∈S}ε_iλ_i のargmax=conv{c+ε_jg_j}
   （80個の(S,ε)顔）を要素ごとに機械検証。対蹠対を含む部分集合は
   u(c)=avg(u(v))=max により全8点argmaxとなりproperになり得ない
   （平均値論法・README記述の証明文）。f=(5,10,10,5)/(8,24,32,16)・
   Euler 0・独立実装cellFvectorとの交差検証も全胞で一致。

## 証明構造（Part P: on-set普遍性）

M=m²（奇数平方・M≥9）。記号足 p_F(M) = (P_β/M成分, P_j)/(2Δ(M))
（r=1 facet は Δ=c²+|b|²M・p=w_F/2 の直接構成）。W* ⊆ on-set は
tie多項式 **Num ≡ 0（恒等）**（754メンバー全て・M>0で普遍tight）で
従属。逆包含は3段階:

- **半径補題（機械証明）**: ρ²(M)=|p_F(M)|² ≤ 7/9 for ALL M ≥ 9
  （28Δ²M−9M|P_β|²−9P_j² ≥ 0 をSturmで[9,∞)で検証・全284面）。
  帰結: on-setメンバー w' は |w'| ≤ 2ρ ≤ 2√(7/9) < 2 ゆえ
  |w'|² < 4（window |x|²≤4 の内側）かつ **β'∈{−1,0,1}³**。
- **帯の分類**: 各b'∈{−1,0,1}³（27通り・全7668ペア）について
  S∞=|p∞−b₀|²−|p∞−b'|² ≤ 0（全ペアで機械検証）のもと、
  tie条件 (j'−j_p(M))² ≤ H(M) を多項式 H_num で解析:
  - 有界ペア6950件（S∞<0 または S∞=0∧H∞<0）: H_num は(9,∞)で
    根ゼロ（Sturm）かつ H<0 ⟹ 帯が空 ⟹ 候補なし。
  - 尾ペア718件（S∞=0∧H∞≥0）: M ≥ M₀ では
    |j'−q∞| ≤ ε₁+√(H∞+ε_A+ε₂)（拡大帯・ε₁=C₁/(lc·M₀)・
    ε_A=ε₁(2|j₀|+2|q∞|+ε₁)・ε₂=C₂/(lc²·M₀)・M₀=max(9,⌈2C_pp/lc⌉+1)）
    が上界（Δ ≥ (lc/2)M^deg による係数評価）。M ∈ [9,M₀) の奇数平方は
    厳密帯（footAtM直接計算）。実測では M₀=9（全面）なので拡大帯が全領域を被覆。
- **候補の排除**: 候補5334件（W*外・拡大帯の全整数j'・パリティ付き）全てで
  tie多項式 Num > 0 on [9,∞)（Sturm・Num(9)>0+根ゼロ）。
  フォールバック（Cauchy boundまで奇数平方直接掃引）は0回で済んだ。

⟹ **on-set(p_F(m²)) == W*_F for ALL odd m ≥ 3**（全284面）。

## relint帰属（M非依存・全称）

- **⟸（W*=={0}∪always(F) ⟹ 足∈relint）**: rel\S(F)の各パターンwに
  対する制約多項式 G_w = Δ(M|b|²+c²) − M(b·P_β) − cP_j が
  [9,∞)で正（G_w(9)>0・Sturm根ゼロ・relint面196面×rel\S全で機械検証）。
- **⟹（足∈relint at some M ⟹ W*=={0}∪always(F)）**: 証明文3行。
  w'∈W* がrelint点pでtie ⟺ w'·p=h_{w'}。アフィン関数 w'·x−h は
  conv(F)上≤0でrelint点で0 ⟹ 全頂点で0（厳密凸結合の平均値論法）
  ⟹ w'∈always(F)。逆にalways(F)はaff(F)全体でtie。
  よってrelint帰属はM非依存（pがあるM≥9でrelintなら全M≥9でrelint）。
- 分類結果: **relint 196面 = 80辺+90四角+26 facet・
  非relint 88面 = 64辺+24三角形**（W*=={0}∪always との同値で分類）。
  on-setサイズヒストグラム {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}
  はK2469出版の真射影統計（12値census）と同一。

## Part C: 12値census相互検証

m∈{3,5,...,25}（奇数12値）で window 完全走査のper-face on-setが
W*と**集合単位で**一致（284面×12値）・ヒストグラムはK2469出版pin
（12値全て同一値）と一致。真射影統計の独立再現。

## Part V: Delaunay胞f-vectorの明示的組合せ証明

- **単体胞40**: 常時tie集合（頂点on-set・整数(b,j')座標・{0}∪always）の
  5点組。差4本のdet≠0（Frac行列式）でアフィン独立（4単体）。
  重心座標関数 φ_i: [v_j,1]x=e_i の5×5厳密解（solveN・Frac）。
  φ_i(v_j)=δ_ij を検証後、全31非空部分集合T について
  u_T=Σ_{i∉T}φ_i の頂点argmin==T（最小値0）を要素検証
  ⟹ 全31部分集合が露出顔・affineDim分類で f=(5,10,10,5)・Euler 0。
- **交叉多面体胞16**: 8点組。重心cに関する4対の対蹠対（機械検証）・
  rank 4。λ(x)=G⁻¹(x−c)（転置系をsolveNで厳密解・λ(c±g_i)=±e_i検証）。
  16 facet: u_ε=Σε_iλ_i のmax=1・argmax={c+ε_ig_i}。80 (S,ε)顔:
  f_{S,ε} のmax=1・argmax={c+ε_jg_j: j∈S}。affineDim分類で
  f=(8,24,32,16)・Euler 0。対蹠対を含む部分集合は平均値論法で
  properになり得ない（u(c)=avg(u(v))=max ⟹ 全8点argmax）。
- 全56胞で独立実装cellFvector（nullNormal・面格子再構成）と
  f-vector一致（交差検証）。

## 手法

K2469（diag-d4d-face-2105z）のbase（S0〜U4・1-776行）をverbatimで含み、
真射影探索で開発した橋渡し部（faceMasksAndS・indepSubset・footAtM・
footSymbolic・多項式演算）と Part S（Sturm機構: pDivMod/pGcd/pDeriv/
sturmChain（squarefree化）/signAtF/varAtInf/rootsAbove/cauchyBoundInt）・
Part P・Part V・Part C を追加。純JS・依存なし・決定論的・BigInt Frac
（float不使用）・自己sha256。

## スコープの区別（エピステミック）

- **全称機械証明**: on-set(p_F(m²))==W*_F（全284面・全奇数m≥3）・
  半径補題 ρ²≤7/9（[9,∞)・Sturm）・S∞≤0（全7668ペア）・
  有界ペアの帯空（H_num根ゼロ・Sturm）・尾ペアの拡大帯被覆
  （M₀評価は係数からの厳密上界）・候補Num>0（Sturm）・
  relint制約G_w>0（Sturm）・W*メンバーのNum≡0（恒等・754件）・
  胞のアフィン独立性・31/80露出顔・f-vector・Euler 0・cellFvector交差検証。
- **証明文（機械検証外・初等）**: relint ⟹ 方向の平均値論法（3行）・
  対蹠対部分集合の非proper性（平均値論法）・「露出顔==顔」の標準対応
  （全31/80の顔が露出顔でf-vectorが確定する根拠）。
- **有限census（相互検証）**: m∈{3..25}奇数12値のper-face on-set集合一致
  ・ヒストグラムpin照合（K2469出版値）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 検証・実行

- **41,938 checks failures=0**（D4DPROJ_OK）。
- 3回実行でstdout byte-identical（sha256 a5c764c3…）・
  log.json決定論的（117,175 bytes・sha256 31a8adbd…）。
  stderrは環境由来のnode [UNDICI-EHPA]警告のみ（PIDはrunごとに異なる）。
- 実行時間約16秒（node v22.23.5）。
- 実装上の注意: r=1 facet のうち b=(0,0,0), c=±2 の2面（fi=320/321）は
  Δが定数（deg 0）になり、Jres・N2 が恒等ゼロ多項式となる。
  ゼロ多項式の次数は−∞扱い（isZeroPolyで明示的に許容）。
  交叉多面体のλは x−c=Σλ_ig_i の成分方程式（転置行列）で解く。
  Fracの `.map(F)` はコールバック引数誤り（indexが分母に入る）に注意。

## ファイル

- scripts/d4d_proj.js: 検証kit本体（76,231 bytes・sha256 6f8cbd68…）
- output/log.json: 正本（117,175 bytes・3回byte-identical）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest
