---
id: K1957
title: "E2普遍partner軌道定理: quartet（Q: a₁d₂²−9b₁n₂²=72）に参加する**任意の**原始neg分岐B（簡約(n,d)、n≥1、a=d²−9n²・b=d²−n²・D=ab）はpartner方程式X²−DY²=72aの種解(X₀,Y₀)=(a·d_s,3·n_s)（quartet partner Cから無条件に得る）と基本単位ε=u+v√D（非平方D>0で無条件存在）の軌道によって**無限の原始quartet partner族**を持つ（積分性a|X_k・3|Y_kは帰納、d'_k>3n'_k>0はX/Y>√Dとb>aから、原始性の全k判定は2つの有限純周期ウォーク mod 2^(v₂(a)+1)（bad⟺X≡0かつY偶）と mod 3^max(2,v₃(a)+2)（bad⟺X≡0 mod 3^(v₃+1)かつ9|Y）、共通素数pはp²|72からp∈{2,3}のみ、ステップ行列det=1で純周期、さらにεの mod L 位数m_Lを取ればε^{m_L}軌道は全kで種状態と合同⟹**無条件無限性**）で、K1953定理Cの限界「任意中心での無限族存在は一般未証明（partner方程式の可解性が障害）」を閉じ、K1952次回課題(c)「pair-2へのPell型方程式の次の解（単位群計算）」に**明示的**回答: neg(33973,17876)の基本単位は21桁（CF周期8）でk=1 partner neg(101332638908230708754861,78389399909210122125809) span 28桁、neg(46804,28013)の基本単位は12桁（周期4）でk=1 partner neg(24544174861529,15481710297233) span 18桁、いずれもcensus・Pell族・プルバック外の新分岐で全quartet検証チェーン通過 + neg(5,4)はpartner集合がPell(10)族と**ちょうど一致**（完全分類、ε₅₇₆₀=(19+6√10)⁴のもと4軌道分解 m→m+4） + 8中心×k=1..3=24新quartet（全検証） + マスター恒等式普遍系（L2⟹OO型≥1⟺G=1側≥1⟹任意quartetで少なくとも1順序で成立、34例機械確認） + CF単位の独立実装がK1953出版U1/U2をbyte-exact再生成しQ1/Q2中心軌道k=1..3がK1953出版partner・spanとbyte-exact一致（73/140/207桁・127/247/368桁）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, pell-equation, quadratic-field, unit-orbit, infinite-family, quartet-partner, mod-2-structure, mod-3-structure, master-identity, census, pullback, continued-fraction]
aliases: [universal partner-orbit theorem, partner equation X^2-DY^2=72a, clean suborbit argument, eps^mL argument, parity walk, 3-adic walk, pair-2 next partner, neg(5,4) complete classification, 4-orbit decomposition]
relations:
- type: extends
  target: K1953
  note: 定理C（Q1/Q2非族中心2つの単位軌道族）を「quartetに参加する全分岐」へ全称化。K1953限界「任意中心での無限族存在は一般未証明（partner方程式の可解性が障害）」を閉じる: 障害は実はなかった（種はquartet自身から、単位はPell可解性から無条件）。quartet()検証チェーン・U1/U2・Q1/Q2軌道k=1..3・span値をbyte-exactに再現する独立第二実装でもある（CF単位を固定値でなく連分数から導出）。
- type: related
  target: K1952
  note: 次回課題(c)「Q1/Q2のpair-2に対するPell型方程式の次の解の探索（単位群計算による新quartet予測機械）」をpair-2側で回答: neg(33973,17876)・neg(46804,28013)の次partnerを明示構成（両者の基本単位は21桁/12桁と小さい）。マスター恒等式の普遍系（L2⟹任意quartetで≥1順序成立）も彼らの7ヒット観測（一方G=2・他方G=1）の全称化。
- type: related
  target: K1947
  note: 110分岐表（sha256 e9935149・FNV aec548e3ef2e41a9）を検証データに使用。新partner 24+3個はすべてcensus 49 neg分岐の簡約座標と非一致を機械確認（census外の新分岐）。
