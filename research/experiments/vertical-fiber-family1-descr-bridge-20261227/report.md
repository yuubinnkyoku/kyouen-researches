# 族1記述子=ボディ橋 (K3505)

date: 2026-12-27
related: K3490 (ボディ定義), K3502 (全y閉形式予想), K3503 (fit鎖恒等式・descrFam定義), K3504 (族0橋), K3506 (beyond全称), K0832 (単一トークン閉形式)

## 0. 結果

**定理A1 (族1 descriptor=body).** すべての d∈{-1,0,1,2} (descrFam(1)の全行:
対角/merge行 d=-1、ラダー行 d=0,1、band行 d=2)、すべての z>=0 で x=z+d>=1 を満たす
もの、すべての R>=0 において

    descrFam(1, par(z), d, R-z, x) = makeOdd(1)(z, x, R)

が成立する。証明は8ケース (d×zp) の明示形分岐比較 (手証明、全称、§2) +
機械監査 計531,967点 bad 0 (§4)。

**系A2 (基底 y=1 の完成).** K0832・K3504・K3503定理1..8・定理A1・K3506 (すべて
proved) を前提とすると、fit鎖帰納により

    すべての x>=1, z>=0, R>=0: H(R;(x,1);z) = bodyFor(1)(z, x, R)

が成立する (K3502の基底y=1)。証明は§3。これによりK3502の残課題は
帰納ステップ用の全称 descrFam=body (f>=2) のみになる。

## 1. 記号と両側の明示形

zp = par(z)、off = R - z。基本パリティ: z奇なら R奇 ⟺ off偶、z偶なら R奇 ⟺ off奇。
パリティ連鎖: par(x) = par(z+d)。

### 1.1 descrFam(1) の行別明示形 (正本 verify_ladder_rows.js、f=1)

    d=-1 (d===-f枝、cap = par(1+zp)=1 ? 1 : 0):
      zp=1 (cap=0): off偶∧off<=0 → 2 | bk(off,0)=false ∨ off>=1 → 1 | 他 0
      zp=0 (cap=1): off奇∧(off<=-1 ∨ 1<=off<=1) → 2 | 他 0
    d=0 (ラダー、m=3):
      zp=1: off偶∧off<=0 → 2 | pin不活性 (ゲート d-f=-1≡3 mod 4) |
            bk(off,1)⟺off=1 → 1 (ext不活性: par(d-f)=1) | 他 0
      zp=0: off奇∧off<=-1 → 2 | pin不活性 (ゲート d-f-2=-3≡1 mod 4) |
            off>=1 → 1 (ext=true, th=1) | 他 0
    d=1 (ラダー、m=4):
      zp=1: off偶∧off<=0 → 2 | pin off=2 → 2 (op=2∈[f+1,2f]=[2,2]) |
            off=1 → 1 (bk) ∨ off>=3 → 1 (ext, th=3) | 他 0
      zp=0: off奇∧off<=-1 → 2 | pin不活性 (ゲート d-f-2=-2≡2 mod 4) |
            off=1 → 1 (bk、ext不活性) | 他 0
    d=2 (d===f+1枝):
      zp=1: [off偶∧off<=0] ∨ [off偶∧2<=off<=x+1] → 2 | off=1 → 1 (bk) | 他 0
      zp=0: [off奇∧off<=-1] ∨ [off奇∧3<=off<=x+1] → 2 | off=1 → 1 (bk) |
            off偶∧4<=off<=x → 1 | off>=x+2 → 1 | 他 0

### 1.2 makeOdd(1) の行別明示形 (正本 verify_identity_cases.js、Y=1)

merge枝 (x<=z-2、すなわち d<=-2) は d>=-1 の行では不活性。R<=0 → 0。

    d=-1 (対角、x=z-1>=1 ⟺ z>=2):
      zp=1: 値2 ⟺ R奇∧R<=z (cap=z、第2枝 cap-z=0 は空)。
            値1 ⟺ off>=1 (inP: -1<=d<=1∧d奇 → k=0 → off>=2k+1=1)。他 0。
      zp=0: 値2 ⟺ [R奇∧R<=z-1] ∨ [o奇∧o=1] (cap=z+1、cap-z=1)。
            inP: d=-Y → false。他 0。
    d=0 (ラダー、x=z>=1):
      zp=1: 値2 ⟺ R奇∧R<=z (ladder)。pin: (d+3)%4=3≠0 不活性。
            値1 ⟺ bk(off, floor(4/4)=1) ⟺ off=1。他 0。
      zp=0: 値2 ⟺ R奇∧R<=z-1。pin不活性。
            値1: d偶 → k=floor(2/4)=0 → off>=1。他 0。
    d=1 (ラダー、x=z+1):
      zp=1: 値2 ⟺ ladder ∨ [pin: (d+3)%4=0、op=2、R=z+2]。
            値1: k=floor(5/4)=1 → bk(off,1)⟺off=1 ∨ off>=3。他 0。
      zp=0: 値2 ⟺ ladder (pin不活性)。
            値1: d奇 → bk(off, floor(5/4)=1) ⟺ off=1。他 0。
    d=2 (band、x=z+2):
      zp=1: 値2 ⟺ ladder ∨ [d=Y+1: o偶∧2<=o<=x+1]。
            値1 ⟺ bY=bk(off,1) ⟺ off=1。他 0。
      zp=0: 値2 ⟺ ladder ∨ [o奇∧3<=o<=x+1]。
            値1 ⟺ bY ∨ bandInt (off偶∧4<=off<=x) ∨ tail (x偶∧off>=x+2)。他 0。

