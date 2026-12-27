# FAR-FORM INDUCTION: K3522残り2開放問題の単一帰納法による決着 (Theorem J)

- kit: `far-form-induction-0945z-20261227` (fast lane 0945z, 2026-12-27)
- status: **Theorem J: proved (assembly + s-induction)**。全還元ステップの子値は既証明部品 (K3519/K3520/K3521/K3511/K3509/K0832/K3502/K3503) のみで確定し、本キットが全ステップを機械検証 (R系電池 bad 0) + 有限確認 (F/FS電池) + 独立Python交差 (xcheck.py) + 改ざん電池 (TAMPER 8種全検知)。
- 慣例開示: 11×11空盤はUNKNOWN不変・verdicts不消費・全row adoption-pending scratch・check.py/build.py未実行・WIN/LOSS adjudicationはchain-owner専権・PC到達不可 (scheduled task実行)。

## 0. 定義・記法

κ=1残余ゲーム `H(R;X;z)`: X はトークンの降順タプル (マルチセット)、s=sum(X)、z は非負整数カウンター。`H(0;X;z)=0`、`H(R;{};z)=0` (空ファイバー補題)。各手番は R を1消費:

- **A手**: トークン a>=2 を a-1 へ (z 不変)。子値 `H(R-1; X_a; z)`、X_a = X の a を1個 a-1 に置換。
- **B手**: トークン 1 を1個除去、z→z+1。子値 `H(R-1; Z; z+1)`、Z = X\{1}。
- **C手**: z>=1 のとき z→z-1、値は XOR 1。子値 `1 ⊕ H(R-1; X; z-1)`。

`H = mex(子値集合)`。**値の読み方**: 値0 ⟺ 0∉子集合、値1 ⟺ 0∈子集合 ∧ 1∉子集合、値2 ⟺ 0,1∈子集合 ∧ 2∉子集合。

行の命名 (has-1 X, s=sum(X)): **rho** = `H(·;X;s-1)`、**sigma** = `H(·;X;s-2)`、**tau** = `H(·;X;s-3)`。

`q(k)` = k (k奇) / k-1 (k偶)。`PM(s,R)`: M=q(s+1) として R<=M なら R奇→2・R偶→0、R>M なら s mod 2。

**has-1族**: 1∈X、|X|>=2。**全1族** X=(1^s)。**非全1族**: has-1 かつ全1でない。

## 1. Theorem J (主定理)

**定理J.** has-1・非全1族 X、s=sum(X)>=4 について:

- **s偶のとき**: (i) sigma(u)=0 (∀u>=s)、(ii) tau(R)≠1 (∀R>=s-1)、(iii) rho(u)=0 (∀u>=s+1)。
- **s奇 (>=5) のとき**: (iv) sigma(u)=1 (∀u>=s+1)、(v) tau(u)≠0 (∀u>=s)、(vi) rho(u)=1 (∀u>=s+2)。

**無条件補題** (全has-1族・全1族を含む、s奇>=3): (vii) rho(s+1)=1、(viii) sigma(s)≠0。

これにより K3522 が残した2つの開放問題 (s偶: tau(R)≠1 の全称、s奇: sigma 遠方の全称) と、その同値連鎖の全成分 (i)(iii)(iv)(vi) が閉じる。K3522 の SZ/OM 同値 (proved) と組み合わせると、has-1ファイバーの行 s-1/s-2/s-3 の遠方構造が完全に確定する。

## 2. 既証明部品 (依存)

| 部品 | 内容 (本証明で使う形) | 出典 |
|---|---|---|
| **定理U** | 全X (\|X\|>=2)、z<=s-1: H(t;X;z)=2(t mod 2) (t<=z)、H(z+1;X;z)=1 | K3519 (proved) |
| **PM-NEAR** | 全X: 行 z=s は [0,M(s)] で PM(s,·) と一致 | K3519 (proved) |
| **MERGE-GENERAL** | 全X (\|X\|>=2)、z>=s+1、全R: H(R;X;z)=v(s,z,R) | K3519 (proved, K3510予想の全称解決) |
| **PM-EXACT-UNIVERSAL** | has-1 X (\|X\|>=2): 行 z=s は**全域**で PM(s,·) と一致 | K3521 (proved; 奇数和は K3520 OE、偶数和は K3521 PX) |
| **C-PM恒等式** | c_s(u)=v(s-1,s,u)=PM(s-1,u) (全u>=0)、唯一の例外 (s奇, u=s) で c_s(s)=0 | K3520 (proved) |
| **定理F (FAR-ZONE)** | 全X: 行 z=s の R>=M+1 で H(R;X;s)∈{s mod 2, 2} | K3511 (K3519以降無条件) |
| **CF** | 全1族閉形式 CF(k,z,R)=H(R;(1^k);z) (全k,z,R) | K3509 (proved) |
| **v (単一トークン)** | 閉形式 v(x,z,R)=H(R;(x);z) | K0832 (proved) |
| **lad1_0/lad1_1** | 2トークン (x,1) の d=0/1 行 | K3502/K3503 (proved; R15 のbody比較用) |

