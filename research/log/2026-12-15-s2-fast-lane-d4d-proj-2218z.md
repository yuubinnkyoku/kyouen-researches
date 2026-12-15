# 2026-12-15：D4d族奇数mの真射影on-set全称決定 (D4D-PROJ) — K2469(a)(c)決着・on-set(p_F(m²))==W*_F for ALL odd m≥3・relint帰属M非依存・胞f-vector明示証明

開始時状況: K2469（D4D-FACE・21:18Z出版）の次課題(a)「真射影統計の
全称化」と(c)「Delaunay胞f-vectorの明示的組合せ証明のkit内実装」が
fastレーンの残課題。K2427（D4D-PARITY・21:30Z）が偶数側と奇数直交
既約性を決着済みで、奇数側の残る全称課題はこの2点のみ。

## 成果1: 記号射影足によるon-set普遍性の全称機械証明

射影足p_F(M)=P/(2Δ)（Cramer・Frac多項式・r=1 facetは直接構成）を
M多項式で閉形式化し、3段階で on-set(p_F(m²))==W*_F（全284面・
全奇数m≥3）を機械証明:

1. **半径補題** ρ²(M)≤7/9 on [9,∞)（Sturm・全284面）⟹ on-set⊆window
   （|w'|≤2ρ<2）・β'∈{−1,0,1}³。これが候補列挙の健全性の鍵。
2. **W*⊆on-set**: tie多項式Num≡0（恒等・754メンバー・M>0普遍tight）。
3. **on-set⊆W***: S∞≤0（全7668ペア）・有界ペア6950件はH_num根ゼロ
   （Sturm）で帯空・尾ペア718件は拡大極限帯（ε₁+√(H∞+ε_A+ε₂)・
   M₀=max(9,⌈2C/lc⌉+1)・実測M₀=9）の候補5334件全てNum>0（Sturm）。

## 成果2: relint帰属のM非依存性と分類確定

⟸（機械）: W*=={0}∪always(F)の196面でrel\S(F)各wの制約多項式
G_w>0 on [9,∞)（Sturm）。⟹（証明文3行）: 平均値論法。よって
relint帰属はM非依存で **relint 196面（80辺+90四角+26 facet）・
非relint 88面（64辺+24三角形）** が確定。真射影統計
{1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26} が全称確定
（K2469の12値census・pinと同一値・12値censusで相互検証も一致）。

## 成果3: Delaunay胞f-vectorの明示的組合せ証明

単体40: 重心座標φ_i（5×5厳密解）で全31非空部分集合が露出顔
（u_T argmin==T・要素検証）。交叉16: λ=G⁻¹(x−c)で16 facet+80 (S,ε)顔
（要素検証）・対蹠対部分集合は平均値論法で非proper。f=(5,10,10,5)/
(8,24,32,16)・Euler 0・独立cellFvector交差検証一致。

## 実装上の発見（記録価値あり）

1. **ε_Aの取り込み**: 拡大帯の上界でH(M)≤H∞+ε₂だけでは不十分で、
   (j₀−j_p)²項の偏差 |(j₀−j_p)²−(j₀−q∞)²|≤ε₁(2|j₀|+2|q∞|+ε₁)
   をε_Aとして明示的に足す必要があった（初回実装で漏れ・音の健全性
   に関わる修正）。
2. **恒等ゼロ多項式の次数**: b=(0,0,0),c=±2の2 facet（fi=320/321）は
   Δが定数（deg 0）になりJres・N2が恒等ゼロ。「deg<dd」判定は
   ゼロ多項式で偽になるためisZeroPolyで明示許容。
3. **Fracの `.map(F)` 誤り**: Array.map(F)はindexが第2引数（分母）に
   入りdiv0/BigInt変換エラーになる。`.map(x=>F(x))`必須。
4. **交叉多面体のλ**: x−c=Σλ_ig_iは成分方程式（転置行列）で解く。
   行ベクトルのまま解くと双対座標になる（初回実装でargmax検証が
   全滅し発見）。
5. **det4numはNumber用**: baseのdet4numは`*`/`−`演算子で書かれており
   Frac行列には使えない。Frac用det4fracを別実装。

## 検証

41,938 checks failures=0（D4DPROJ_OK）・3回実行stdout byte-identical
（sha256 a5c764c3…）・log.json決定論的（117,175 bytes・sha256 31a8adbd…）。
stderrは環境由来node警告のみ（PIDはrunごとに異なる）。約16秒。
純JS・依存なし・BigInt Frac・float不使用・自己sha256。

## エピステミック

11×11空盤はUNKNOWN（不変）。verdicts不消費。check.py/build.py未実行
（repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。
relint⟹方向と対蹠対非proper性は初等証明文（機械検証外・README記述）。
