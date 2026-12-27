# SIGMA-ZERO同値 (SZ)・ODD-MIRROR (OM)・far-2個数の行s-1等価形・例外は全1族のみ (0845z fast lane, 2026-12-27)

## 概要

K3521 §5 が「未証明・次課題」として記録した sigma avoid-1 ⟺ tau 遠方 1 回避の還元を、
A子・B子の非零がすべて既証定理で満たされることを示すことで **単一条件の同値に鋭化** し
(SZ・s偶)、s奇の鏡像 (OM) も同様に単一条件同値として確定した。さらに有限完全走査で
**例外点が全1族のみ** であることを確定し、K3521 の P5/P6/T1 観測の非一様点をすべて
全1族の明示点に局在させた。far-2 個数規則 (K3511 主命題・min>=2 は予想) が
**行 s-1 の特殊値個数** と等価であることを K3511 定理F (proved) から導き、
s<=18 全 367 族で個数規則含めて再確認した。

新規 proved: 定理SZ・定理OM・系 (単一条件化)・個数等価形。
新規 census (完全): 例外点の全1族局在 (s偶<=18+s=20 spot / s奇<=17+s=19 spot)。
既存の再導出 (重複確認済み): K3511 定理R/F の 2項mex公式は本キットの探索過程で
独立に再導出されたが既出版であり、本キットには含めない (教訓として log に記録)。

## 1. 設定

κ=1 残余ゲーム H(R;X;z)。X は降順ソート済みトークン多重集合、s=sum(X)、n=|X|。
子: (A) x>=2 → x-1 (z不変)・(B) x=1 → 除去・z+1・(C) z>=1 → z-1・値 XOR 1。H=mex。
走査完全性: R<=s+z+n-2 (先は K1312 T-CSUM: R>=s+z+n-1 で H=s%2・proved)。
PM(s,R)=2 (R奇<=M) / 0 (R偶<=M) / s%2 (R>M)、M=q(s+1)、q(k)=k奇ならk、偶ならk-1。
行記号: rho=H(·;X;s-1)・sigma=H(·;X;s-2)・tau=H(·;X;s-3)。

既証前提 (すべて出版済み):
- K3519 定理U (UNIVERSAL ROWS): 任意X・行z<=s-1 は窓 [0,z+1] で普遍パターン
  H(t)=2(t mod 2) (t<=z)・H(z+1)=1。
- K3520 定理OE + FE: has-1・s奇 なら行s=PM全域・ゆえに rho(u)≠0 (u>=s)。
  (s偶は K3521 PX: 行s=PM全域・rho(u)≠1 (u>=s+1)。)
- PM-EXACT-IF-1 (K3520+K3521・proved): 1∈X なら行s=PM ちょうど。
- MERGE-GENERAL (K3510/K3519・proved): z>=s+1 で H(R;X;z)=v(s,z,R)。
- K3511 定理F (far-zone・条件だったが MERGE-GENERAL at sum s-1 の全称証明で
  無条件化): R>=M+1 で H(R;X;s)∈{s%2,2} で 2 ⟺ rho_X(R-1)=(s-1)%2。
- K3520 補題HR: has-1 X の rho(t)=mex{PM(s-1,t-1), c_s(t-1), 1⊕sigma(t-1)}
  (A子=PM (PM-EXACT)・B子=c_s=v(s-1,s,·) (MERGE-GENERAL)・C子。前提はすべて
  proved になったため無条件)。
- K3509 CF (proved): 全1族 (1^k) の全行閉形式。

## 2. 定理SZ (SIGMA-ZERO EQUIVALENCE・手証明・全称)

**定理SZ**: 1∈X・|X|>=2・s=sum(X) 偶・s>=4 のとき、任意の R>=s で

  H(R;X;s-2) = 0  ⟺  H(R-1;X;s-3) ≠ 1。