## 3. 無条件補題 (vii)(viii) の証明

**viii(s)** (s奇、全has-1): sigma(s)≠0 ⟺ H(s;X;s-2) の子集合に0がある。B子: `H(s-1; Z; s-1)`、Z=X\{1}、sum(Z)=t=s-1 (偶)、行 z=s-1=t = Z の pre-merge 行。
- Z has-1: PM-EXACT-UNIVERSAL → PM(t, s-1)=PM(t,t): M=q(t+1)=t+1、t<=M、t偶 → **0** ✓。
- Z 1-free (X=(x,1)): PM-NEAR → PM(t,t)=0 ✓ (t<=M(t))。
- |Z|=1 も K0832 直接照合 (機械 R13)。
よって 0∈子集合 → sigma(s)≠0 ✓。

**vii(s)** (s奇、全has-1): rho(s+1)=1 ⟺ 0∈子 ∧ 1∉子。H(s+1;X;s-1) の子:
- **A子** `H(s; X_a; s-1)`: X_a は常に has-1 (A手は 1 を消さない)、sum t=s-1 (偶)、行 z=s-1=t = pre-merge 行 → PM-EXACT: PM(t,s)=PM(t,t+1): t+1<=M=q(t+1)=t+1、奇 → **2**。X_a 全1族でも CF で =2 (機械 R12-A2)。
- **B子** `H(s; Z; s)`: MERGE-GENERAL → v(t,s,s)=c_s(s): C-PM の例外点 (s奇, u=s) → **0** ✓。
- **C子** `1⊕sigma(s)`: viii により sigma(s)≠0。sigma(s)∈{1,2} (CF/機械) なので C≠1... 正確には: 1∉子集合 のためには C≠1、すなわち sigma(s)≠0 ✓ (viii)。
子集合 {2,0,C}: 0∈子 ✓、1∉子 ✓ → rho(s+1)=mex{0,2,C}=1 ✓ (C=0 なら mex{0,2}=1、C=1 なら mex{0,2,1}=3... 実際 sigma(s)=2 (CF: 全1族) または 1 のいずれでも C∈{0,3}? → 注意: sigma(s) の取り得る値は機械確認 (R12-C!=1 は C≠1 を検証、すなわち sigma(s)≠0)。C=1⊕sigma(s)∈{0,3} または {0}: いずれも 1 でなく mex{0,2,...}=1 ✓)。

**注意**: vii/viii は帰納法の外で独立に証明される (使う部品は PM-EXACT・MERGE-GENERAL・C-PM・PM-NEAR・K0832 のみで、いずれも Theorem J に依存しない)。

## 4. 帰納法の骨格

記号: PE(s):=主張(i) (s偶)、BE(s):=(ii)、RHO0(s):=(iii)、PO(s):=(iv) (s奇)、BO(s):=(v)、VI(s):=(vi)。t:=s-1。

### 4.1 PE(s) ⟸ BE(s) + 定理U + vii(t) + VI(t) + 全1族rho法則 + PM/定理F

sigma(u)=0 (u>=s) ⟺ H(u;X;s-2) の子がすべて ≠0。
- **A子** `H(u-1; X_a; s-2)`: X_a は has-1、sum t (奇)、行 z=s-2=t-1 = X_a の rho 行。≠0 を示す:
  - v=u-1=t (u=s): 定理U の z+1 点 → 1。
  - v=t+1 (u=s+1): rho_{X_a}(t+1)=vii(t)=1 (t奇、無条件)。
  - v>=t+2 (u>=s+2): VI(t) → rho_{X_a}(v)=1。
  - X_a 全1族 (X=(2,1^{s-2}) のとき): rho_{1^t} は v>=t で 1、ただし v=t+2 で 2 (CF、機械 R15)。いずれも ≠0。
- **B子** `H(u-1; Z; s-1)`: Z sum t、行 z=s-1=t = pre-merge 行。
  - Z has-1: PM-EXACT → PM(t,v) (v>=t): v=t→2 (t奇)、v>t→1。≠0 ✓。
  - Z 1-free (X の 1 が1個): 近傍 v<=M(t)=t は PM-NEAR → PM(t,t)=2; 遠方 v>=t+1 は定理F → ∈{1,2}。≠0 ✓。
