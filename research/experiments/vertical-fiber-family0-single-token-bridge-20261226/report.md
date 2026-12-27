# 族0ボディ = 単一トークン閉形式の橋 (K3504)

date: 2026-12-26
related: K0832 (単一トークン閉形式、proved), K3502 (全y閉形式予想), K3503 (fit鎖恒等式), K3490 (ボディ定義), K3501 (全yセンスス)

## 0. 結果

**定理B0 (橋).** すべての x>=1, z>=0, R>=0 で
bodyFor(0)(z,x,R) = v(x, z+1, R)
が成立する (bodyFor(0) = makeEven(0)、v = K0832単一トークン閉形式 = H(R;(x);z の真理)。
証明は両辺の明示閉形式の5ケース分岐比較 (手証明、全称) + 4種の機械監査
(計973,714点 bad 0)。

**命題D0.** descrFam(0) の2行 (d=0: diag0、d=1: band0) は bodyFor(0) の同行と
分岐ごとに一致する (手証明; K3503追記6 check Dでも機械確認済み)。

**系.** descrFam(0, zp, d, R-z, x) = v(x, z+1, R) (d∈{0,1})。
すなわちfit鎖恒等式のy=1ラダー行におけるB子記述子は真の単一トークンゲーム値である。
さらにbodyFor(0)は全行 (merge・対角・band・beyond) で真の単一トークン値と一致するので、
bodyFor(0)をB子に用いた全てのend-to-end機械確認 (K3503追記6 check Cのy=1ケース、
70,227点 bad 0) は真値での確認であった。

## 1. 定義

### v (K0832、正本のまま)

x>=1, z>=0, R>=0, q(k) = k以下最大の奇数, L = x+z+1:
- z=0: min(R,x) mod 2
- z=x: R奇∧R<=2x-1 → 2 | R偶∧R<=x-1 → 0 | 他 → x mod 2
- 1<=z<=x-1: m=q(z); R奇∧R<=m → 2 | R偶∧R<=m → 0 | m<R<L-1 → (R+z) mod 2 | 他 → x mod 2
- z>=x+1: m=q(x); R奇∧R<=m → 2 | R偶∧R<=m → 0 | 他 → x mod 2

### bodyFor(0) = makeEven(0) の行別明示形

Y=0、d=x-z、off=R-z とする (repo正本makeEvenのY=0インスタンス)。
Y=0で不活性な分岐: pin枝 ((d+3Y)%4系の -Y+4<=d<=Y は 4<=d<=0 で空)、inT対角の
cap枝 (o<=Y=0 / o<=Y-1=-1 で空)、bk(off,0)=false、inP対角偶z (d=-Y で false)、
inPの -Y+1<=d<=Y-1 (1<=d<=-1) と -Y+2<=d<=Y (2<=d<=0) は空。よって以下で全分岐を尽くす:

- merge行 d<=-1: 値2 ⟺ R奇∧R<=q(x)。値1 ⟺ x奇∧R>=q(x)+1。他 0。
- 対角行 d=0 (z=x): 値2 ⟺ R奇∧R<=q(z) (=q(x))。値1 ⟺ z奇∧off>=1。他 0。
- band行 d=1 (z=x-1):
  - z奇 (x偶): 値2 ⟺ off偶∧off<=x (ladder枝 R奇∧R<=z は off偶∧off<=0 を含み、
    ext枝が off偶∧0<=off<=x)。値1なし (inPはbY=bk(off,0)=false)。他 0。
  - z偶 (x奇): 値2 ⟺ off奇∧off<=x (ladder枝 R奇∧R<=z-1 ⟺ off奇∧off<=-1 と
    ext枝 off奇∧1<=off<=x の和)。値1 ⟺ (off偶∧2<=off<=x) ∨ (R>=2x)
    (band枝とtail枝; x奇なのでoff偶=xは空)。他 0。
- beyond行 d>=2:
  - z奇: 値2 ⟺ R奇∧R<=z。値1 ⟺ (off偶∧2<=off<=x) ∨ (x奇∧R>=x+z+1)。他 0。
  - z偶: 値2 ⟺ R奇∧R<=z+1 (ladder枝 R奇∧R<=z-1 と特異点R=z+1 の和)。
    値1 ⟺ (off偶∧2<=off<=x) ∨ (x奇∧R>=x+z+1)。他 0。
- R=0: 0。

## 2. 対応関係 (高さシフト z' = z+1)

- d<=0 (merge・対角) ⟺ z'>=x+1 (v高レジーム、m=q(x))
- d=1 (band) ⟺ z'=x (v対角)
- d>=2 (beyond) ⟺ 1<=z'<=x-1 (v中間、m=q(z'))

