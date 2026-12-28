# DEF5-D8 / DEF5-D9 法則 + V20/V21 電池 (0740z fast lane, 2026-12-28)

DEF5 系列 (κ=5) 初の 2 点同時法則化。K3621 (DEF4-D6 + V18/V19)
の NEXT を直接実行した成果。

- **DEF5-D8**: H(s-5, X, s-13)、s>=13。値関数 **par(s) = 2*(1-(s%2))**
  (κ 交互則 DEF2=parp・DEF3=par・DEF4=parp・**DEF5=par** の 4 点目、
  D8 レベルでは DEF2-D8 parp (K3601) / DEF3-D8 par (K3608) に続く
  3 番目の κ)。
- **DEF5-D9**: H(s-5, X, s-14)、s>=14。**デフォルト 1** (DEF4-D9
  K3614・DEF3-D9 K3606・DEF2-D9 K3602 と同じ default-1 構造)。

分類記法は K3593..K3621 と同一 (X 降順、r=#1s、Y=X∖1s、
mu=min(Y)、R=Y∖{2}、j=#2s、mn=min(R)、n3=#3s in R、Q=R∖3s)。

## 1. DEF5-D8 法則 (claims_def5d8.js)

- **ones** → par(s)。
- **m1** (Y=[m]): m=2→1 一様 (定義域 r>=11)。m>=3 は
  r=0→0・r=1→1・r=2→0・r=3→1・r>=4→par(s)。
  **m=3 は D8 でも特異点ではない** (D7 固有性 K3621 §5 の再確認)。
- **p2** (all 2s): r=0→0・r=3→1・他→par(s)。
- **p3** (all 3s): r=2→0・r=3→1・他→par(s)。
- **mu4/mu5** (同一法則): r=0 は mn=4→par(s)・mn>=5→0。
  r=1→1・r=2→0・r=3→1・r>=4→par(s)。
- **mu3** (j=0, |R|>=2): r=0 は n3=1→1・Q=[4] (|Q|=1, Q[0]=4)→1・
  他→par(s)。r=1→par(s)・r=2→0・r=3→1・r>=4→par(s)。
- **mu2** (min=2, mixed): r=0 は j=1 & mn>=4→1・j=1 & mn=3→par(s)・
  j>=2→0。r=1 は j=1→0・R=[3]→0・他→par(s)。
  r=2→par(s)・r=3→1・r>=4→par(s)。

## 2. DEF5-D9 法則 (claims_def5d9.js)

デフォルト 1、例外値 par(s) (DEF3-D9 と同じ値関数・DEF4-D9 の
parp と 0<->2 反転)。

- **ones** → 1 一様。
- **m1**: m=2→1 (r>=12)・m=3→0 (r>=11、**D9 特異点**)・
  m>=4 は r=1,3→0 / r=0,2,>=4→1。
- **p2** (j>=2): j=2→0 (r>=10)。j>=3 は r=1/2/3→0・r=0・r>=4→1。
- **p3**: r=3→0・他→1。
- **mu4** (j=0): r=0 は mn=4 & R=[4^k]→0・mn=4 他→par(s)・
  mn>=5→1。r=1 は mn=4→par(s)・mn>=5→0。r=2→1・r=3→0・r>=4→1。
- **mu3** (j=0, |R|>=2): r=0 は n3=1: min(Q)=4→par(s)・min(Q)>=5→0。
  n3>=2: Q=[4,4]→par(s)・Q=[5] (|Q|=1)→par(s)・他→1。
  r=1→1・r=2→1・r=3→0・r>=4→1。
- **mu2**: r=0 は j=1: mn=3→1・mn=4→par(s)・mn>=5→0。j>=2→1。
  r=1 は j=1→1・j>=2: R=[4]→1・R=[3,3]→1・他→par(s)。
  r=2→par(s)・r=3→par(s)・r>=4→1。

mu3 r=0 の tight set {[4,4],[5]} は DEF3-D9 (K3606) / DEF4-D9
(K3614) の {[5],[4,4]} と同一 (値関数 par は DEF3-D9 と一致)。
mu2 r=1 の tight set {[4],[3,3]} も DEF3-D9/K3614 と同一。
**D9 の tight set は κ を通じて保存** (K3614 構造観察の κ=5 での
3 点目の確認)。

## 3. 検証 (両法則とも)

| 検証 | DEF5-D8 | DEF5-D9 |
|---|---|---|
| census | s=13..24: 7,066 bad=0 | s=14..24: 6,965 bad=0 |
| OOS | s=25..30: 21,291 bad=0 | s=25..30: 21,291 bad=0 |
| far-OOS | s=31..34: 37,644 bad=0 (27/27 chunk) | s=31..34: 37,644 bad=0 (27/27 chunk) |
| 合計 | **66,001 族 engine bad=0 (envelope s<=34)** | **65,900 族 engine bad=0 (envelope s<=34)** |
| TAMPER | 37/37 (s=13..28 in-process 18,188 行) | 47/47 (s=14..28 in-process 18,087 行) |
| Py xcheck | 7,066 badClaim=0 badEngineVsJS=0 (三重) | 6,965 badClaim=0 badEngineVsJS=0 (三重) |

TAMPER は全分岐の単独ミューテーション検出に加え、例外拡張
ミューテーション (D8: Q=[4]→[5] 拡張・R=[3]→mn=3 全般/R=[5] 拡張。
D9: [4^k]→mn=4 全般・Q=[4,4]/[5]→Q=[4]・R=[4]→[5]・R=[3,3]→[k,3]・
min(Q)=4→5) もすべて検出。

## 4. V20 電池: DEF4-D8 が 7 本目の完全 chain (主成果)

def4d8 = mex{A子 def4d7claim (K3619)、B子 def4d6claim (K3621)、
C子 1^def5d8claim (NEW、ゲート s>=13)} が s=12..30 (28,434) で
engine H(s-4,X,s-12) とも K3613 def4d8claim 正典とも 0 不一致。
→ K3621 V18 の C子 closure。**DEF4-D8 縦還元は 3 子すべて
claim-only の 7 本目の完全 chain** (DEF2-D9/D8/D7/D6・
DEF3-D9・DEF3-D8 に次ぐ。K3622 (07:35:54Z) が DEF2-D6 を
6 本目として先行出版、本 kit 出版時検出して序数調整)。

## 5. V21 電池: DEF4-D9 が 8 本目の完全 chain

def4d9 = mex{A子 def4d8claim (K3613)、B子 def4d7claim (K3619)、
C子 1^def5d9claim (NEW、ゲート s>=14)} が s=13..30 (28,357) で
engine H(s-4,X,s-13) とも K3614 def4d9claim 正典とも 0 不一致。
→ K3619 V16 の C子 closure。**DEF4-D9 縦還元は 8 本目の完全
chain**。5 個の独立法則 (K3613/K3619/K3621/DEF5-D8/DEF5-D9) が
単一 mex で整合。

## 6. 構造観察 (定理ではない)

- κ 交互則: 値関数は DEF2=parp・DEF3=par・DEF4=parp・DEF5=par。
  DEF5-D8 はこの 4 点目で、D8 レベルで 3 κ が揃った初の D。
- m1 m=3 特異点の D 依存: D6 なし (K3621)・D7 あり (κ 非依存)・
  D8 なし (本 kit、DEF5-D8 で κ=5 でも確認)・D9 あり
  (DEF2/3/4/5-D9 すべて m=3→0/1 方向の特異点)。
- mn=4 の par 層が κ=5 系列の mu4/mu2/mu3 (D8・D9 両方) に
  共通して現れる (mn=4→par(s)、mn>=5 は別値)。κ<=4 では
  見られなかった κ=5 固有の構造候補。
- D9 tight set {[5],[4,4]} (mu3) と {[4],[3,3]} (mu2) は
  κ=2,3,4,5 で保存 (値関数のみ κ 交互)。

## 7. STATUS / NEXT

STATUS: 全称定理ではなく機械検証済み予想 (両法則 envelope
s<=34、V20/V21 電池 envelope s<=30)。

NEXT:
- DEF5-D7 (H(s-5,X,s-12), s>=12) 法則化 → V19 B子... ではなく
  DEF4-D7 の残 C子 closure (K3621 V19 の C子 engine 依存を
  claim 化) → DEF4-D7 も完全 chain 化
- DEF5-D10 (H(s-5,X,s-15), s>=15) 法則化 → DEF4-D10 (未法則化)
  の C子に接続
- DEF4-D5 (H(s-4,X,s-9), s>=9) 法則化 → V19 B子 closure
- 完全 chain は現在 8 本: DEF2-D9/D8/D7/D6・DEF3-D9/D8・
  DEF4-D8/D9 (K3622 で DEF2-D6 も完全 chain 化済み)。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending
scratch・WIN/LOSS adjudication は chain owner 専権・
check.py/build.py 未実行 (scheduled task, PC 到達不可)。