- type: related
  target: K1946
  note: 分岐場D=abの単位計算をCF独立実装で実行。neg(53,41)場D=4,096,105（周期112・u 67桁）・neg(65,41)場D=4,032,145（周期103・u 121桁）はK1953出版単位とbyte-exact一致。pair-2場D≈8.7×10¹⁷/1.3×10¹⁹の単位は21桁/12桁と予想外に小さい（周期8/4）。
- type: related
  target: K1949
  note: 単位法則（同一場ペア・u(9D)=u(D)）と同じCF BigInt手法を13場に拡張。D≥10²¹級4場（neg(1368457,710905)場・Pell族k=5/k=6中心場・neg(221425,141121)場）はbit上限400k bits・ステップ上限3×10⁶で周期未到達（正記録、K1949の「CF上限超過55分岐」と同種の障害）。neg(36037,18721)場は周期1,313,152をpass2（mod-L単体計算）で到達、ウォーク完了。
- type: related
  target: K1954
  note: 並走セッションのOO+OO型quartet非存在（mod 8ペアレベル障害）・OE型neg中心非存在と相補的: K1954（出版14:37:26Z）はquartetに現れ得る分岐型を制約し、本定理は実際に現れる全原始分岐が無限原始partner族を持つことを保証する。分岐型の分類（OO/EO/OE）とG値（G=1⟺OO型）の対応も共有。
artifacts:
- path: research/experiments/e2-quartet-partner-orbits-20261209/scripts/quartet_partner_orbits.js
  role: verifier
  note: S0-S5（provenance FNV・種quartet 10組再検証・CF検証（U1/U2 byte-exact・ε₅₇₆₀=ε₁₀⁴）・neg(5,4)完全分類+4軌道分解・12中心の単位軌道（pass1完全単位/pass2 mod-L単体・パリティ/3進ウォーク・ε^mL合同・k=1..3全quartet検証・census非所属・マスター恒等式両順序）・交叉衝突調査）。1259チェック・TOTAL_BAD=0・3回実行byte-identical・決定論的
- path: research/experiments/e2-quartet-partner-orbits-20261209/scripts/branches_110.txt
  role: input
  note: K1947の110分岐表repo正本（K1949〜K1953キットと同一bytes・sha256 e9935149・FNV-1a64 aec548e3ef2e41a9）
- path: research/experiments/e2-quartet-partner-orbits-20261209/output/quartet_partner_orbits.log
  role: log
- path: research/experiments/e2-quartet-partner-orbits-20261209/README.md
  role: derivation-record
  note: 普遍定理の証明記録（積分性帰納・d'>3n'・ウォーク純周期性・ε^mL無条件無限性）・中心別結果表・pair-2明示partner・neg(5,4)完全分類・エピステミック状態（全称証明と有限計算と正記録失敗の区別）
---

# E2普遍partner軌道定理（K1957）

K1953定理CはQ1/Q2の2つの非族中心についてのみ単位軌道族を証明し、「任意中心での無限族存在は一般未証明（partner方程式の可解性が障害）」を限界として残した。本項目はその障害が実は存在しないことを示し、quartetに参加する**全14分岐**（Q1・Q2・退化・Pell族k=1..6・プルバックの2辺ずつ）について無限族を確定する。さらにK1952次回課題(c)の単位群計算をpair-2側で実行し、次partnerを**明示的分岐**として構成する。

## 記号

K1953と同一: neg(p,q)簡約(n,d)=(|p−q|,p+q)/g（gcd(n,d)=1、d>3n≥0）、a=d²−9n²、b=d²−n²、D=ab、quartet条件 Q: a₁d₂²−9b₁n₂²=72、Φ: neg(p,q)→pos((2p−q)/g',(2q−p)/g')、マスター恒等式 18p₁q₁p₂q₂−s₁²s₂²=9G₁²（pair-2がG=1の順序でQと同値）。原始分岐では **G=1⟺OO型（n,d両奇）**、G=2⟺EO/OE型。

## 普遍定理（全称証明）【K1953の限界を閉じる】

**定理**: quartet（Q=72）に参加する原始neg分岐B（簡約(n,d)、n≥1）は、quartet partner C（簡約(n_s,d_s)）から得られるpartner方程式 **X²−DY²=72a** の種解 (X₀,Y₀)=(a·d_s, 3·n_s) と、x²−Dy²=1の基本単位ε=u+v√Dに対し、軌道 (X_k,Y_k)=(X₀,Y₀)·ε^k のもとで:

1. **積分性**（帰納）: a|X_k（a|X_k と a|D=a·b から a|X_{k+1}=X_k u+Y_k v D）、3|Y_k（3|Y_k と「3|a、または Q(a;d'_k,n'_k)=72 mod 3 で強制される3|d'_k（3∤a時）」から 3|Y_{k+1}=X_k v+Y_k u）。よって (d'_k,n'_k)=(X_k/a, Y_k/3) は各kでQをBのpartnerスロットで満たす（partner方程式をaで割る純代数）。
2. **d'_k>3n'_k>0**: X_k,Y_k>0（u≥2,v≥1の正乗法）かつ X²−DY²=72a>0 ⟹ X/Y>√D ⟹ d'/n'=3X/(aY)>3√(b/a)>3（b−a=8n²>0）。Y_k=0はX_k²=72aの場合のみで、72a非平方（各中心で機械確認）により排除。
3. **原始性の全k判定**（有限ウォーク）: p|d'_k,n'_k ⟹ p²|72 ⟹ p∈{2,3}。(i) パリティウォーク: L₂=2^(v₂(a)+1)、bad ⟺ X_k≡0 (mod 2^(w+1)) ∧ Y_k偶（a奇ならX_k偶⟺d'_k偶）。(ii) 3進ウォーク: L₃=3^max(2,v₃(a)+2)、bad ⟺ X_k≡0 (mod 3^(v₃+1)) ∧ 9|Y（3∤aなら3|d'_kはQ mod 3で常に真、9|a（K1951よりv₃(a)=2）なら3|d'_k⟺27|X_k）。ステップ行列 [[u,Dv],[v,u]] はdet=1でLの下可逆 ⟹ 軌道は**純周期的** ⟹ 1周期の機械走査で全kのbad/有効が確定。
4. **無条件無限性（ε^{m_L}議論）**: M=εの mod L（L=L₂L₃）での位数m_LはGL₂(ℤ/L)の有限性から存在し、ε^{m_L}軌道は (X_k,Y_k)≡(X₀,Y₀) (mod L) を全kで満たす。種状態は有効（既知quartet partnerは原始分岐）⟹ **ε^{m_L}軌道の全kが原始partner**、族は無限。単位の明示計算を要求しない（D非平方のPell可解性のみで成立）。
5. **raw分岐構成**: gcd(d'_k,n'_k)=1 なら d',n' 両奇のとき p=(d'+n')/2, q=(d'−n')/2（OO型・G=1）、逆パリティのとき p=d'+n', q=d'−n'（G=2）。いずれも原始分岐でBとquartetをなす（K1953定理Aにより共有h₁・5点円・等span・Φ像がすべて従属）。

**帰結**: quartetに参加する全14分岐のうち非退化13分岐はすべて無限の原始partner族を持つ（neg(1,1)はn=0で退化、neg(5,4)は下記の完全分類）。K1952予想「各pair-2が無限解族を持つ」は全辺・全役割で成立。

## pair-2側の明示的次partner【K1952次回課題(c)への回答】

- **neg(33973,17876)**（Q1のpair-2）: D=865,521,314,263,463,040。基本単位は**21桁**（CF周期8）— 中心側neg(53,41)の67桁より遥かに小さい。k=1 partner **neg(101332638908230708754861, 78389399909210122125809)**（shared span 1,704,847,084,104,789,736,989,657,926・28桁）、k=2,3も構成・全検証済み。
- **neg(46804,28013)**（Q2のpair-2）: D=12,689,906,695,413,194,880。基本単位**12桁**（周期4）。k=1 partner **neg(24544174861529, 15481710297233)**（span 564,516,399,417,977,489・18桁）。
- いずれもcensus 110分岐・Pell(10)族k=0..15・プルバック対のいずれの簡約座標とも一致しない**新分岐**。K1952種走査（t≤5×10⁷、新種なし）と整合: これらのquartetのneg衝突wはbox外。
- プルバック中心 neg(548,325) の単位も15桁（周期16）と小さく、k=1 partner neg(127155436722700141729, 81040092066135881617) を構成。族中心 neg(25,13)（単位13桁・周期22）のk=1 partner neg(18501585510893, 14760579232516) など、**24個の新quartet**（8中心×k=1..3）が全検証済み。