## 2. 定理A1の証明 (8ケース照合)

§1.1と§1.2をケースごとに照合する。z奇では R奇 ⟺ off偶、z偶では R奇 ⟺ off奇。

- (d=-1, zp=1): body値2 ⟺ R奇∧R<=z ⟺ off偶∧off<=0 ✓。body値1 ⟺ off>=1 ✓
  (descr: bk(off,0)=false ∨ off>=1)。残り (off奇∧off<=-1) は両側 0 ✓。
- (d=-1, zp=0): body値2 ⟺ [off奇∧off<=-1] ∨ o=1 ✓ descr同
  (off奇∧(off<=-1∨1<=off<=cap=1))。他は両側 0 (body inP d=-Y=false、descr else 0) ✓。
- (d=0, zp=1): 値2 ⟺ off偶∧off<=0 ✓。値1 ⟺ off=1 ✓ (両側bk(off,1)、拡張なし:
  bodyはd偶でbk枝のみ、descrはext=par(d-f)=par(-1)=1で不活性)。他 0 ✓。
- (d=0, zp=0): 値2 ⟺ off奇∧off<=-1 ✓。値1 ⟺ off>=1 ✓ (body: k=0の拡張枝、
  descr: ext枝 off>=th=1)。他 (off偶∧off<=0) 0 ✓。
- (d=1, zp=1): 値2 ⟺ [off偶∧off<=0] ∨ off=2 ✓ (body pin R=z+2、descr pin off=op=2)。
  値1 ⟺ off=1 ∨ off>=3 ✓ (body: bk∨off>=3、descr: bk∨ext off>=th=3)。
  残り off奇∧off<=-1 → 0 ✓。
- (d=1, zp=0): 値2 ⟺ off奇∧off<=-1 ✓ (両側pin不活性)。値1 ⟺ off=1 ✓ (両側
  bk(off,1)のみ)。他 0 ✓。
- (d=2, zp=1): 値2 ⟺ off偶∧(off<=0 ∨ 2<=off<=x+1) ✓ (body: ladder∨(o偶∧2<=o<=x+1)、
  descr: Tl∨(off偶∧2f=2<=off<=x+f=x+1))。値1 ⟺ off=1 ✓。他 0 ✓。
- (d=2, zp=0): 値2 ⟺ off奇∧(off<=-1 ∨ 3<=off<=x+1) ✓。
  値1: body [off=1] ∨ [off偶∧4<=off<=x] ∨ tail [x偶∧off>=x+2]。
  descr [off=1] ∨ [off偶∧2f+2=4<=off<=x+f-1=x] ∨ [off>=x+f+1=x+2]。
  tailの x偶 条件はパリティ連鎖 (z偶∧d=2 ⟹ x偶) により自動的に満たされる ✓。
  境界 off=x+1: x偶 ⟹ off奇 → descrの値1帯 (off偶) にもtail (off>=x+2) にも
  入らず 0、bodyも bandInt・tail外で 0 ✓。他 0 ✓。

R=0 (off=-z): zp=1 (z奇): off奇 → T-ladder par(off+1)=0 で不成立、他規則は off>=1 を
要求。zp=0 (z偶): off偶 → par(off)=0、par(off+zp)=0。よって descr=0 = body (R<=0→0) ✓。∎

## 3. 系A2 (基底 y=1) の証明

前提 (すべてproved):
(i) K0832: 単一トークン Hs(R,x,z) = v(x,z,R)。
(ii) K3504定理B0: bodyFor(0)(z,x,R) = v(x,z+1,R) (全行)、命題D0: descrFam(0) 2行
(d=0,1) = bodyFor(0)同行。
(iii) K3503定理1..8: y=1の全行 (深merge d<=-3、境界merge d=-2、対角 d=-1、ラダー
d=0,1、band d=2、beyond d>=3)・全R>=1でfit鎖恒等式 (記述子レベル)。
(iv) 定理A1: descrFam(1) = bodyFor(1) (d=-1..2)。
(v) K3506: descrBeyondGen(f) = bodyFor(f) (d>=f+2、全f>=0)。
(vi) merge記述子 P_S(R) (S=x+f) は定義により族fボディのmerge枝そのもの
(inT: R奇∧R<=qOdd(S) → 2、inP: S奇∧R>=qOdd(S)+1 → 1、他 0。両ボディで同一式)。

主張: すべての x>=1, z>=0, R>=0 で T(x,z,R) := H(R;(x,1);z) = bodyFor(1)(z,x,R)。

証明: x+z についての強帰納。R=0では両辺0 (H(0)=0、ボディ冒頭分岐)。

