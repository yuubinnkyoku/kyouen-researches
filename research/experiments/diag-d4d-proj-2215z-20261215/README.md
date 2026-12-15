# diag-d4d-proj-2215z-20261215 (K2473): D4d族奇数mの真射影on-setの独立検証 (D4D-PROJ-2215Z) — 頂点ノルム+beta-nearest参照+包含グリッド+ペア多項式（有理根定理・Sturm不使用）による on-set(p_F(m²))==W_F for ALL odd m≥3 の別証明経路での全称機械証明

## スコープ

K2471（diag-d4d-proj-2218z・D4D-PROJ）は射影足をM=m²の記号多項式
P/(2Δ)とし、Sturm根計数+帯解析（半径補題 ρ²≤7/9・S∞≤0・拡大極限帯・
候補5334件排除）で on-set(p_F(m²))==W*_F for ALL odd m≥3（全284面）を
機械証明した。本kitは**同じ定理群を完全に独立した証明経路**で再証明し、
K2471の独立検証（相互検証）とする。Sturm機構・u=1/m²符号チャート
（K2472-d4d-trueproj・2244z）のいずれも使わず、
**頂点ノルム評価+beta-nearest参照+包含グリッド+ペア多項式+
有理根定理・係数支配**のみで全称性を確立する。

さらに本kitの開発過程で、初期設計（G_min⊆V・cube lemma・
「64辺のon-set={0}」「24三角形のon-set={0,w_H}」）の誤りを発見・訂正
した（下記「旧設計の誤りの訂正」）。この訂正後の分類はK2471・
K2472-d4d-trueprojの出版結果と完全に一致する。

## 証明構造（Part P: on-set普遍性・別経路）

M=m²（奇数平方・M≥9）。足 p_F(M)=(N_β/(M·D), N_j/D)
（Cramer・Frac[M]・座標ランク基底はm=3の数値ランクで選択。
D=det(G̃)は平方和恒等式 xᵀG̃x=|M·B0x+B1x|²+M|Kx|² で D≥0、
かつDの有理根で奇数平方≥9となるものは存在しない（有理根定理・
全284面）で全奇数mでアフィン独立）。各26パターンの違反は
V_p(M)=2b·N_β+2cN_j−D(M|b|²+c²)（次数≤8）で、
V_p≡0 ⟺ pは全奇数mで足においてtight。**T_F==mask(F) が厳密**
（686個の恒等tight・余分0・全284面）。

on-set普遍性 on-set(p_F(m²))==W_F（m=3で読み取り）は4段階:

- **(0) 頂点ノルム**: 4M²|v|² ≤ 3M²+M（全56記号頂点・次数≤1・
  16個のt1/t2頂点は恒等tight）⟹ 足は |x*|≤ρ<1・|β*_k|<1。
