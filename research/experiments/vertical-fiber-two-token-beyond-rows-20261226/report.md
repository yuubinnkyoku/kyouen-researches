# fit鎖恒等式のbeyond行ケース: 場合分析証明 (K3503 定理7)

- 実験: vertical-fiber-two-token-beyond-rows-20261226 (2026-12-26、高速レーン)
- 対象: 2トークン残余ゲーム H(R;(x,y);z) の fit鎖恒等式 mex{A,B,C} = body_y(z,x,R)、
  beyond行 d = x-z >= y+2 (tail領域・tail境界行を含む全R)
- 前段: K3503 定理1..6 (merge領域・対角行・ラダー行・band行・上側tail領域、addendum 1-4)

## 0. 結果

- beyond行 (d>=f+2) の一般閉形式 descrBeyondGen を導出した。普遍性: 値は (zp, off, x)
  のみで決まり、行番号 d は x=z+d を通じてのみ入る。実ボディとの照合
  f=0..16・d=f+2..f+14・z=0..60 計1,954,745点 bad 0。
- 恒等式を記述子レベルで全パラメータについて場合分析で証明した (定理7):
  d>=y+3 は zp×X(=x+y)偶奇の4ゾーン表、d=y+2 は子Aがband行で2ゾーン表
  (X=z+2y+2 の偶奇が zp と一致するため2表のみ)、z=0サブケース、R=1はR'=0補題。
- 合流ケースなし (x=z+d>=y+2>y)。tail領域・tail境界行はゾーン表内で処理され、
  tail則 (K3487) には依らない (記述子のtail節はtail値 (x+f) mod 2 と一致)。
- 機械確認: 記述子レベル y=1..25・d=y+2..y+12 計962,500点 bad 0、
  実ボディend-to-end y=1..12・d=y+2..y+6 計287,820点 bad 0。
- これで全行クラス (merge・対角・ラダー y>=3・band・beyond) が証明済み。y>=3では
  fit鎖恒等式が全行・全R>=1で記述子レベルで証明完了。K3502に残るのは
  y=1/y=2のラダー行 (有限確認済み) のみ。
- 11x11 UNKNOWN、verdicts not consumed、adoption-pending (変更なし)。

## 1. 設定と子の構造

H(R;(x,y);z): y>=1, x>=y, z>=0, R>=1。d=x-z、off=R-z、zp=z mod 2、X=x+y。
beyond行: d>=y+2、x=z+d>=y+2>y (合流なし)。z=0 は zp=0 のみ (x=d)。
X = z+d+y。d>=y+3 では X>=2y+3、d=y+2 では X=z+2y+2。

子 (fit鎖):
- A = body_y(z, x-1, R-1): 族y行 d-1。d=y+2 ではband行 (descrBand)、
  d>=y+3 ではbeyond行 (descrBeyondGen)。X_A = X-1。
- B = body_{y-1}(z, x, R-1): 族y-1行 d (beyond行)。X_B = X-1。
- C = 1^body_y(z-1, x, R-1): 族y行 d+1 zp反転 (beyond行)。X_C = X。

## 2. beyond行の一般閉形式 descrBeyondGen (普遍性)

族 f、zp、off、x に対し、d>=f+2 の全行で descrBeyondGen(f,zp,off,x):

- T: T-ladder (off<=zp-1 かつ par(off+zp)=1) または off = 2f+(1-zp) → 2
  (zp=1: 単点 off=2f、zp=0: 単点 off=2f+1)
- P: bk(off,f) → 1、off偶 ∈ [2f+2, x+f] → 1 (x+f奇なら実効上限 x+f-1)、
  x+f奇 かつ off >= x+f+1 → 1 (tail、tail値 (x+f) mod 2 = 1)
- それ以外 0

導出: K3490ボディの d>=Y+2 分岐 (makeOdd/makeEven の inT/inP) に族fとして現れる形。
d>=Y+2 では pin の op=(d+3Y)/2 > 2Y で現れず、T はラダー+単点のみ。P は
bk・帯・tailで、帯上限とtail可視性はどちらも par(x+f) で決まる: x+f偶なら帯は x+f
まででtail値 0 はデフォルトと一致、x+f奇なら帯は x+f-1 まででtail値 1 が
off>=x+f+1 に現れる。d が値に影響するのは x=z+d のみ (普遍性)。
追記4の descrBeyond は d=f+2 の特例 (zp=1: x+f=z+2f+2奇→帯 x+f-1+tail、
zp=0: x+f偶→帯 x+f、tailなし) と一致する。

検証: descrBeyondGen vs 実ボディ、f=0..16、d=f+2..f+14、z=0..60、
R=0..x+z+f+60、計1,954,745点 bad 0 (d非依存性の直接検証を兼ねる)。