族0にラダー行が存在しないこと (descrFam(0)のladder範囲 1<=d<=0 は空) と
vに「ラダー」概念がないことがちょうど噛み合う。族0のband行が単一トークンゲームの
対角スライス (z'=x) に一致するのが構造の鍵。

## 3. 定理B0の証明 (5ケース分岐比較)

**ケース1 (d<=-1、merge ↔ v高レジーム).** m=q(x)。
v: R奇<=m→2 | R偶<=m→0 | R>m→x mod 2。
body: 値2 ⟺ R奇<=q(x)=m ✓。値1 ⟺ x奇∧R>=q(x)+1 ⟺ x奇∧R>m → v: x mod 2=1 ✓。
R偶<=m → body 0 ✓。x偶∧R>m → body 0 = x mod 2 ✓。

**ケース2 (d=0、対角 ↔ v高レジーム).** z=x、m=q(x)=q(z)。
body値2 ⟺ R奇<=q(z)=m ✓。body値1 ⟺ z奇∧off>=1: z=x奇 → x奇、
off>=1 ⟺ R>=x+1>m → v: x mod 2=1 ✓。z偶 → 値1なし、v: x偶 → R>m→0 ✓、
R偶<=m→0 ✓。x奇側の残り (R偶<=m、R奇<=m、R奇>m) も全て一致 ✓。

**ケース3 (d=1、band ↔ v対角 z'=x).**
v: R奇<=2x-1→2 | R偶<=x-1→0 | 他 → x mod 2。
- x偶 (z奇): off=R-x+1、x偶 → off偶 ⟺ R奇。body値2 ⟺ off偶∧off<=x
  ⟺ R奇∧R<=2x-1 ✓ (x偶なら2x-1奇)。body値1なし → R偶: v 0 (R偶<=x-1) ✓、
  x mod 2=0 (R偶>=x+1) ✓。R奇>=2x+1 → body 0 = x mod 2 ✓。
- x奇 (z偶): x奇 → off奇 ⟺ R奇。body値2 ⟺ off奇∧off<=x ⟺ R奇∧R<=2x-1 ✓。
  body値1 ⟺ (off偶∧2<=off<=x) ∨ (R>=2x)。off偶 ⟺ R偶、
  off偶∧2<=off<=x ⟺ R偶∧x+1<=R<=2x-1 → v: R偶>x-1 → x mod 2=1 ✓。
  R>=2x → v: x mod 2=1 ✓。R偶<=x-1 → body 0 ✓ v 0 ✓。
  R奇>=2x+1 → body: tail (R>=2x) → 1 = v (他 → 1) ✓。

**ケース4 (d>=2、beyond ↔ v中間、m=q(z+1)).**
- z奇: m=q(z+1)=z。v: R奇<=z→2 | R偶<=z→0 | z<R<x+z+1 → (R+z+1)mod2 |
  R>=x+z+1 → x mod 2。body値2 ⟺ R奇∧R<=z ✓。
  body値1 ⟺ (off偶∧2<=off<=x) ∨ (x奇∧R>=x+z+1)。z奇 → off偶 ⟺ R奇。
  R奇∧z+2<=R<=x+z → v中間 (R+z+1)mod2 = (奇+奇+1)mod2 = 1 ✓。
  R偶中間 (z+1<=R<=x+z) → v (偶+奇+1)mod2 = 0; body: off奇→band不成立、
  tail不成立 → 0 ✓。R偶<=z → body 0 ✓。R>=x+z+1 → v x mod 2;
  body tail: x奇→1 ✓、x偶→0 ✓ (x偶の場合、R奇>=x+z+1 はband off>=x+1不成立・
  tail不成立で0 = x mod 2 ✓)。
- z偶: m=q(z+1)=z+1。v: R奇<=z+1→2 | R偶<=z+1→0 | z+1<R<x+z+1 → (R+z+1)mod2 |
  R>=x+z+1 → x mod 2。body値2 ⟺ R奇∧R<=z+1 ✓ (ladder R奇<=z-1 と特異点R=z+1、
  z偶なので間に奇数なし)。body値1 ⟺ (off偶∧2<=off<=x) ∨ (x奇∧R>=x+z+1)。
  z偶 → off偶 ⟺ R偶。R偶∧z+2<=R<=x+z → v中間 (偶+偶+1)mod2 = 1 ✓。
  R奇中間 (z+3<=R<=x+z) → v (奇+偶+1)mod2 = 0; body: inT外・band不成立
  (off奇)・tail不成立 → 0 ✓。R偶<=z+1 → off<=1 → band不成立 → 0 ✓。
  R>=x+z+1 → v x mod 2; body: tail x奇→1 ✓; x偶 → band off>=x+1不成立 → 0 ✓。

**ケース5 (R=0).** v=0 (全レジーム)、body: R<=0 → 0 ✓。∎

## 4. 命題D0の証明 (descrFam(0) 2行 = bodyFor(0)同行)

descrFam(0)の明示形 (K3503追記6 report §2と同一):
- diag0 (d=0): zp=1: off偶<=0→2 | off>=1→1 | 他0。zp=0: off奇<=-1→2 | 他0。
- band0 (d=1): zp=1: off偶<=x→2 | 他0。zp=0: off奇<=x→2 | off偶∈[2,x-1]→1 |
  off>=x+1→1 | 他0。

bodyFor(0)側 (§1、zp=par(z)):
- 対角行: z奇 (zp=1): 値2 ⟺ R奇∧R<=z ⟺ off偶∧off<=0 ✓ (z奇→off偶 ⟺ R奇)、
  値1 ⟺ off>=1 ✓、他0 ✓。z偶 (zp=0): 値2 ⟺ R奇∧R<=z-1 ⟺ off奇∧off<=-1 ✓、
  値1なし ✓。
- band行: z奇=x-1 (x偶、zp=1): 値2 ⟺ off偶∧off<=x ✓、値1なし ✓。
  z偶=x-1 (x奇、zp=0): 値2 ⟺ off奇∧off<=x ✓、値1 ⟺ (off偶∧2<=off<=x)∨(R>=2x)
  ⟺ off偶∈[2,x-1] ∨ off>=x+1 ✓ (x奇→off偶≠x、R>=2x ⟺ off=R-x+1>=x+1)、他0 ✓。∎

## 5. 機械監査 (TSサンドボックス、決定性)

- check S: v vs 独立ブートフォース単一トークン再帰 (A手 x→x-1、B手 トークン1除去で
  z+1、C手 z→z-1 XOR 1): x=1..16・z=0..18・R=0..x+z+8 計8,056点 bad 0。
  vのテーブル読みと再帰意味論の独立検証。
- check A: 定理B0本体: x=1..45・z=0..90・R=0..x+z+70 計569,205点 bad 0。
- check W: 広域: x=46..60全掃引 (z=0..110・R=0..x+z+90) +
  x=61..200 step7・z=0..130 step5・R=0..x+z+80 step3 計380,745点 bad 0。
- check C: 系 descrFam(0,par(z),d,R-z,x)=v(x,z+1,R) (d=0: x=1..60・z=x・R=0..2x+70;
  d=1: x=2..60・z=x-1・R=0..2x-1+70) 計15,708点 bad 0。

計973,714点、すべて bad 0。有限監査は全称性の根拠ではなく、全称性は§3・§4の分岐比較による。

## 6. K3502への接続と残課題

K3502の証明戦略1 (基底y=1) は「B子は単一トークン(x,z+1)でK0832へ帰着」。本橋により
fit鎖の族0成分 (=B子) はK0832の真値であることが確定した。残る基底の作業:
(1) 族1のdescriptor=body: descrFam(1) (対角d=-1・ラダーd=0,1・band d=2)、
    descrBeyondGen(f=1)、merge記述子(f=1)。
(2) 族0のmerge/beyond行のdescriptor=body: descrBeyondGen(f=0)、merge記述子(f=0)
    (対応するbody行は本橋で既に真値と確定済み)。
(1)(2)が閉じれば、K3503定理1..8のy=1ケース (全行・全R>=1) とR帰納により
truth_1 = body_1 が全称成立し、基底y=1が完了する。帰納ステップ (y>=2) には
全族のdescriptor=body (K3502の残り(b)) が別途必要。

## 7. 限界

- 本項目はbodyFor(0)とdescrFam(0)の2行のみを閉じた。族1・族0merge/beyondの
  descriptor=bodyは未証明 (有限機械確認のみ)。
- K3502全体はopenのまま。11x11 rootはUNKNOWN、verdicts not consumed、adoption-pending。

## 8. ファイル

- report.md: 本書 (手証明)。
- verify_family0_bridge.js: node移植版検証器 (check S/A/W/C、期待値つき、自己完結)。
  公開時点でネイティブ未実行 (軽量環境制約)。
- output/audit.json: TSサンドボックス実測値の正本。
