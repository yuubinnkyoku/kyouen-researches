---
id: K2473
title: "D4d族奇数mの真射影on-setの第3独立全称機械証明 (D4D-PROJ-2215Z): 頂点ノルム4M²|v|²≤3M²+M・beta-nearest参照・包含グリッド|b|≤1,|j|≤2J0+2=6・ペア多項式+有理根定理（Sturm・符号チャート不使用）で on-set(p_F(m²))==W_F for ALL odd m≥3（全284面）を機械証明。T_F==mask(F) が厳密（686恒等tight・余分0）で、足位置はrelint 196面/V外88面（64辺単点{w}・24三角形{w,w+(0,0,0,±2)}）に全称分類し、旧設計の4誤り（G_min⊆V・cube lemma・「64辺={0}」・「24三角形={0,w_H}」）を発見・訂正。hist {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26} がK2471・K2472と同一値で3実装相互検証完了。K2471出版per-faceデータ（284面）との正規化キー突合せで per-index mismatch 0/284・マルチセット差分0。4,074 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-PROJ-2215Z, D4D-THIRD-INDEPENDENT-ROUTE, D4D-BETA-NEAREST-CONTAINMENT, D4D-PAIR-POLYNOMIAL-RRT]
relations:
  - {type: verifies, target: K2471, note: "K2471（D4D-PROJ・M=m²領域Sturm根計数+帯解析・半径補題ρ²≤7/9・S∞≤0・拡大極限帯・候補5334件排除）の on-set(p_F(m²))==W*_F for ALL odd m≥3（全284面）を、完全に独立した第3の証明経路で相互検証。本itemの経路: (0)頂点ノルム4M²|v|²≤3M²+M（次数≤1・16個のt1/t2頂点は恒等tight）(1)|j*|≤J0=2 (2)beta-nearest参照（W_F内のrが全26グリッドb'≠bでδ'≤0・ambient-firstは99/284面で失敗のため参照は面ごと選択）(3)包含グリッド|b'|≤1,|j'|≤2J0+2=6 (4)ペア多項式（有理根定理+係数支配・max_M0=4796・その下は最大34奇数平方の厳密評価）。Sturm機構・u領域符号チャートとも不使用。出版後の突合せ: K2471 log.json（universal.partP.per_face 284面）と本kit log.json（universal.partP.records 284面）を正規化キー（dim・tight/sel・ソート済みW・relint↔原点∈W）で比較し、fi=56+k順序対応が全284面で成立・per-index mismatch 0/284・マルチセット差分0・relint別census（dim1:80/64・dim2:90/24・dim3:26）も一致"}
  - {type: verifies, target: K2472, note: "K2472（D4D-TRUEPROJ・u=1/m²領域符号チャート・case A/B二分法・候補殻）との相互検証で3実装体制が完成（K2471: M領域根計数・K2472: u領域符号チャート・本item: 頂点ノルム+beta-nearest+包含+ペア多項式）。K2472のcase B（88面・足がVの外・on-set=V_Fで0を含まない）と本itemの非relint分類（88面=64辺+24三角形・on-set=W_Fで0∉W_F・足はpair(原点,W[0])>0で厳密にV外）が面集合・分類・サイズで完全一致。dim≥1ではcase A⟺relint（196面）も両itemで一致"}
  - {type: verifies, target: K2469, note: "K2469出版pin（true_hist・relint spectrum {1,2,3,4,5,8}・relint per-dim {0:5:40,0:8:16,1:4:144,2:3:114,3:2:26}・census m∈{3,25}のrho²・secondary norm・f-vector・cells）と全照合。m∈{3,25}でfoot(M)==per-m最小二乗足・window on-set==W_F（284面・集合単位）の交差検証も実施"}
  - {type: uses, target: K2423, note: "56閉形式頂点（β=b₀+b₁c/M・j=κ・K2415/K2423 SYM fit）・26 relevantパターン（V₂₆・K2423 S1+S3）・(β,j)座標系を引用。頂点ノルムの帰結 |x*|≤ρ<1（ρ²=3/4+1/(4M)）はK2423 S4のrho²と同一値"}
  - {type: uses, target: K2469, note: "kitの橋渡げ部（S0〜U4: 基底直交性・26パターン・SYM fit・incidence A*M+B解析・面格子・頂点on-set {5:40,8:16}・relint on-set）はK2469（diag-d4d-face-2105z）baseを含む"}