- **(1) |j*|≤J0=2**（Nj≤J0·D かつ −Nj≤J0・全奇数m）。
- **(2) beta-nearest参照**: W_F内の某r=(b,j)（|j|≤2）が
  δ'(b,b')=|β*−b|²−|β*−b'|²≤0 を全26グリッドb'≠bで満たす
  （M·D·δ' = M·D(|b|²−|b'|²)−2N_β·(b−b')・全奇数m）。
  **ambient-first メンバーは99/284面で失敗**するため、参照rは
  Wの各メンバーを順に試し最初に合格したものを採用（実測
  ref_nonfirst=99面・W[0]=原点の面が30面あることによる）。
- **(3) 包含**: r以上に近い格子点は |b'|≤1（それ以外は
  |x*−w'|²≥(2−|β*_k|)²>1>ρ²≥|x*|²≥d*²）かつ
  |j'|≤|j*|+s≤2J0+2=6（s²=(j*−j)²+Mδ'）⟹ argmin集合は
  グリッド |b'|≤1・|j'|≤6 内（全奇数m）。
- **(4) ペア多項式**: グリッド内のW_F外の点は全奇数mでrより厳密に遠く
  （有理根定理+係数支配・max_M0=4796・その下の厳密評価は最大34奇数平方）、
  W_Fメンバーは全て恒等的tie ⟹ on-set==W_F。

**旧設計の誤りの訂正（本セッションで発見）**:
(a) 初期設計の「G_min⊆V」は偽（例: 辺(0,16)の足はT_F超平面上にあるが
Vの外・非零格子点(0,0,0,2)の胞の内部）。(b) cube lemmaは偽
（辺(0,32)でβ*_1=7/12）。(c) 「64辺のon-set={0}」は偽（正しくは
非零パターン単点{w}・16T型+48S型）。(d) 「24三角形のon-set={0,w_H}」は偽
（正しくは{w, w+(0,0,0,±2)}・bは単位ベクトル・両メンバーS型）。
on-setは**格子全体**のargminであり、最小面のrelint always集合ではない。

## 分類（全称・K2471/K2472-d4d-trueprojと一致）

- **relint（足∈relint(F)・T_F==mask(F)・他は全奇数mでV_p<0）196面**:
  80辺（W=S(F)={0}∪always・size4）+90四角（size3）+26 facet（size2）。
- **非relint（足はVの外・pair(原点,W[0])>0）88面**:
  64辺（W={w}単点・16T+48S型）+24三角形（W={w,w+(0,0,0,±2)}・
  w--w' bisector facet上）。
- ヒストグラム {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}
  （K2469出版pin・K2471・K2472-d4d-trueprojと同一値）。

## K2471出版データとのper-face全面突合せ（本セッション・出版後検証）

K2471 log.json（diag-d4d-proj-2218z・universal.partP.per_face 284面）と
本kit log.json（universal.partP.records 284面）を正規化キー
（dim・tight/sel・ソート済みW・relint↔原点∈W）で比較:
**fi=56+k の順序対応が全284面で成立し、per-index mismatch 0/284・
マルチセット差分0**（dim・tight/sel・W集合・relint分類が全面一致）。
ヒストグラム・relint別census（dim1:80/64・dim2:90/24・dim3:26）も一致。
3実装（K2471: M領域Sturm・K2472-d4d-trueproj: u領域符号チャート・
本kit: 頂点ノルム+beta-nearest）の相互検証完了。

## Part V: Delaunay胞f-vectorの明示的組合せ証明

K2469(c)と同内容を本kit内の独立実装で実行:
単体胞40（重心座標φ_i・5×5厳密解・全31非空部分集合が露出顔・
f=(5,10,10,5)）・交叉多面体胞16（双対基底g*_i・16 facet+80 (S,ε)顔・
f=(8,24,32,16)）・Euler 0・対蹠対平均値論法。

## 手法

K2469（diag-d4d-face-2105z）base（S0〜U4）を含む橋渡げ部+Part P+Part V。
純JS・依存なし・決定論的・BigInt Frac（float不使用）・自己sha256。
**Sturm機構は不使用**（根の排除は有理根定理・符号主張は係数支配
M≥M0+その下の厳密評価）。

## スコープの区別（エピステミック）

- **全称機械証明**: on-set(p_F(m²))==W_F（全284面・全奇数m≥3）・
  頂点ノルム・|j*|≤J0・beta-nearest参照・包含グリッド・ペア多項式・
  T_F==mask(F)厳密・relint/非relintのV内外判定・胞f-vector・
  cellFvector交差検証。
- **証明文（機械検証外・初等）**: 対蹠対部分集合の非proper性
  （平均値論法）・「露出顔==顔」の標準対応。
- **有限census**: m∈{3,25}でfoot(M)==per-m最小二乗足・
  window on-set==W_F（交差検証）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 検証・実行

- **4,074 checks failures=0**（D4DPROJ_OK）。
- 3回実行でstdout byte-identical（sha256 98651ba2…）・
  log.json決定論的（45,284 bytes・compact serialisation・
  sha256 b54d4ea6…）。stderrは環境由来のnode [UNDICI-EHPA]警告のみ
  （PIDはrunごとに異なる）。
- 実行時間約6秒（node v22.23.5）。
- 実装上の注意: 参照rの選択はambient-first不可（99面で失敗・
  Wの各メンバーを順に試行）。log.jsonはcompact JSON
（内容はpretty版と同一・正規化キーで照合済み）。

## ファイル

- scripts/d4d_proj.js: 検証kit本体（77,988 bytes・sha256 0d72ff00…）
- output/log.json: 正本（45,284 bytes・3回byte-identical）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest
