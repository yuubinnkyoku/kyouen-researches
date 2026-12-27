# 記述子=ボディ全称 (descrFam=bodyFor、全f>=1・全行 d=-f..f+1) (K3507)

date: 2026-12-27
related: K3490 (ボディ定義), K3502 (全y閉形式予想), K3503 (fit鎖恒等式・descrFam定義), K3504 (族0橋), K3505 (族1橋・基底y=1), K3506 (beyond全称), K0832 (単一トークン閉形式)

## 0. 結果

**定理U (descrFam=body、全称).** すべての整数 f>=1、すべての行
d ∈ [-f, f+1] (対角行 d=-f、ラダー行 -f+1<=d<=f、band行 d=f+1)、
すべての z>=0 で x=z+d>=1 を満たすもの、すべての R>=0 において

    descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z, x, R)

が成立する (bodyFor(f) = makeOdd(f) (f奇) / makeEven(f) (f偶)、K3490の正本)。
証明は行種別×zp×f偶奇の場合分け照合 (手証明、全称、§2〜§4) +
ネイティブ機械監査 計196,569,239照合点 bad 0 (§6、f=1..10000)。
f=1の行はK3505定理A1と一致 (独立再証明)、f>=2が本項目の新規分であり、
K3502の残課題「帰納ステップ用 descrFam=body (f>=2)」を閉じる。

**系U2 (K3502の完成).** K0832・K3504・K3503定理1..8・K3505 (定理A1・系A2)・
K3506・定理U (すべてproved) を前提とすると、fit鎖帰納 (s=x+y+z 強帰納 +
R帰納) により、すべての y>=1, x>=y, z>=0, R>=0 において

    H(R;(x,y);z) = bodyFor(y)(z, x, R)

が成立する (K3502: 全y>=1 2トークン閉形式、予想から定理へ昇格)。
証明は§5。

## 1. 記号と両側の規則 (正本 verbatim)

zp = par(z)、off = R-z、m = d+3f、x = z+d。 descrFam は
verify_ladder_rows.js の正本 (族f・行d・off・x で値 {0,1,2} を返す統一行記述子):

- 対角行 d=-f: cap = par(f+zp)=1 ? f : f-1。
  zp=1: [off偶 ∧ (off<=0 ∨ 2<=off<=cap)] → 2、[bk(off,kD) ∨ off>=thD] → 1
  (kD = f偶 ? f/2 : (f-1)/2、thD = f偶 ? f+1 : f)、他 0。
  zp=0: [off奇 ∧ (off<=-1 ∨ 1<=off<=cap)] → 2、他 0 (P分岐なし)。
- ラダー行 -f+1<=d<=f:
  (1) T-ladder: off <= zp-1 かつ par(off+zp)=1 → 2。
  (2) pin: d ≡ f+2(1-zp) (mod 4) のとき op=(d+3f)/2、f+1<=op<=2f かつ off=op → 2。
  (3) 拡張行 ⟺ zp=1: d≡f (mod 2) / zp=0: d≡f+1 (mod 2)。k・th:
      zp=1: m≡0 → k=m/4, th=2k+1 / m≡2 → f偶: k=(m+2)/4, th=2k /
      f奇: k=(m-2)/4, th=2k+1 / m奇 → k=floor((m+1)/4), 拡張なし。
      zp=0: m≡1 → k=floor((m-1)/4), th=2k+1 / m≡3 → k=floor((m-3)/4), th=2k+1 /
      m偶 → k=floor((m+1)/4), 拡張なし。
  (4) bk(off,k) → 1、拡張行で off>=th → 1、他 0。
- band行 d=f+1:
  zp=1: [T-ladder] ∨ [off偶 ∧ 2f<=off<=x+f] → 2、bk(off,f) → 1、他 0。
  zp=0: [T-ladder] ∨ [off奇 ∧ 2f+1<=off<=x+f] → 2、bk(off,f) → 1、
  [off偶 ∧ 2f+2<=off<=x+f-1] → 1、off>=x+f+1 → 1 (tail)、他 0。

bodyFor(f) (verify_all_y_census.js / verify_identity_cases.js 正本、
cand25/cand26系統と6,098,777点で照合済み):
値2 (inT)・値1 (inP) を順に判定し、どちらも不成立なら 0。R<=0 → 0。
merge枝 (x<=z-f-1 ⟺ d<=-f-1) は行 d>=-f で不活性。対角枝 d===-f、
ラダー枝 (zp別 ladder・pin・d偶奇別 bk/拡張)、band枝 d===f+1、
beyond枝 d>=f+2 に分かれる (beyond行はK3506で別証明済み、本項目では不使用)。

## 2. 基本パリティ facts

- (F1) x = z+d なので par(x) = par(z+d)。z奇では R奇 ⟺ off偶、
  z偶では R奇 ⟺ off奇。
- (F2) T-ladder ⟺ ボディの ladder: zp=1 は [off偶 ∧ off<=0] ⟺ [R奇 ∧ R<=z]、
  zp=0 は [off奇 ∧ off<=-1] ⟺ [R奇 ∧ R<=z-1]。両ボディ (makeOdd/makeEven)
  の ladder 定義はこの式に等しい。
- (F3) pin の合同: (d+3f) ≡ 0 (mod 4) ⟺ d ≡ f (mod 4)、
  (d+3f) ≡ 2 (mod 4) ⟺ d ≡ f+2 (mod 4)。よってボディの pin 合同
  (makeOdd/makeEven zp=1: (d+3f)%4===0、zp=0: (d+3f)%4===2) は
  descrFamの zp=1: d≡f+2(1-zp)=f、zp=0: d≡f+2 と同じ条件を同じ順で符号化
  する。op=(d+3f)/2 は合同から自動的に整数。
- (F4) pin の範囲: descrFamのゲート op∈[f+1,2f] は d∈[-f+2, f] と等価。
  makeOdd (f奇) は zp=1・zp=0 とも同じ op∈[f+1,2f] を課すので一致。
  makeEven (f偶) は zp=1 で -f+4<=d<=f、zp=0 で -f+2<=d<=f-2 を課すが、
  f偶のとき (i) d=-f+2 ≡ f (mod 4) ⟺ 2f≡2 (mod 4) ⟺ f奇 で不成立、
  (ii) d=-f+3 ≡ f (mod 4) は 2f≡3 (mod 4) で恒不成立、
  (iii) d=f, f-1 ≡ f+2 (mod 4) は 0≡2, -1≡2 (mod 4) で恒不成立。
  よって合同条件 d≡f (zp=1) / d≡f+2 (zp=0) を課した上での descrFam の
  実効範囲は f偶ではちょうど [-f+4, f] / [-f+2, f-2] であり、makeEven の
  d制限と一致する (U4が f=1..200・両zp で集合として機械確認)。
- (F5) band行のパリティ連鎖: d=f+1 ⟹ x = z+f+1。zp=0 (z偶) のとき
  x ≡ f+1 (mod 2)。よって makeOdd (f奇) の tail 条件 x偶 は
  x = 偶+奇+1 = 偶 で自動成立、makeEven (f偶) の tail 条件 x奇 は
  x = 偶+偶+1 = 奇 で自動成立。zp=1 の band行は両側とも tail を参照しない
  (descrFam zp=1 band に tail 枝なし、ボディ zp=1 band 枝は inT/inP とも
  x+f (bY) で打ち切り)。
- (F6) 優先順位: descrFam は値2規則 (T-ladder/pin/band対角T) を値1規則
  (bk/拡張/bandInt/tail) より先に評価し、ボディは inT を inP より先に
  評価する。よって「値2集合の一致」と「値1集合の一致」から各点の値の一致
  が従う (両側で値2が優先)。

## 3. 定理Uの証明 (1): R=0 と対角行・band行