artifacts:
  - {path: research/experiments/diag-d4d-proj-2215z-20261215/scripts/d4d_proj.js, role: verifier, note: "第3独立検証kit本体（純JS・依存なし・決定論的・BigInt Frac・float不使用・Sturm不使用・自己sha256）。77,988 bytes・sha256 0d72ff00…。4,074 checks failures=0・約6秒/run（node v22.23.5）"}
  - {path: research/experiments/diag-d4d-proj-2215z-20261215/output/log.json, role: data, note: "正本（45,284 bytes・sha256 b54d4ea6…・compact serialisation・3回実行byte-identical）。universal層（patterns・symv・incidence・faces・vertex_onsets・relint・partP（hist・ident_tight=686・tight_extra=0・max_M0=4796・J0=2・vn_zero=16・ref_nonfirst=99・inside_v=196・outside_v=88・284面のrecords）・partV）+census m∈{3,25}"}
  - {path: research/experiments/diag-d4d-proj-2215z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 98651ba2…・stderrは環境由来node [UNDICI-EHPA]警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4d-proj-2215z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（8ファイル: script・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族奇数mの真射影on-setの第3独立全称機械証明 (D4D-PROJ-2215Z)

K2471（M=m²領域・Sturm根計数）とK2472（u=1/m²領域・符号チャート）が
決着した奇数m真射影on-set定理に対し、本itemは**第3の完全に独立した
証明経路**（頂点ノルム+beta-nearest参照+包含グリッド+ペア多項式+
有理根定理・Sturm不使用）で同じ定理を再証明し、3実装相互検証を
完成させる。開発過程で旧設計の4誤りを発見・訂正した点も独立価値が
ある（訂正後の分類はK2471・K2472の出版結果と完全一致）。

## 1. 手法: 頂点ノルム+beta-nearest+包含グリッド+ペア多項式

M=m²（奇数平方・M≥9）。各面F（dim≥1・284面）の0からaff(F)への
射影足を有理関数 foot(M)=(N_β/(M·D), N_j/D) として閉形式化
（正規方程式をFrac[M]上のCramerで解く。基底はm=3の数値ambient
ランクで選択し、全奇数mでの独立性は D=det(G̃) が平方和恒等式
xᵀG̃x=|M·B0x+B1x|²+M|Kx|² で非負、かつ有理根に奇数平方≥9が
存在しないこと（有理根定理・全284面）で保証）。各26パターンの
違反多項式 V_p(M)=2b·N_β+2cN_j−D(M|b|²+c²)（次数≤8）について
V_p≡0 ⟺ pが全奇数mで足においてtightであり、**T_F==mask(F) が
厳密**（恒等tight 686 incidences・余分0）。

on-set普遍性 on-set(p_F(m²))==W_F（W_Fはm=3で読み取った整数
(b,j')タプル集合）は4段階で機械証明される:

- **(0) 頂点ノルム**: 4M²|v|²≤3M²+M（全56記号頂点・M²係数は
  |b0_i|=1/2より恒等的に消滅して次数≤1・16個のt1/t2頂点は
  恒等tight）⟹ 足は|x*|≤ρ<1・|β*_k|<1（全奇数m）。
- **(1) |j*|≤J0=2**（Nj≤J0·D かつ −Nj≤J0·D・全奇数m）。
- **(2) beta-nearest参照**: W_F内のr=(b,j)（|j|≤2）が
  δ'(b,b')=|β*−b|²−|β*−b'|²≤0 を全26グリッドb'≠bで満たす
  （M·D·δ'=M·D(|b|²−|b'|²)−2N_β·(b−b')）。**ambient-first
  メンバーは99/284面で失敗**するため、参照はWの各メンバーを
  順に試して最初に合格したものを採用（ref_nonfirst=99）。
- **(3) 包含**: r以上に近い格子点は |b'|≤1（それ以外は
  |x*−w'|²≥(2−|β*_k|)²>1>ρ²≥|x*|²≥d*²）かつ
  |j'|≤|j*|+s≤2J0+2=6（s²=(j*−j)²+Mδ'）⟹ argmin集合は
  グリッド|b'|≤1・|j'|≤6内（全奇数m）。
- **(4) ペア多項式**: グリッド内のW_F外の点は全奇数mでrより
  厳密に遠い（有理根定理+係数支配・max_M0=4796・M<M0の
  奇数平方は最大34件を正確評価・全284面で0失敗）、W_F内は
  恒等的tie ⟹ on-set==W_F。

## 2. 分類と旧設計の誤りの訂正

**旧設計の4誤り（本kit開発中に発見・訂正）**:
(a)「G_min⊆V」は偽（辺(0,16)の足はT_F超平面上にあるがVの外・
非零格子点(0,0,0,2)の胞の内部）。(b) cube lemmaは偽（辺(0,32)で
β*_1=7/12）。(c)「64辺のon-set={0}」は偽。(d)「24三角形の
on-set={0,w_H}」は偽。on-setは**格子全体**のargminであり、
最小面のrelint always集合ではない。

**訂正後の全称分類（K2471・K2472と一致）**:
- **relint（足∈relint(F)・T_F==mask(F)・他パターンは全奇数mで
  V_p<0）196面**: 80辺（W=S(F)={0}∪always・size4）+90四角
  （size3）+26 facet（size2・{0,w_F}）。
- **非relint（足はVの外・pair(原点,W[0])>0）88面**: 64辺
  （W={w}単点・16T型+48S型）+24三角形（W={w,w+(0,0,0,±2)}・
  bは単位ベクトル・両メンバーS型・w--w' bisector facet上）。
- hist {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}
  （K2469出版pin・K2471・K2472と同一値）。

## 3. K2471出版per-faceデータとの全面突合せ（出版後検証）

K2471 log.json（diag-d4d-proj-2218z・universal.partP.per_face
284面）と本kit log.json（universal.partP.records 284面）を
正規化キー（dim・tight/sel・ソート済みW・relint↔原点∈W）で
比較した: **fi=56+k の順序対応が全284面で成立し、per-index
mismatch 0/284・マルチセット差分0**（dim・tight/sel・W集合・
relint分類が全面一致）。relint別census（dim1:80/64・
dim2:90/24・dim3:26）・onset histも完全一致。これにより
D4d族奇数mの真射影on-setは3つの独立実装（K2471・K2472・
本item）で相互検証済みとなった。

## 4. Part V: Delaunay胞f-vectorの独立実装

K2469(c)と同内容（単体胞40: 重心座標関数の5×5厳密解で全31
非空部分集合が露出顔・f=(5,10,10,5)。交叉多面体胞16: 双対基底
g*_iで16 facet+80 (S,ε)顔・f=(8,24,32,16)。Euler 0・対蹠対
平均値論法）を本kit内の独立実装で再実行し、露出顔
1240+1280=2520個を要素検証。cellFvector（独立facet列挙経路）
との交差検証も一致。

## 5. エピステミックな開示

- **全称機械証明**: on-set(p_F(m²))==W_F（全284面・全奇数m≥3）・
  頂点ノルム・|j*|≤J0・beta-nearest参照・包含グリッド・ペア
  多項式・T_F==mask(F)厳密・relint/非relintのV内外判定・
  胞f-vector・cellFvector交差検証。
- **証明文（機械検証外・初等）**: 対蹠対部分集合の非proper性
  （平均値論法）・「露出顔==顔」の標準対応。
- **有限census**: m∈{3,25}でfoot(M)==per-m最小二乗足・
  window on-set==W_F（交差検証）。
- 実行: 4,074 checks failures=0（D4DPROJ_OK）・3回実行stdout
  byte-identical・log.json決定論的（compact serialisation・
  内容はpretty版と同一・正規化キーで照合済み）・約6秒/run。
- **11×11空盤はUNKNOWN（不変）**・verdicts不消費・
  check.py/build.py未実行（repo checkoutなし・開示）・
  PC到達不可（scheduled task実行）。