ゲーム再帰 (R>=1): T(x,z,R) = mex{A_T, B_T, C_T}、
- A_T = T(x-1,z,R-1) (x>1)。x=1 (合流、y=1): 単一トークン v(1,z+1,R-1)。
- B_T = v(x,z+1,R-1) (下トークン y=1 除去 → 単一トークン (x, z+1))。
- C_T = 1 ^ T(x,z-1,R-1) (z>=1、z=0では不在)。

子はすべて x+z が真に減少 (A: -1、C: -1) または真理既知 (B・合流A: K0832)。

帰納段 (x+z=n、n未満の全点で T=body_1 を仮定): K3503定理1..8 (y=1) により
body_1(z,x,R) = mex{A_D, B_D, C_D} (記述子値) が当該行で成立する。変換:

- A_D: d-1∈{-1,0,1,2} は descrFam(1) → body_1(z,x-1,R-1) (定理A1)。d-1>=3 は
  descrBeyondGen(1) → body_1(z,x-1,R-1) (K3506)。d-1<=-2 (merge) は P_{S-1}(R-1)
  (親のS=x+1、子のS'=(x-1)+1=x) = body_1(z,x-1,R-1) (定義的merge枝、(vi))。
  いずれも帰納仮説で A_T と一致 (x>1)。x=1 (合流) では descrFam(0)/merge/beyond
  (family 0) は K3504 (B0・D0) により v(1,z+1,R-1) = A_T ✓。
- B_D: d∈{0,1} は descrFam(0) = v(x,z+1,R-1) (K3504系)。d<=-1 (merge) は
  P_x(R-1) = bodyFor(0) merge枝 = v(x,z+1,R-1) (B0)。d>=2 (beyond) は
  descrBeyondGen(0) = bodyFor(0)(z,x,R-1) = v(x,z+1,R-1) (K3506+B0)。
  すべて B_T ✓。
- C_D: d+1∈{-1,0,1,2} は descrFam(1) (定理A1)、d+1>=3 は descrBeyondGen(1) (K3506)
  により 1^body_1(z-1,x,R-1) と一致 (zp反転 par(z-1)=1-zp、off同一:
  off_C = (R-1)-(z-1) = off ✓)。d+1<=-2 (merge、x<=z-3) は 1^P_{S'}(R-1)
  (子のS'=x+1) = 1^body_1(z-1,x,R-1) (定義的merge枝)。帰納仮説で C_T ✓。
  z=0ではC不在、両側で一致。

変換表は行型全てを覆う: 族1の対角・ラダー・band行 (定理A1)、族1beyond行 (K3506)、
merge行 (定義的P_S)、族0の全行 (K3504 B0・D0、beyondはK3506+B0)。よって
{A_D,B_D,C_D} = {A_T,B_T,C_T} (Cの有無も一致) なので mex は等しく、
body_1(z,x,R) = T(x,z,R)。∎

## 4. 機械監査 (TSサンドボックス、決定性、手証明と独立の実装)

- check A1 (密掃引): d∈{-1,0,1,2}・z=zmin..zmin+250 (zmin=max(0,1-d))・R=0..x+z+150、
  計404,612点 bad 0。
- check A2 (広域疎掃引): z=zmin+7i (i=0..100)・R=0..x+z+200 step 3、
  計121,739点 bad 0。
- check A3 (独立再帰サニティ): 2トークン再帰 H2 (公開着手構造 descrChildren の再実装、
  メモ化) vs makeOdd(1)、x=1..9・z=0..12・R=0..x+z+36、計5,616点 bad 0 (族1の全行型を
  再帰で直接確認、beyond行を含む)。

計531,967点、すべて bad 0。実装は repo 正本 (verify_ladder_y12.js・
verify_family0_bridge.js) から verbatim 取得した関数そのものであり、出版直前に
新規取得した正本に対して5チェックを再実行し、点数・bad 0 を再確認した。
有限監査は全称性の根拠ではなく、全称性は§2・§3による。

## 5. K3502への接続

K3502の残課題 (a) 基底y=1は本項目 (族1全行型) + K3506 (族0/1beyond行) + K3504
(族0既存・全行真値) + 定義的merge記述子で全て閉じ、系A2が基底を完成させた。
残るは (b) 帰納ステップ用の全称 descrFam=body (f>=2、全行 d=-f..f+1) のみ。
なお系A2により y=2の恒等式 (K3503追記6) のB子 (族1行) も真値変換が確定した
(body_1 = truth_1)。

## 6. 限界

- K3502全体はopenのまま (帰納ステップの descrFam=body (f>=2) が未証明)。
- node移植版検証器は公開時点でネイティブ未実行 (軽量環境制約)。
- 11x11 rootはUNKNOWN、verdicts not consumed、adoption-pending。

## 7. ファイル

- report.md: 本書 (手証明・系A2の帰納)。
- verify_family1_bridge.js: node検証器 (check A1/A2/A3、期待値固定、repo正本の
  verbatimスライスで自己完結)。
- output/audit.json: TSサンドボックス実測値の正本。