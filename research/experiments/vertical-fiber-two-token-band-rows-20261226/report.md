# fit鎖恒等式のband行ケース: 場合分析証明 (K3503 定理6)

- 実験: vertical-fiber-two-token-band-rows-20261226 (2026-12-26、高速レーン)
- 対象: 2トークン残余ゲーム H(R;(x,y);z) の fit鎖恒等式 mex{A,B,C} = body_y(z,x,R)、
  band行 d = x-z = y+1 (tail境界行 R=x+z+y+1 を含む)
- 前段: K3503 定理1..5 (merge領域・対角行・ラダー行・上側tail領域、addendum 1-3)

## 0. 結果

- band行の子は A=族y頂行 (T1/T2、定理5で既知)・B=族y-1のbeyond行 (d=(y-1)+2)・
  C=1^族yのbeyond行 (d=y+2)。beyond行 (d=f+2) の閉形式 descrBeyond を
  K3490ボディの d>=Y+2 分岐から導出し、実ボディと照合した (f=0..14、268,155点 bad 0)。
- 恒等式を記述子レベルで全パラメータについて場合分析で証明した (定理6):
  zp=1 11ゾーン + zp=0 8ゾーン + z=0サブケース。合流ケースなし (x=z+y+1>y)。
- tail境界行 R=x+z+y+1 (off=x+y+1) はゾーン Z10/W8 の中で処理され、
  tail則 (K3487) には依らない。これでtail境界行の帰属が確定した。
- 機械確認: 記述子レベル y=1..40 計127,360点 bad 0、実ボディend-to-end y=1..25
  計224,175点 bad 0、band記述子 vs 実ボディ f=1..15 計191,970点 bad 0。
- これで d<=y+1 の全行と上側tailで恒等式が証明済み。残る本体はbeyond行
  (d>=y+2、R<=x+z+y+1 のpre-tail領域) のみ。
- 11x11 UNKNOWN、verdicts not consumed、adoption-pending (変更なし)。

## 1. 設定と子の構造

H(R;(x,y);z): y>=1, x>=y, z>=0, R>=1。d=x-z、off=R-z、zp=z mod 2。
band行: d=y+1、x=z+y+1>=y+1>y (合流なし)。z=0 は zp=0 のみ (x=y+1)。
x+y = z+2y+1: zp=1 (z奇) で偶、zp=0 (z偶) で奇。band行のtail値は (x+y) mod 2 = 1-zp
(zp=1ではtailが現れず、zp=0でのみ値1として現れる)。

子 (fit鎖):
- A = body_y(z, x-1, R-1): 族yの頂行 (d-1=y)。T1/T2 の閉形式 (定理5)。
- B = body_{y-1}(z, x, R-1): 族y-1、行 d=y+1=(y-1)+2、off-1。beyond行。
- C = 1^body_y(z-1, x, R-1): 族y、zp反転、行 d+1=y+2、off。beyond行。

## 2. beyond行 (d=f+2) の記述子 descrBeyond

族 f、zp、off、x に対し descrBeyond(f,zp,off,x):

- T: T-ladder (off<=zp-1 かつ par(off+zp)=1) または off = 2f+(1-zp) → 2
  (zp=1: 単点 off=2f、zp=0: 単点 off=2f+1)
- P: bk(off,f) → 1、off偶 ∈ [2f+2, up] → 1、zp=1 で off >= x+f+1 → 1 (tail)
  ただし up = (f奇 かつ zp=1) ? x+f-1 : x+f
- それ以外 0

導出: K3490ボディの d>=Y+2 分岐 (makeOdd/makeEven の inT/inP) に族f・行 d=f+2 として
現れる形。beyond行のtail値は (x+f) mod 2 = z mod 2 = zp で、zp=1では1 (tailとして現れ)、
zp=0では0 (デフォルト値と一致) のためtailは現れない。
注意: f奇数・zp=0 のP帯上限は x+f (bandBase) で x+f-1 (bandInt) ではない
(初回導出で取り違えてf奇数に41点ずつの不一致が出たが、実ボディ照合で即座に検出・修正)。