補題 (R'=0整合): descrBeyondGen は R'=0 (off'=-z') で 0 を返す
(zp=1: par(-z'+1)=0、zp=0: -z'偶 で T-ladder 不成立、bk・帯は off>=1 を要求。
単点 off'=2f+(1-zp)>=0 と off'=-z'<=0 の一致は f=0・zp=1・z'=0 のときだけだが
zp=1→z'奇>=1 で排除)。ゾーン表は R=1 まで成立。

## 3. 定理7 (beyond行)

y>=1、z>=0、x>=y、R>=1、d=x-z>=y+2 に対して、
mex{A,B,C} = descrBeyondGen(y,zp,off,x) が成立する
(A=族y行d-1: d=y+2では descrBand(y,zp,off-1,x-1)、d>=y+3では
descrBeyondGen(y,zp,off-1,x-1)、B=descrBeyondGen(y-1,zp,off-1,x)、
C=1^descrBeyondGen(y,1-zp,off,x)、z=0でC不在)。

系: descrBeyondGen・descrBand が実ボディと一致する限り
(f<=16・f<=15で直接照合 bad 0、band行は定理6系)、実ボディでもbeyond行の恒等式が
成立する (y<=12はend-to-end censusで直接確認済み)。

## 4. 証明

記法: 行は (zp, off, X)、A/Bは (zp, off-1, X-1)、Cは (1-zp, off, X)。
ゾーンは off の範囲で分割する。空ゾーンは可欠。

### 4.1 zp=1, X奇 (d>=y+3; X>=2y+5)

body: off偶<=0→2 (Tl) | off=2y→2 (単点) | off奇∈[1,2y-1]→1 (bk) | off偶∈[2y+2,X-1]→1 (帯) | off>=X+1→1 (tail) | else 0
A (beyond, off-1, X-1偶): off奇<=1→2 | off=2y+1→2 (単点) | off偶∈[2,2y]→1 (bk) | off奇∈[2y+3,X]→1 (帯) | else 0
B (beyond(y-1), off-1, X-1偶): off奇<=1→2 | off=2y-1→2 (単点) | off偶∈[2,2y-2]→1 (bk) | off奇∈[2y+1,X]→1 (帯) | else 0
C (1^beyond zp0, off, X奇): off奇<=-1→3 | off=2y+1→3 (単点) | off奇∈[1,2y-1]→0 (bk) | off偶∈[2y+2,X-1]→0 (帯) | off>=X+1→0 (tail) | else 1

ゾーン表:
- Z1 off偶<=0: {0,0,1}→2✓
- Z2 off奇<=-1: {2,2,3}→0✓
- Z3 off=1: {2,2,0}→1✓
- Z4a off奇∈[3,2y-3]: {0,0,0}→1✓
- Z4b off=2y-1: {0,2,0}→1✓ (B単点)
- Z5a off偶∈[2,2y-2]: {1,1,1}→0✓
- Z5b off=2y: {1,0,1}→2✓ (行単点、B外れ)
- Z6 off=2y+1: {2,1,3}→0✓ (A単点 off_A=2y とC単点が同点、B帯1)
- Z7 off奇∈[2y+3,X]: {1,1,1}→0✓
- Z8 off偶∈[2y+2,X-1]: {0,0,0}→1✓ (行帯)
- Z9 off>=X+1: {0,0,0}→1✓ (行tail)

### 4.2 zp=1, X偶 (d>=y+3; X>=2y+4)

body: off偶<=0→2 | off=2y→2 | off奇∈[1,2y-1]→1 (bk) | off偶∈[2y+2,X]→1 (帯) | else 0 (tailなし)
A (off-1, X-1奇): off奇<=1→2 | off=2y+1→2 (単点) | off偶∈[2,2y]→1 | off奇∈[2y+3,X]→1 (帯) | off>=X+1→1 (tail) | else 0
B (beyond(y-1), off-1, X-1奇): off奇<=1→2 | off=2y-1→2 (単点) | off偶∈[2,2y-2]→1 | off奇∈[2y+1,X]→1 (帯) | off>=X+1→1 (tail) | else 0
C (1^beyond zp0, off, X偶): off奇<=-1→3 | off=2y+1→3 (単点) | off奇∈[1,2y-1]→0 | off偶∈[2y+2,X]→0 (帯) | else 1 (tailなし)

ゾーン表:
- Z1 off偶<=0: {0,0,1}→2✓
- Z2 off奇<=-1: {2,2,3}→0✓
- Z3 off=1: {2,2,0}→1✓
- Z4a off奇∈[3,2y-3]: {0,0,0}→1✓
- Z4b off=2y-1: {0,2,0}→1✓ (B単点)
- Z5a off偶∈[2,2y-2]: {1,1,1}→0✓
- Z5b off=2y: {1,0,1}→2✓ (行単点)
- Z6 off=2y+1: {2,1,3}→0✓ (A・C単点同点)
- Z7 off奇∈[2y+3,X-1]: {1,1,1}→0✓
- Z8 off偶∈[2y+2,X]: {0,0,0}→1✓ (行帯)
- Z9 off>=X+1: {1,1,1}→0✓ (行=0、A/B tail・C外れで1)

### 4.3 zp=0, X奇 (d>=y+3; X>=2y+3)

body: off奇<=-1→2 (Tl) | off=2y+1→2 (単点) | off奇∈[1,2y-1]→1 (bk) | off偶∈[2y+2,X-1]→1 (帯) | off>=X+1→1 (tail) | else 0
A (off-1, X-1偶): off偶<=0→2 | off=2y+2→2 (単点) | off偶∈[2,2y]→1 (bk) | off奇∈[2y+3,X]→1 (帯) | else 0 (tailなし)
B (beyond(y-1), off-1, X-1偶): off偶<=0→2 | off=2y→2 (単点) | off偶∈[2,2y-2]→1 | off奇∈[2y+1,X]→1 (帯) | else 0
C (1^beyond zp1, off, X奇): off偶<=0→3 | off=2y→3 (単点) | off奇∈[1,2y-1]→0 | off偶∈[2y+2,X-1]→0 (帯) | off>=X+1→0 (tail) | else 1

ゾーン表:
- Z1 off奇<=-1: {0,0,1}→2✓ (行Tl)
- Z2 off偶<=0: {2,2,3}→0✓
- Z3 off奇∈[1,2y-1]: {0,0,0}→1✓ (行bk)
- Z4a off偶∈[2,2y-2]: {1,1,1}→0✓
- Z4b off=2y: {1,2,3}→0✓ (B単点・C単点が同点、A bk)
- Z5 off=2y+1: {0,1,1}→2✓ (行単点、B帯)
- Z6 off奇∈[2y+3,X]: {1,1,1}→0✓
- Z7 off偶∈[2y+2,X-1]: {0,0,0}→1✓ (行帯)
- Z8 off>=X+1: {0,0,0}→1✓ (行tail)

### 4.4 zp=0, X偶 (d>=y+3; X>=2y+4)

body: off奇<=-1→2 | off=2y+1→2 | off奇∈[1,2y-1]→1 (bk) | off偶∈[2y+2,X]→1 (帯) | else 0 (tailなし)
A (off-1, X-1奇): off偶<=0→2 | off=2y+2→2 (単点) | off偶∈[2,2y]→1 | off奇∈[2y+3,X-1]→1 (帯) | off>=X+1→1 (tail) | else 0
B (beyond(y-1), off-1, X-1奇): off偶<=0→2 | off=2y→2 (単点) | off偶∈[2,2y-2]→1 | off奇∈[2y+1,X-1]→1 (帯) | off>=X+1→1 (tail) | else 0
C (1^beyond zp1, off, X偶): off偶<=0→3 | off=2y→3 (単点) | off奇∈[1,2y-1]→0 | off偶∈[2y+2,X]→0 (帯) | else 1 (tailなし)

ゾーン表:
- Z1 off奇<=-1: {0,0,1}→2✓
- Z2 off偶<=0: {2,2,3}→0✓
- Z3 off奇∈[1,2y-1]: {0,0,0}→1✓
- Z4 off偶∈[2,2y-2]: {1,1,1}→0✓
- Z5 off=2y: {1,2,3}→0✓ (B・C単点が同点)
- Z6 off=2y+1: {0,1,1}→2✓ (行単点、B帯)
- Z7 off奇∈[2y+3,X-1]: {1,1,1}→0✓
- Z8 off偶∈[2y+2,X]: {0,0,0}→1✓ (行帯)
- Z9 off>=X+1: {1,1,1}→0✓ (行=0、A/B tail)

### 4.5 d=y+2 (A=band行; X=z+2y+2 で zp=1→X奇、zp=0→X偶 のみが現れる)

zp=1 (X奇>=2y+3):
body: 4.1と同じ。B・C: 4.1と同じ。
A (band(y,zp1,off-1,x-1), X_A=X-1偶): off奇<=1→2 (Tl) | off奇∈[2y+1,X]→2 (T帯) | off偶∈[2,2y]→1 (bk) | else 0
- Z1 off偶<=0: {0,0,1}→2✓
- Z2 off奇<=-1: {2,2,3}→0✓
- Z3 off=1: {2,2,0}→1✓
- Z4a off奇∈[3,2y-3]: {0,0,0}→1✓
- Z4b off=2y-1: {0,2,0}→1✓ (B単点)
- Z5a off偶∈[2,2y-2]: {1,1,1}→0✓
- Z5b off=2y: {1,0,1}→2✓ (行単点)
- Z6a off=2y+1: {2,1,3}→0✓ (A T帯・C単点、B帯)
- Z6b off奇∈[2y+3,X]: {2,1,1}→0✓ (A T帯)
- Z7 off偶∈[2y+2,X-1]: {0,0,0}→1✓ (行帯)
- Z8 off>=X+1: {0,0,0}→1✓ (行tail)

zp=0 (X偶>=2y+2):
body: 4.4と同じ。B・C: 4.4と同じ。
A (band(y,zp0,off-1,x-1), X_A=X-1奇): off偶<=0→2 (Tl) | off偶∈[2y+2,X]→2 (T帯) | off偶∈[2,2y]→1 (bk) | off奇∈[2y+3,X-1]→1 (帯) | off>=X+1→1 (tail) | else 0
- Z1 off奇<=-1: {0,0,1}→2✓
- Z2 off偶<=0: {2,2,3}→0✓
- Z3 off奇∈[1,2y-1]: {0,0,0}→1✓
- Z4a off偶∈[2,2y-2]: {1,1,1}→0✓
- Z4b off=2y: {1,2,3}→0✓ (B・C単点が同点)
- Z5 off=2y+1: {0,1,1}→2✓ (行単点、B帯)
- Z6 off奇∈[2y+3,X-1]: {1,1,1}→0✓ (A帯・B帯)
- Z7 off偶∈[2y+2,X]: {2,0,0}→1✓ (行帯、A T帯が2)
- Z8 off>=X+1: {1,1,1}→0✓ (行=0、A/B tail)

### 4.6 z=0 (zp=0、C不在、off>=1)

d>=y+3: 4.3/4.4 のゾーンで mex{A,B} を確認:
- X奇: Z3 {0,0}→1✓ | Z4a {1,1}→0✓ | Z4b {1,2}→0✓ | Z5 {0,1}→2✓ | Z6 {1,1}→0✓ | Z7 {0,0}→1✓ | Z8 {0,0}→1✓
- X偶: Z3 {0,0}→1✓ | Z4 {1,1}→0✓ | Z5 {1,2}→0✓ | Z6 {0,1}→2✓ | Z7 {1,1}→0✓ | Z8 {0,0}→1✓ | Z9 {1,1}→0✓
d=y+2 (X=2y+2偶): 4.5 zp=0 のゾーンで mex{A,B}:
- Z3 {0,0}→1✓ | Z4a {1,1}→0✓ | Z4b {1,2}→0✓ | Z5 {0,1}→2✓ | Z6 {1,1}→0✓ | Z7 {2,0}→1✓ | Z8 {1,1}→0✓

### 4.7 R=1

R=1 (off=1-z) では子が R'=0 を参照するが、補題 (R'=0整合) により
descrBeyondGen・descrBand は 0 を返し H(0)=0 と整合する (C=1^0=1)。
ゾーン表は off=1-z から修正なしで成立 (機械確認も off=1-z から bad 0)。

## 5. 機械確認 (TSサンドボックス、決定性、手証明と独立の実装)

1. descrBeyondGen vs 実ボディ: f=0..16、d=f+2..f+14、z=0..60、R=0..x+z+f+60、
   計1,954,745点 bad 0 (d非依存性の直接検証を兼ねる)。
2. beyond行恒等式 (記述子ベース): y=1..25、d=y+2..y+12、両zp、
   z∈{0,1,10,11,30,31,60,61,100,101}偶奇調整、off=1-z..x+y+60、計962,500点 bad 0。
3. beyond行恒等式 (実ボディで子を評価、end-to-end): y=1..12、d=y+2..y+6、
   z=0..40、R=1..x+z+y+60、計287,820点 bad 0。
4. R'=0補題: f=0..10・両zp・z偶奇調整 計462点 bad 0。
5. 事前チェック (導出段階): descrBeyondGen vs 実ボディ f=0..10・d=f+2..f+10 計641,223点、
   記述子ベース恒等式 y=1..15・d=y+2..y+8 計154,980点、すべて bad 0。

## 6. 限界・次の課題

- 定理7は記述子レベルの全称証明。実ボディへの換算は descrBeyondGen=body・
  descrBand=body の機械確認 (上記1) を経由する。y<=12 はend-to-endでも直接確認済み。
- これでy>=3では全行・全Rで恒等式が証明済み。残るのは y=1/y=2 のラダー行
  (y=1: d∈[0,1]、y=2: d∈[-1,2]) のゾーン表化のみ (実ボディend-to-endの機械確認は
  済み、有限)。K3502 (全y>=1予想) 完了の最後のピース。
- 11x11 UNKNOWN、verdicts not consumed、adoption-pending (変更なし)。

## 7. ファイル

- verify_beyond_rows.js: 上記チェックのnode移植版 (実ボディ makeOdd/makeEven つき、
  自己完結)。公開時点でネイティブ未実行 (軽量環境制約)。
- output/audit.json: 機械確認の実測値正本。