## neg(5,4)の完全分類【新】

partner方程式 X²−5760Y²=5184（X=72d', Y=3n'）は72で割って **d'²−10n'²=1** と同値 ⟹ **neg(5,4)のpartner集合はPell(10)族とちょうど一致**（過不足なし、完全分類）。ε₅₇₆₀=(19+6√10)⁴=1039681+13699√5760（√10係数が24で割り切れる最小冪）のもと、partner解は**4軌道に分解**: メンバーm→m+4（m=0,1,2,3が代表、軌道0はY=0の退化類）。メンバー0..15で機械検証。

## マスター恒等式の普遍系【新系】

原始分岐で G=1⟺OO型 であり、L2（Q mod 8⟹OO型≥1）から **任意のquartetはG=1の辺を≥1本持つ** ⟹ マスター恒等式はpair-2にその辺を置く順序で成立（G₂²·Q=72橋）。既知10 quartet＋新24 quartetの全34例で機械確認（両順序成立0例・双方G=2は0例）。K1952の「7ヒットはすべて一方G=2・他方G=1」観測の全称化。

## クロスチェック（独立第二実装）

- CF連分数エンジンがK1953出版単位U1（周期112・67桁）・U2（周期103・121桁）を**byte-exactに再生成**（K1953は固定値埋め込み、本キットは導出）。
- Q1/Q2中心の軌道k=1..3 partnerとshared spanがK1953出版値と**byte-exact一致**（73/140/207桁・127/247/368桁、span値をアンカー検査）。
- 種quartet 10組（Q1・Q2・QD・FAM k=1..6・プルバック）をcensus min行フラグ付きで再検証、FAM k=5/6 spanアンカー一致。
- ウォーク成功8中心すべてでbad集合は**空** ⟹ 基本単位軌道の全kが原始partner（クリーン族）。C-NEG5341の3進ウォーク周期2はK1953 mod 9周期2と一致。新partner間の交叉衝突0。

## 有限結果（機械検証）

- 1259チェック・TOTAL_BAD=0・RESULT: PASS。3回実行byte-identical（決定論的、日時・乱数なし）。
- 中心別: neg(25,13) D=12,025（周期22・単位13桁）・neg(949,493) D=24,321,546,145（周期197・235桁）・neg(53,41) D=4,096,105（周期112）・neg(65,41) D=4,032,145（周期103）・neg(548,325) D=224,098,243,200（周期16・15桁）・neg(33973,17876) D=865,521,314,263,463,040（周期8・21桁）・neg(46804,28013) D=12,689,906,695,413,194,880（周期4・12桁）の7場で完全単位を導出しk=1..3を全検証（Q1/Q2中心はK1953再現、他5中心は新partner計24quartet中18個）。
- neg(36037,18721)場 D=50,572,315,863,893,305 は周期1,313,152（pass2・mod-L単体計算）で到達、ウォーク完了・全k有効（m_L=1）。

## 限界

- 4場（neg(1368457,710905)場 D≈1.05×10²³、Pell族k=5/k=6中心場 D≈2.2×10²⁶/4.5×10³⁵、neg(221425,141121)場 D≈5.7×10²⁰）はCF予算超過（bit上限400k bits・ステップ上限3×10⁶）で周期未到達。**無限性主張は普遍定理によりこれらでも成立**するが、明示partner・ウォーク構造・m_Lは未到達（正記録）。周期の到達には桁数に比例したBigInt CFが必要で長期レーン課題。
- 「quartetに参加していない分岐」への拡張は種の存在を要求し、そのままでは適用外（partner方程式の可解性72aが種を持つかは独立問題; K1952種走査t≤5×10⁷は新種なし）。
- 必要性方向（衝突⟹Q）の一般一意性はK1953と同様に有限検証のみ。
- min-span行=quartet点の一般則は未証明（新quartetのmin行はbox外で検証不能）。
- check.py/build.py未実行（repo checkoutなし・慣例開示）。パソコン到達不可（scheduled task実行）。