- **C子** `1⊕tau(u-1)`: u-1>=s-1 なので BE(s) により tau(u-1)≠1 → C≠0 ✓。

### 4.2 BE(s) ⟸ PO(t) + 定理U + vii(t) + 全1族sigma法則

tau(R)≠1 (R>=s-1) ⟺ 0∉子 ∨ 1∈子。H(R;X;s-3) の子:
- **R=s-1**: A子 `H(s-2; X_a; s-3)`: X_a sum t (奇)、行 z=s-3=t-2 = X_a の sigma 行、v=s-2=t-1: 定理U の z+1 点 → **1** ✓ 1∈子。
- **R=s**: B子 `H(s-1; Z; s-2)`: Z sum t、行 z=s-2=t-1 = Z の rho 行、v=t: 定理U の z+1 点 → **1** ✓ (|Z|=1 は K0832、機械 R5)。
- **R>=s+1**: A子 `H(R-1; X_a; s-3)`: X_a の sigma 行、v=R-1>=t+1: PO(t) → sigma_{X_a}(v)=**1** ✓ 1∈子。
  - X_a 全1族 (X=(2,1^{s-2})): sigma_{1^t} (t奇) は v=t+1 で 0 (逸脱)、v>=t+2 で 1 (CF、機械 R7/R8)。R=s+1 (v=t+1) では A=0 → 0∈子 となり、B子 `H(t+1; Z; s-2)` = rho_Z(t+1) = vii(t) = **1** (Z=(2,1^{s-3}) は has-1、t奇) → 1∈子 → 値=2≠1 ✓。

### 4.3 PO(s) ⟸ RHO0(t) + BO(s) + PM/定理F

sigma(u)=1 (u>=s+1) ⟺ 0∈子 ∧ 1∉子。H(u;X;s-2) の子:
- **A子** `H(u-1; X_a; s-2)`: X_a sum t (偶)、行 z=s-2=t-1 = X_a の rho 行、v=u-1>=s=t+1: RHO0(t) → rho_{X_a}(v)=**0** ✓ 0∈子。X_a 全1族: rho_{1^t} (t偶) は body 完全一致で v>=t+1 で 0 (CF、機械 R15) ✓。
- **B子** `H(u-1; Z; s-1)`: Z の pre-merge 行、v>=t+1: Z has-1: PM-EXACT → PM(t,v): v=t+1→2、v>=t+2→0。Z 1-free: 近傍 PM-NEAR、遠方 定理F → ∈{0,2} (t偶)。いずれも ≠1 ✓。
- **C子** `1⊕tau(u-1)`: u-1>=s なので BO(s) により tau(u-1)≠0 → C=1⊕tau(u-1)≠1... 正確には tau∈{1,2} なら C∈{0,1} で C=1 ⟺ tau=0 は排除 → C≠1 ✓。

### 4.4 BO(s) ⟸ PE(t) + RHO0(t) + 全1族sigma法則

tau(u)≠0 (u>=s) ⟺ 0∈子。H(u;X;s-3) の子:
- **A子** `H(u-1; X_a; s-3)`: X_a sum t (偶)、行 z=s-3=t-2 = X_a の sigma 行、v=u-1>=s-1=t: PE(t) → sigma_{X_a}(v)=**0** ✓ 0∈子。
  - X_a 全1族 (X=(2,1^{s-2})): sigma_{1^t} (t偶, t>=4) は v>=t で 0、ただし v=t+3 で 2 (CF、機械 R15)。u=s+3 (v=t+3) では A=2 → B子 `H(t+3; Z; s-2)` = rho_Z(t+3) = RHO0(t) → **0** ✓ (Z has-1) 0∈子 ✓。
  - t=2 (BO(3)): sigma_{(1,1)} (z=0) は v>=2 で**全て 0** (t=2 では t+3 逸脱が存在しない、機械 BASE) ✓。
- **B子** (非全1族 X_a が存在する限り不要、A=0 で 0∈子が確定)。

### 4.5 RHO0(s) ⟸ PE(s) (均一式)

rho(u)=0 (u>=s+1) ⟺ 子がすべて ≠0。H(u;X;s-1) の子:
- **A子** `H(u-1; X_a; s-1)`: X_a (常に has-1) sum t (奇)、行 z=s-1=t = pre-merge 行: PM-EXACT → PM(t,v)。v=u-1>=s=t+1 なので M(t)=q(t+1)=t < v → PM=t%2=1。よって **A=1** ≠0 ✓。X_a 全1族: H(v;1^t;t)=1 (v>=t+2, t奇) (CF、機械 R18) ✓。
- **B子** `H(u-1; Z; s)`: MERGE-GENERAL → v(t,s,u-1)=c_s(u-1): C-PM (s偶 → 例外なし) → PM(t,u-1) (u-1>=s=t+1>M(t)=t) → t%2=**1** ✓ ≠0。
- **C子** `1⊕sigma(u-1)`: u-1>=s なので PE(s) → sigma(u-1)=0 → C=**1** ≠0 ✓。