検証: descrBeyond vs 実ボディ (makeOdd/makeEven)、f=0..14、z=0..100、
R=0..x+z+f+60、計268,155点 bad 0 (f=0 も含む。族0はy=1のband行のB子に必要)。

補題 (R'=0整合): descrBeyond は R'=0 (off'=-z') で 0 を返す
(T-ladder のパリティ不成立、bk・帯・単点は off>=1 を要求)。ゾーン表は R=1 まで成立。

## 3. 定理6 (band行)

y>=1、z>=0、x>=y、R>=1、d=x-z=y+1 に対して、
mex{A,B,C} = descrFam(y,zp,y+1,off,x) が成立する
(A=頂行記述子、B=descrBeyond(y-1,zp,off-1,x)、C=1^descrBeyond(y,1-zp,off,x)、
z=0でC不在。行の値はband記述子 descrFam の d=f+1 分岐)。

系: descrFam・descrBeyond が実ボディと一致する限り (band形 f=1..15 直接照合
191,970点 bad 0、beyond形 f=0..14 268,155点 bad 0、頂行は定理5系)、
実ボディでもband行の恒等式が成立する (y<=25 はend-to-end censusで直接確認済み)。

## 4. 証明

### 4.1 zp=1 (z奇>=1、x+y偶、x+y>=2y+2、C常在)

body (band zp=1): off偶<=0→2 (Tl) | off奇<=-1→0 | off奇∈[1,2y-1]→1 (bk) |
  off偶∈[2y,x+y]→2 (T帯) | それ以外0
A (頂行T1、off-1): off奇<=1→2 | off偶∈[2,2y]→1 | off奇∈[3,2y-1]→0 |
  off=2y+1→2 (pin) | off>=2y+2→1
B (beyond(y-1)、off-1): off奇<=1→2 (Tl) | off=2y-1→2 (T点) |
  off偶∈[2,2y-2]→1 (bk) | off奇∈[2y+1,x+y]→1 (帯) | off>=x+y+1→1 (tail) | else 0
C (1^beyond(y)、off): off偶<=0→3 (Tl) | off=2y+1→3 (T点) |
  off奇∈[1,2y-1]→0 (bk) | off偶∈[2y+2,x+y]→0 (帯) | else 1

ゾーン表 (x+y偶):
- Z1 off偶<=0: {0,0,1}→2✓
- Z2 off奇<=-1: {2,2,3}→0✓
- Z3 off=1: {2,2,0}→1✓
- Z4 off奇∈[3,2y-1]: {0,0,0}→1✓
- Z5 off偶∈[2,2y-2]: {1,1,1}→0✓
- Z6 off=2y: {1,0,1}→2✓
- Z7 off=2y+1: {2,1,3}→0✓ (Aの頂行pin op=2y とCのbeyond T点が同点、Bが1)
- Z8 off奇∈[2y+3,x+y-1]: {1,1,1}→0✓
- Z9 off偶∈[2y+2,x+y]: {1,0,0}→2✓
- Z10 off=x+y+1 (tail境界行): {1,1,1}→0✓
- Z11 off>=x+y+2: {1,1,1}→0✓
空ゾーン (x+yが小さい場合) は可欠。y=1 でも各範囲は退化するだけで矛盾しない
(機械確認 y=1..40 bad 0)。

### 4.2 zp=0 (z偶>=0、x+y奇、z=0のときC不在)

body (band zp=0): off奇<=-1→2 (Tl) | off偶<=0→0 | off奇∈[1,2y-1]→1 (bk) |
  off奇∈[2y+1,x+y]→2 (T帯) | off偶∈[2y+2,x+y-1]→1 (P帯) | off>=x+y+1→1 (tail) |
  それ以外0
A (頂行T2、off-1): off偶<=0→2 | off奇<=1→0 | off偶∈[2,2y]→1 | else 0 (pinなし)
B (beyond(y-1)、off-1): off偶<=0→2 (Tl) | off偶∈[2,2y-2]→1 (bk) |
  off=2y→2 (T点) | off奇∈[2y+1,x+y]→1 (帯) | else 0 (tailなし)
C (1^beyond(y)、off): off偶<=0→3 (Tl) | off=2y→3 (T点) |
  off奇∈[1,2y-1]→0 (bk) | off偶∈[2y+2,up_C]→0 (帯、up_C=x+y-1 (y奇)/x+y (y偶)) |
  off>=x+y+1→0 (tail) | else 1

ゾーン表 (x+y奇):
- W1 off奇<=-1: {0,0,1}→2✓
- W2 off偶<=0: {2,2,3}→0✓
- W3 off奇∈[1,2y-1]: {0,0,0}→1✓
- W4 off偶∈[2,2y-2]: {1,1,1}→0✓
- W5 off=2y: {1,2,3}→0✓ (B・Cのbeyond T点が2と3、Aが1)
- W6 off奇∈[2y+1,x+y]: {0,1,1}→2✓
- W7 off偶∈[2y+2,x+y-1]: {0,0,0}→1✓
- W8 off>=x+y+1 (tail境界行を含む): {0,0,0}→1✓

z=0 サブケース (x=y+1、x+y=2y+1、off>=1-z=1、C不在):
- W3' off奇∈[1,2y-1]: mex{0,0}=1✓
- W4' off偶∈[2,2y-2]: mex{1,1}=0✓
- W5' off=2y: mex{1,2}=0✓
- W6' off=2y+1=x+y: mex{0,1}=2✓
- W8' off>=2y+2: mex{0,0}=1✓
(W1/W2 は off>=1 で空。tail境界行 off=x+y+1=2y+2 は W8' で処理)

### 4.3 R=1

R=1 (off=1-z) では子が R'=0 を参照するが、補題 (R'=0整合) により descrFam・
descrBeyond は 0 を返し H(0)=0 と整合する (C=1^0=1)。ゾーン表は R=1 まで修正なしで
成立 (機械確認も off=1-z から含めて bad 0)。

## 5. 機械確認 (TSサンドボックス、決定性、手証明と独立の実装)

1. descrBeyond vs 実ボディ: f=0..14、z=0..100、R=0..x+z+f+60、計268,155点 bad 0。
2. band記述子 (descrFam d=f+1) vs 実ボディ: f=1..15、z=0..80、R=0..x+z+f+60、
   計191,970点 bad 0。
3. band行恒等式 (記述子ベース、A=頂行記述子・B/C=descrBeyond): y=1..40、両zp、
   z∈{0,1,30,31,60,61,100,101}偶奇調整、off=1-z..x+y+60、計127,360点 bad 0。
4. band行恒等式 (実ボディで子を評価、end-to-end): y=1..25、z=0..60、
   R=1..x+z+y+60、計224,175点 bad 0。
5. 補助 (K3503追記4): descrFam(1)/descrFam(2) vs 実ボディ 68,481/103,694点、
   y=1/y=2ラダー行恒等式 (実ボディ) 34,485/70,422点、y=2記述子レベル 149,142点、
   すべて bad 0 (有限)。

## 6. 限界・次の課題

- 定理6は記述子レベルの全称証明。実ボディへの換算は descrFam=body・
  descrBeyond=body の機械確認 (上記1-2) を経由する。y<=25 はend-to-endでも直接確認済み。
- beyond行 (d>=y+2) 自身の恒等式は未証明 (pre-tail領域 R<=x+z+y+1)。行・子ともに
  beyond領域の閉形式が必要 (d>=f+2 の一般形は d 偶奇でP帯が分かれる)。次の課題。
- y=1/y=2 のラダー行のゾーン表化は未完 (実ボディend-to-endの機械確認は済み)。
- 11x11 UNKNOWN、verdicts not consumed、adoption-pending (変更なし)。

## 7. ファイル

- verify_band_rows.js: 上記チェックのnode移植版 (実ボディ makeOdd/makeEven つき、
  自己完結)。公開時点でネイティブ未実行 (軽量環境制約)。
- output/audit.json: 機械確認の実測値正本。