**証明**: sigma(R)=H(R;X;s-2) の子集合を評価する。
- A子 (各 x>=2 → x-1): H(R-1;X';s-2)。X' は 1 を含み (もとの1が残る)、
  sum(X')=s-1 (奇)、z=s-2=(s-1)-1 すなわち X' の rho 行。K3520 OE+FE により
  行 s-1 (=s'-1... 注意: X' にとって z=s-2=s'-1 は pre-merge 行の1つ下) —
  ここで FE は「行 s'=PM 全域 ⟺ 近傍 + rho(u)≠0 (u>=s')」であり、OE が行 s'=PM を
  与えるため rho'(u)≠0 (u>=s-1)。u=R-1>=s-1 ゆえ A子≠0。
  (全1族は x>=2 を持たず A子は空。)
- B子 (1を除去): H(R-1;Y;s-1)、Y=X\{1}、sum(Y)=s-1、z=s-1=sum(Y) すなわち
  Y の pre-merge 行。
  - ones>=2: Y は has-1 → PM-EXACT-IF-1 により =PM(s-1,·)。t=R-1>=s-1 のとき
    PM(s-1,t)∈{2,1} (t=s-1=M は奇→2・t>M は s-1奇→1)。B≠0。
  - ones=1: Y は 1-free → K3511 定理F: t>=M+1=s で ∈{1,2}、t=s-1 は近傍
    (PM-NEAR) で PM(s-1,s-1)=2。B≠0。
- C子: 1⊕tau(R-1)。
mex=0 ⟺ 0∉子集合 ⟺ A子≠0 ∧ B子≠0 ∧ tau(R-1)≠1。前二者は上述のとおり
proved なので、mex=0 ⟺ tau(R-1)≠1。∎

**系 (単一条件化)**: (i) sigma≡0 (R>=s) ⟺ tau が R>=s-1 で 1 を回避。
(ii) K3521 §5 の 3条件還元「sigma(v)=1 ⟺ tau(v-1)=1 ∧ 全A子≠1 ∧ B子=2」における
A子・B子の非零は既証であり、**tau の 1 回避のみで** sigma≡0 → (K3521 均一式
rho(u)=mex{1,1⊕sigma(u-1)}・proved により) rho≡0 (u>=s+1) まで連鎖する。
マスキング条件 (tau=1 のとき A子=1 または B子=1) は P5/P6 均一性の成立には不要。

## 3. 定理OM (ODD-MIRROR・手証明・全称)

**定理OM**: 1∈X・|X|>=2・s 奇・s>=5 のとき、任意の t>=s+2 で

  H(t;X;s-1) ∈ {1,2} かつ H(t;X;s-1)=2 ⟺ H(t-1;X;s-2)=0。

**証明**: HR 崩壊 (無条件化済み): rho(t)=mex{PM(s-1,t-1), c_s(t-1), 1⊕sigma(t-1)}。
- A子 = PM(s-1,t-1): s-1 偶、M=q(s)=s。t-1>=s+1>M ゆえ PM=(s-1)%2=0。
- B子 = c_s(t-1)=v(s-1,s,t-1): x=s-1 偶、m=q(x)=s-2、t-1>=s+1>s-2 ゆえ
  遠方値 x%2=0。
- C子 = 1⊕sigma(t-1)。
ゆえ rho(t)=mex{0, 1⊕sigma(t-1)}: sigma=0 → mex{0,1}=2・sigma=1 → mex{0,0}=1・
sigma=2 → mex{0,3}=1・sigma=3 → mex{0,2}=1。∎

**系**: s奇の rho 遠方一様 1 (t>=s+2) ⟺ sigma が u>=s+1 で 0 を回避。
(t=s は窓端=1 (定理U)・t=s+1 は特殊形 mex{0,2,1⊕sigma(s)} で、census により
sigma(s)=2 が s<=17 全 has-1 で成立 → mex{0,2,3}=1。)

## 4. 個数等価形 (far-2 count ⟺ 行s-1特殊値個数・proved)

K3511 定理F (proved) により、1-free X (|X|>=2) の far-2 個数は

  K(X) = #{u ∈ [s+1, 2s+n-3] : H(u;X;s-1) = (s-1)%2}

(範囲外は K1312 T-CSUM で rho=s%2≠(s-1)%2)。機械確認: s<=18 全 367 族で
直接個数と一致 (C1・bad 0)。**個数規則予想 K=floor((min+s%2-1)/2) (K3511) は
「行s-1 が遠方窓 [s+1,2s+n-3] で値 (s-1)%2 をちょうど K 回取る」と等価**。
s<=18 全 367 族で規則含め 0 不一致 (C1)。

**条件付き命題 (手)**: K3513 ZSTAR-2M (混合族: 行s-1 が (s-m,m) に崩壊・予想) が
X で成立すれば、上の等価形・T-CSUM・K3512 (2トークン個数規則・proved) により
K(X)=K(s-m,m)=floor((m+s%2-1)/2)。すなわち **ZSTAR-2M + K3512 ⟹ 混合族の個数規則**
(Z0-形は zstar=0 で自明に同じ・全等族は別路線が必要)。

## 5. 例外点の全1族局在 (census・完全)

- **s偶** (sigma・R>=s): sigma=2 は全 1 族 (1^k) の R=s+3 のみ。s=4..18 完全で
  8 点・s=20 spot で 9 点目 (K3521 P6 の {0:15,078,2:9} の 9 点と整合・9点目は
  s=20 spot の全1族)。非全1族は sigma≡0 (s<=18 完全)。定理SZにより
  **tau の 1 も全1族 R=s+2 のみ** (tau-avoid-1 は非全1族で s<=18 完全成立。
  K3521 の rem-class s=6..14 census を非全1族全体・s<=18 に拡張)。
- **s奇** (rho・t>=s+2): rho=2 は全 1 族の t=s+2 のみ。s=5..17 完全で 7 点・
  s=19 spot で 8 点目。非全1族は rho≡1。定理OM により sigma=0 も同点のみ。
- 例外点はすべて K3509 CF (proved) と一致 (A1: 全1族 k=2..20・行 s-3/s-2/s-1
  完全照合 2,427点 bad 0)。**例外は proved 閉形式で完全記述される**。
- K3521 report §5 の「非一様点は 5 点 = sigma=1 の発生」は s 範囲 (s<=13 相当
  で 5 点) と表現の問題: 機械実測では非一様点は **sigma(t-1)=0 の点**
  (C子 1⊕sigma=1 の発生点) であり、値の意味を誤読しうる記載として明記する
  (定理OM の数値検証 O1 が 9,636 点 bad 0 で確定)。

## 6. 残る開放問題 (次課題)

- 非全1族 has-1・s偶: tau(R)≠1 (R>=s-1) の全称証明 (行s-3 band-edge・K3515/K3516
  領域)。成立すれば SZ→均一式経由で sigma≡0・rho≡0 が全称 proved になる。
  s<=18 完全機械検証済み・例外構造は全1族のみ。
- 非全1族 has-1・s奇: sigma(u)≠0 (u>=s+1) の全称証明 (OM 経由で rho≡1)。
- 全等族の個数規則 (ZSTAR が覆盖しない族)・K3516 START RULE の全称化。

## 7. 電池 (すべて node 決定的・fail-closed・2回実行 byte-identical)

- **S1** SZ 点別 s偶4..18 完全: 14,794点 bad 0。
- **S2** sigma=2 局在+tau=1+非全1族≡0: 14,794点・sig2 9点 (8+spot)・bad 0。
- **O1** OM 点別 s奇5..17 完全: 9,636点 bad 0。
- **O2** rho=2 局在+rho(s)=rho(s+1)=1+sigma(s)=2 (s奇): 9,636点・rho2 8点 (7+spot)・bad 0。
- **C1** 個数等価形+個数規則 1-free s<=18 完全: 367族・0不一致。
- **A1** 全1族 CF 照合 k=2..20・行s-3/s-2/s-1 + Hraw 交差: 2,427点 bad 0。
- **TAMPL** 5種全検知: T1 SZ反転 1,629違反・T2 sigma≡0主張 5違反 (全1族例外点
  ちょうど)・T3 等価形偶奇反転 121族・T4 CF例外点0主張 5違反・T5 OMトリガ反転
  927違反。
- **PY-XCHECK** 独立 Python (別実装・生再帰): 3,566点 bad 0 (SZ s偶4..12・OM s奇
  5..11・等価形 s<=12・全1族例外点)。
- 決定性: audit.json 2回実行 byte-identical (sha256 fa8c5984a9a667c431050b325165b9bef55174de1f7fa9f4bd5cedaa593f5d04)。

総検証点数: 53,094 (node) + 3,566 (python) bad 0。

## 8. 限界

- 定理SZ/OM の機械範囲は R<=2s+n-2 (先は K1312 T-CSUM tail で covered:
  sigma tail = s%2、s偶なら 0 ≠ 1 で SZ は tail でも成立・OM も同様に整合)。
- tau-avoid-1・sigma-avoid-0 の全称証明は本キットの範囲外 (上記 §6)。
- 例外点の全1族局在は s<=18(+spot 19,20) の有限完全走査であり全称主張ではない
  (ただし全1族側の値は CF で proved)。
- 標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。verdicts不消費・
  adoption-pending。WIN/LOSS adjudication は chain owner 専権。
- check.py/build.py 未実行 (慣例開示)。generated/・README.md の再生成は統合時に実施。

## 9. ファイル

- verify.js: 主検証器 (S1/S2/O1/O2/C1/A1/TAMPL・fail-closed・決定的)
- engine.js / vtoken.js: 出版ピンと sha256 一致 (865b2f71... / 0be18a3d...)
- cf.js: K3509 全1族 CF (K3511 キットと sha256 一致 cc006de0...)
- xcheck.py: 独立 Python 交差検証 (別コード経路・生再帰)
- output/audit.json: verify.js 実測値正本 (2回実行 byte-identical)
- output/xcheck.txt: Python 交差検証正本
- MANIFEST-sha256: kit 全ファイルの sha256 正本