R=0 (off=-z): ボディは R<=0 で 0。descrFam: zp=1 (z奇>=1) では off奇
なので T-ladder の par(off+1)=0 が不成立、bk・拡張・pin は off>=1 を要求し
不成立、対角行 zp=1 の off偶条件も不成立。zp=0 (z偶、off偶) では
T-ladder の par(off)=0 が不成立、他規則同様に不成立。対角行に z=0 は
存在しない (x=z-f>=1 ⟹ z>=f+1>=2)。よって descrFam=0 (K3503追記6の
R'=0補題と同一内容)。R>=1 として以下進む。

### 3.1 対角行 d=-f

**zp=1 (z奇).** descrFam の値2: [off偶 ∧ off<=0] ∪ [off偶 ∧ 2<=off<=cap]。
ボディの対角枝 (makeOdd/makeEven とも): 第1条件 R奇∧R<=(z奇?z:z-1) は
z奇なので R奇∧R<=z ⟺ off偶∧off<=0 ✓。第2条件は makeOdd (f奇):
o偶∈[2, cap-z]、cap=z+f-1 ⟹ [2, f-1] = descrFam cap (f奇: par(f+1)=0
⟹ cap=f-1) ✓。makeEven (f偶): o偶∈[2, Y]=[2, f] = descrFam cap (f偶:
par(f+1)=1 ⟹ cap=f) ✓。
値1: descrFam は bk(off,kD) ∨ off>=thD。ボディ inP の対角 (zp=1):
f奇 (makeOdd): d=-f奇 → 奇d枝 (-f<=d<=f)、k=floor((2f+1)/4)=(f-1)/2=kD ✓、
th=2k+1=f=thD ✓。f偶 (makeEven): d=-f偶 → 偶d枝、k=floor((2f+2)/4)=f/2=kD ✓、
th=2k+((2f)%4===0?1:0)=f+1=thD ✓。よって値1集合も一致。他の点は両側 0。✓

**zp=0 (z偶).** descrFam の値2: [off奇 ∧ off<=-1] ∪ [off奇 ∧ 1<=off<=cap]。
ボディ: 第1条件 R奇∧R<=z-1 ⟺ off奇∧off<=-1 ✓。第2条件は makeOdd (f奇):
o奇∈[1, cap-z]、cap=z+f ⟹ [1, f] = descrFam cap (f奇: par(f)=1 ⟹ cap=f) ✓。
makeEven (f偶): o奇∈[1, Y-1]=[1, f-1] = descrFam cap (f偶: par(f)=0 ⟹
cap=f-1) ✓。値1: ボディ inP zp=0 は d===-Y で false、descrFam zp=0 対角に
P分岐なし ✓。✓

### 3.2 band行 d=f+1

**zp=1.** descrFam 値2 = Tl ∪ [off偶∧2f<=off<=x+f]。ボディ (両ボディとも):
inT band枝 = ladder ∨ (o偶∧2f<=o<=x+f)、inP band枝 = bY=bk(off,f)。
(F2)より Tl=ladder、よって値2集合一致 ✓。値1: descrFam = bk(off,f) のみ、
ボディ = bY のみ (tail/band 系は zp=1 band 枝で参照されない) ✓。
off偶 > x+f の点は両側 0 (pin は d=f+1 で (4f+1)%4≠0,2 不活性) ✓。✓

**zp=0.** descrFam 値2 = Tl ∪ [off奇∧2f+1<=off<=x+f]。ボディ:
inT band枝 = ladder ∨ (o奇∧2f+1<=o<=x+f) ✓ (F2)。
値1: descrFam = bk(off,f) ∪ [off偶∧2f+2<=off<=x+f-1] ∪ [off>=x+f+1]。
- f奇 (makeOdd): inP band枝 = bY ∨ bandInt ∨ tail、bandInt =
  off偶∧2f+2<=off<=x+f-1 ✓、tail = x偶∧R>=x+z+f+1 ⟺ off>=x+f+1
  (F5でx偶自動) ✓。よって一致。
- f偶 (makeEven): inP zp=0 の band行は fall-through で bY ∨ band ∨ tail、
  band = off偶∧2f+2<=off<=x+f、tail = x奇∧off>=x+f+1 (F5でx奇自動)。
  band の上限 x+f と descrFam bandInt の上限 x+f-1 の差は実質的でない:
  x奇・f偶 ⟹ x+f 奇 ⟹ off=x+f は偶条件の band に入らず、band の実効上限は
  x+f-1 (<=x+f-1 の最大の偶数) で descrFam bandInt と一致 ✓。off=x+f (奇)
  は両側の値2帯 (off奇∧2f+1<=off<=x+f) で処理 ✓。off>=x+f+1 は
  tail = descrFam tail 枝 ✓ (tail は off 偶奇無条件、両側同一)。
  よって一致。✓

## 4. 定理Uの証明 (2): ラダー行 -f+1<=d<=f

値2: descrFam = T-ladder ∪ pin。ボディ = ladder ∪ (ゲート付きpin)。
(F2)で T-ladder=ladder、(F3)(F4)で pin の合同・範囲・位置
(off=op ⟺ R=z+op) が両ボディで descrFam と同一 (makeOdd は op範囲合同、
makeEven は d範囲制限が (F4) で descrFam の実効範囲と一致)。band枝
(d===f+1)・beyond枝 (d>=f+2) は d<=f で不活性。✓

値1: descrFam = bk(off,k) ∪ [拡張行: off>=th]。ボディのラダー値1は
zp・d偶奇で枝を選ぶ。両側を (zp, par(f)) の4変体 × d偶奇で照合する
(m=d+3f、拡張フラグ: descrFam zp=1 は d≡f (mod 2)、zp=0 は d≡f+1 (mod 2)、
ボディの拡張枝の存在はそれぞれ d≡f / d≢f (mod 2) に対応)。

**zp=1, f奇 (makeOdd).**
- d奇 (拡張、m偶): m≡0 → descr k=m/4, th=2k+1。ボディ奇d枝:
  k=floor((m+1)/4)=m/4、bk∨off>=2k+1 ✓。m≡2 → descr k=(m-2)/4, th=2k+1。
  ボディ: k=floor((m+1)/4)=(m-2)/4、th=2k+1 ✓。
- d偶 (非拡張、m奇): descr k=floor((m+1)/4)、bkのみ。ボディ偶d枝:
  bk(off, floor((m+1)/4)) のみ ✓。

**zp=1, f偶 (makeEven).**
- d偶 (拡張、m偶): m≡0 → descr k=m/4, th=2k+1。ボディ偶d枝:
  k=floor((m+2)/4)=m/4、th=2k+((m%4===0)?1:0)=2k+1 ✓。m≡2 → descr
  k=(m+2)/4, th=2k。ボディ: k=floor((m+2)/4)=(m+2)/4、th=2k+0=2k ✓。
- d奇 (非拡張、m奇): descr k=floor((m+1)/4)、bkのみ。ボディ奇d枝
  (-f+1<=d<=f-1、f偶なのでd奇<=f-1は自動): bk(off, floor((m+1)/4)) ✓。

**zp=0, f奇 (makeOdd).**
- d偶 (拡張、m奇): m≡1 → descr k=floor((m-1)/4), th=2k+1。ボディ偶d枝:
  k=floor((m-1)/4)、bk∨off>=2k+1 ✓。m≡3 → descr k=(m-3)/4, th=2k+1。
  ボディ: k=floor((m-1)/4)=(m-3)/4 (m≡3)、th=2k+1 ✓。
- d奇 (非拡張、m偶): descr k=floor((m+1)/4)、bkのみ。ボディ奇d枝:
  bk(off, floor((m+1)/4)) ✓。

**zp=0, f偶 (makeEven).**
- d奇 (拡張、m奇): m≡1 → descr k=floor((m-1)/4), th=2k+1。ボディ奇d枝
  (-f+1<=d<=f-1、f偶なのでd奇<=f-1は自動): k=floor((m-1)/4)、bk∨off>=2k+1 ✓。
  m≡3 → descr k=(m-3)/4。ボディ: floor((m-1)/4)=(m-3)/4 ✓ th=2k+1 ✓。
- d偶 (非拡張、m偶): descr k=floor((m+1)/4)、bkのみ。ボディ偶d枝
  (-f+2<=d<=f、f偶なのでd偶>=-f+2は自動): bk(off, floor((m+1)/4)) ✓。

ボディ枝の d 範囲制限はラダー行の定義域 (-f+1<=d<=f) と f偶奇・d偶奇の
組合せで自動的に満たされる (上記の各括弧内)。これで全
(zp, par(f), par(d), m mod 4) で値1集合が一致し、(F6)より定理Uが成立する。∎

## 5. 系U2 (K3502の完成) の証明

前提 (すべてproved): (i) K0832 (単一トークン閉形式)、(ii) K3504
(族0: bodyFor(0)=v(·,z+1,·) 全行・descrFam(0) 2行=bodyFor(0))、
(iii) K3503定理1..8 (全y>=1・全行・全R>=1でfit鎖恒等式・記述子レベル。
merge記述子P_Sは両ボディのmerge枝と定義的に同一。対角閉形式D_y・
d=-Y+1閉形式E_yはdescrFamの対角行・ラダー行と一致)、(iv) K3505
(descrFam(1)=bodyFor(1)、基底y=1: H(R;(x,1);z)=bodyFor(1) 全称)、
(v) K3506 (descrBeyondGen(f)=bodyFor(f)、全f>=0・d>=f+2)、
(vi) 定理U (descrFam(f)=bodyFor(f)、全f>=1・d∈[-f,f+1])。

主張: すべての y>=1, x>=y, z>=0, R>=0 で H(R;(x,y);z)=bodyFor(y)(z,x,R)。

y=1 は (iv) 系A2。y>=2 とし、s=x+y+z についての強帰納法をとる。
R=0 では両辺 0。R>=1 ではゲーム再帰

    T(x,y,z,R) = mex{A_T, B_T, C_T}
    A_T = H(R-1;(x-1,y);z)  (x>y)、x=y では H(R-1;(y,y-1);z) (合流)
    B_T = H(R-1;(x,y-1);z)
    C_T = 1 ^ H(R-1;(x,y);z-1)  (z>=1、z=0 では不在)

の子はすべて s-1 (かつ R-1) にあり、状態として妥当 (x'>=y'>=1、z'>=0)。
帰納仮説により子の真理値 = 子のボディ値。子のボディ値と子の記述子値の一致:

- A子 (族y、行d-1、x-1>=y-1>=1。合流時は族y-1、行d、x=y):
  行 d-1 ∈ [-y, y+1] なら descrFam(y) (定理U、f=y>=2)、
  d-1 >= y+2 なら descrBeyondGen(y) ((v))、d-1 <= -y-1 なら P_{S-1}
  (定義的merge枝)。合流時 (族y-1、行d): d ∈ [-y+1, y] は descrFam(y-1)
  (定理U、f=y-1>=1)、d<=-y は P (merge行、K3503定理1のA=B=P_{S-1} の文脈)。
- B子 (族y-1、行d、x>=y>y-1):
  d ∈ [-y+1, y] なら descrFam(y-1) (定理U)、d >= y+1 なら
  descrBeyondGen(y-1) ((v))、d <= -y なら P (定義的)。
- C子 (族y、行d+1、z-1、zp反転、off同一: off_C=(R-1)-(z-1)=off):
  d+1 ∈ [-y, y+1] なら descrFam(y) (定理U)、d+1 >= y+2 なら
  descrBeyondGen(y) ((v))、d+1 <= -y-1 なら P (merge、K3503定理1の
  C=1^P_S(R-1) の文脈)。z=0 では C 不在、K3503の諸定理も z=0 を処理済み。

K3503定理1..8 (親 (y, zp, d, off, x)、R>=1) は mex{記述子子} =
descrFam(y, zp, d, off, x) を保証し (定理1..4の P_S・D_y・E_y は上記の
通り descrFam/P と一致、定理2はK3487 (proved) 条件付き)、定理U (f=y>=2)
により descrFam(y,...) = bodyFor(y)(z,x,R)。よって
T(x,y,z,R) = bodyFor(y)(z,x,R)。∎

## 6. 機械監査 (ネイティブ node v22.23.5、決定性)

定義はすべて公開 repo 正本の verbatim スライス (descrFam/descrChildren:
verify_family1_bridge.js = verify_ladder_rows.js と diff 検証で同一、
makeOdd/makeEven/bodyFor/makeEngine: verify_all_y_census.js =
verify_family1_bridge.js と diff 検証で同一、engine は cand26.js 正本)。

- U1 (密掃引): f=1..60・全行 d=-f..f+1・z=zmin..zmin+13 (zmin=max(0,1-d))・
  R=0..x+z+60、計5,054,420点 bad 0。
- U2 (疎広域): f=1..100・全行・z=zmin+7i (i=0..40)・R=0..x+z+80 (step 5)、
  計33,601,530点 bad 0。
- U3 (生エンジンend-to-end): f=2..10・全行・z=max(0,f-d)..+10 (x>=f)・
  R=0..x+z+50、計103,323点、engine vs descrFam bad 0・engine vs bodyFor
  bad 0 (記述子とボディの双方が生のゲーム再帰 (cand26.js makeEngine) と
  f>=2 で一致)。
- U4 (pin範囲補題): f=1..200・両zp で descrFam pin ゲート集合と
  ボディ pin ゲート集合 (makeOdd: op範囲 / makeEven: d範囲制限) の集合一致、
  400ケース bad 0。
- U5 (大f標本): f∈{100,200,500,1000,2000,5000,10000}・全行・
  z=zmin+11i (i=0..7)・R=0..x+z+120 (step 7)、計157,640,721点 bad 0
  (f<=40 (ラダー) / f<=15 (band) だった従来の有限確認を4桁fへ拡張)。
- U6 (記述子恒等式再錨): y=2..16・ラダー行 d=-y+1..y・z=zmin..zmin+8・
  R=1..x+z+40 で mex(descrChildren(y,...)) = bodyFor(y)(z,x,R)、
  計169,245点 bad 0 (K3503定理5/8の中核を verbatim descrChildren で再確認)。

計196,569,239照合点、すべて bad 0。検証器は期待値固定で PASS を出力
(19.3秒)。有限監査は全称性の根拠ではなく、全称性は§2〜§5による。

## 7. K3502への接続

K3502の残課題は「帰納ステップ用の全称 descrFam=body (f>=2、全行
d=-f..f+1)」のみであった。定理Uがこれを閉じ (f=1はK3505と独立に再証明)、
系U2の組立により K3502 (全y>=1 2トークン閉形式) は予想から証明済み命題へ
昇格する。標準11×11の空盤・二石rootは本項目の範囲外 (残余ゲーム族の閉形式
はrootの値を直接決定しない) かつ UNKNOWN のまま。

## 8. 限界

- 本項目は descrFam=body とその組立 (系U2) を閉じた。K3502の量化
  (全y>=1・全x>=y・全z>=0・全R>=0) の全体が証明済みとなる。
- y<=20 の全称機体 (K1249) とボディの記号一致は別課題のまま
  (本項目の結果から y>=1 全体でボディ=真理 が出たので、K1249系の閉形式と
  ボディの一致は有限照合課題に格下げ)。
- generated/ と README.md の再生成は未実施 (ネイティブ uv tools 未実行、
  慣例開示)。check.py/build.py 未実行 (同上)。
- 11×11 root: UNKNOWN、verdicts not consumed、adoption-pending。

## 9. ファイル

- report.md: 本書 (手証明・系U2の組立)。
- verify_descr_body_universal.js: node検証器 (U1..U6、期待値固定、
  repo正本の verbatim スライスで自己完結)。
- output/audit.json: ネイティブ実行の実測値正本。