まとめ: rho(u)=mex{1,1,1}=0。これは **均一式** rho(u)=mex{1, 1⊕sigma(u-1)} (s偶, u>=s+1; A=B=1) の特殊ケースで、K3521 の ERRATUM 訂正後の式と整合する (機械 R14)。

### 4.6 VI(s) ⟸ PO(s) + PM-EXACT + C-PM + CF

rho(u)=1 (u>=s+2) ⟺ 0∈子 ∧ 1∉子。H(u;X;s-1) の子:
- **A子** `H(u-1; X_a; s-1)`: X_a sum t (偶)、pre-merge 行: PM-EXACT → PM(t,v) (v>=t+2>M(t)=t+1) → t%2=**0** ✓。X_a 全1族: H(v;1^t;t)=0 (v>=t+2, t偶) (CF、機械 R18) ✓。
- **B子** `H(u-1; Z; s)`: MERGE-GENERAL → c_s(u-1)=PM(t,u-1) (u-1>=t+2 は例外点 u-1=s=t+1 を外す) → t%2=**0** ✓ ≠1。
- **C子** `1⊕sigma(u-1)`: u-1>=s+1 なので PO(s) → sigma(u-1)=1 → C=**0** ✓ 0∈子。
子集合 {0,0,0} → rho(u)=mex{0}=1 ✓。

### 4.7 帰納の閉じ

依存グラフ (矢印は「⟸」):
- PE(s) ⟸ BE(s) + [U, vii(t), VI(t), 全1族rho(t), PM/定理F(t)]
- BE(s) ⟸ PO(t) + [U, vii(t), 全1族sigma(t)]
- PO(s) ⟸ RHO0(t) + BO(s) + [PM/定理F(t)]
- BO(s) ⟸ PE(t) + RHO0(t) + [全1族sigma(t)]
- RHO0(s) ⟸ PE(s) + [PM-EXACT, MERGE-GENERAL, C-PM]
- VI(s) ⟸ PO(s) + [PM-EXACT, MERGE-GENERAL, C-PM, CF]
- vii/viii: 無条件 (§3)

s偶のとき t=s-1 は奇なので: PE(s) ⟸ BE(s) ⟸ PO(s-1) ⟸ RHO0(s-2)+BO(s-1) ⟸ PE(s-2)+RHO0(s-2) ⟸ **PE(s-2)**。s奇のとき: PO(s), BO(s), VI(s) ⟸ PE(s-1)+RHO0(s-1) ⟸ **PE(s-1)**。

**よって Theorem J 全体は単一帰納 PE(4) → PE(6) → PE(8) → … で閉じる。**

### 4.8 基底 PE(4)

- PE(2), RHO0(2): 非全1 has-1 族で sum 2 は存在しない ((1,1) は全1族) → vacuous ✓。
- BO(3) ⟸ PE(2)+RHO0(2) [vacuous] + 全1族sigma法則 t=2 (z=0 行は v>=2 全て0, CF) + K0832 (B子単一トークン) ✓ (機械 BASE)。
- PO(3) ⟸ RHO0(2)[vacuous] + BO(3) + PM-NEAR/定理F (B子 (2) の pre-merge 行) + 全1族rho法則 t=2 (A子 (1,1) の rho 行 z=1 は v>=3 で0, CF) ✓ (機械 BASE)。
- BE(4) ⟸ PO(3) + U + vii(3) + 全1族sigma法則 t=3 (機械 BASE: X=(2,1,1) の R=5 で A=0・B=vii(3)=1) ✓。
- PE(4) ⟸ BE(4) + U (A子 v=3) + vii(3) (A子 v=4) + VI(3) (A子 v>=5) + 全1族rho法則 t=3 (v=5 で2, CF) + PM/定理F (B子) ✓。
- VI(3) ⟸ PO(3) + PM-EXACT(2) + C-PM + CF ✓。

## 5. 全1族補助法則 (すべて CF (K3509) のインスタンス、機械 R15/R18/BASE)

- **rho行 (z=t-1)**: t偶 = 2トークン body (lad1_0) と完全一致 (v>=t+1 で 0、逸脱なし)。t奇は v=t+2 でのみ body 1→2、他は v>=t で 1。
- **sigma行 (z=t-2)**: t奇は v=t+1 で 1→0 のみ、v>=t+2 で 1。t偶 (t>=4) は v=t+3 で 0→2 のみ、v>=t で他は 0。**t=2 では逸脱なし (v>=2 全て 0)**。
- **z=sum行 (z=t)**: H(w;1^t;t) = 0 (t偶) / 1 (t奇) for w>=t+2。H(t+1;1^t;t)=2 (t偶, vii A子)。

## 6. 機械検証

`verify.js` (JS engine, fail-closed, 決定的; 2回実行で audit.json byte-identical, sha256 `de1e7c43…`):

| 電池 | 内容 | 点数 | bad |
|---|---|---|---|
| F | 遠方形 (i)-(viii) s=4..18 完全 (非全1: i-vi, 全has-1: vii/viii) | 74,981 | 0 |
| FS | s=19..22 スポット (R窓 s..s+24) | 170,744 | 0 |
| R | 還元ステップ子値 (R1-R14, R16) s=4..16 完全 | 111,633 | 0 |
| C0 | lad1_0/lad1_1 vs engine (2トークン, K3502/K3503) | 3,648 | 0 |
| R15 | 全1族補助法則 (CF交差 + body形) t=2..24 | 1,206 | 0 |
| R17 | VI(s) 子値 s=5..15 完全 | 13,736 | 0 |
| R18 | 全1族 z=sum 行 + v形交差 | 455 | 0 |
| BASE | s=3 層 + PE(4)/BE(4) 基底子値 (t=2 例外込み) | 90 | 0 |
| X | engine vs 生再帰 (別コード経路) | 713 | 0 |
| TAMPER | 改ざん主張8種 (T1-T8) | — | 全検知 |

TAMPER詳細: T1「s偶 sigma==1」954違反、T2「s奇 sigma==0」608、T3「s偶 tau==1」1060、T4「s奇 tau==0」684、T5「rho(s+1)==2」157、T6「均一式 mex{0,…} 誤定数」848、T7「vii A子==0」113、T8「sigma==0 を全1族まで過大一般化」5違反 (違反点は全1族 sigma=2 点のみ = §5の法則と整合)。

`xcheck.py` (独立Python実装、生再帰): X1 遠方形 s<=9 完全 + X2 還元子値 (R1-R14ミラー) + X2b VI子値・z=sum・s=3基底 + X3 全1族法則 = **6,112点 bad 0** (`output/xcheck.txt`)。さらに Python H と JS engine の直接交差 36,001点 bad 0 (全 has-1 族 s=4..11、全行 z=0..s+1)。

## 7. 限界・注意

- 本キットの機械検証は有限 (s<=18 完全 + s<=22 スポット + 子値窓)。**u 方向の全称性は§4の帰納法 (手証明) が担う**。還元ステップの子値の多くは機械では窓内のみだが、証明で引用する部品 (U/PM-EXACT/C-PM/MERGE-GENERAL/定理F/CF/K0832) はすべて全称証明済みであり、帰納仮定も u について全称。機械検証は (a) 有限確認 (b) 記法・規約の検証 (c) 部品の数値交差 が目的。
- 全1族は (i)-(vi) から除外 (TAMPER T8 が過大一般化を検知)。vi/vii/viii は全1族を含む。
- PM-EXACT-UNIVERSAL (K3521) は has-1 X の pre-merge 行に適用。A子 X_a は常に has-1 (A手は 1 を消さない)。B子 Z は 1-free になり得る (X の 1 が1個のとき) ため、その場合は PM-NEAR + 定理F を用いる。
- 11×11 空盤への影響: 本結果は残余ゲームのファイバー構造定理であり、11×11のUNKNOWN不変・verdicts不消費の慣例を維持する。高速レーンで得た構造補題が11×11探索に効くかは長期レーンでの接続課題。
- K3522 の SZ/OM 同値 (proved) と本定理の組み合わせにより、K3522 の「単一条件鎖」tau(R)≠1 (s偶) は閉じた。

## 8. ファイル

- `verify.js`: 主検証器 (全電池・fail-closed・決定的)
- `xcheck.py`: 独立Python交差検証
- `report.md`: 本証明記録
- `output/audit.json`: verify.js 実測値正本 (ALL-PASS・byte-identical)
- `output/xcheck.txt`: Python交差正本
- `output/verify.stdout.txt`: 実行ログ
- `engine.js` / `vtoken.js` / `cf.js`: K3522キットと sha256 一致 (865b2f71… / 0be18a3d… / cc006de0…)
- `MANIFEST-sha256`: sha256正本
