# PRE-MERGE COMPLETE: pre-merge行の (s, min(X)) 完全決定と MERGE-GENERAL への普遍還元 (0505z fast lane, 2026-12-27)

## 概要

κ=1残余ゲーム H(R;X;z) (X=トークン多重集合, s=sum(X), |X|>=2) の pre-merge行 (行 z=s) が
**(s, min(X)) のみで完全に決定される**ことを確立した:

**PRE-MERGE COMPLETE (主定理・s<=18全マルチセット+スポットs<=20で機械完全検証・全称は予想):**
M = q(s+1) (q(n)=n以下最大の奇数), K = floor((min(X) + (s mod 2) - 1)/2) とするとき、

  H(R;X;s) = PM(s,R) for all R >= 0, except H(M+2k;X;s) = 2 for k = 1..K,

  PM(s,R) := 2 (R odd <= M) / 0 (R even <= M) / s mod 2 (R > M)。

すなわち pre-merge行は PM から、遠方の連続K個の2 (位置 M+2, M+4, ..., M+2K) 以外は
一切逸脱しない。K は min(X)=1 で 0 (has-1 ⟹ PM-EXACT = K3510 の PM-EXACT-IF-1 がこの
法則の m=1 特殊例)、min=2・s偶数で 0、min=2・s奇数で 1、(9,8)@s=17 と (9,9)@s=18 で 4
(0445z D3 の観測最大値4と完全整合)。

**還元定理群 (手証明・merge at sum s-1 の下で条件付き全称):**
1. **ROW-RECURSION**: 行 z>=s の全体が h_z(R) = mex{c_s(R-1), 1 XOR h_{z-1}(R-1)}
   (c_s(t) := v(s-1,s,t), z非依存) で決まり、pre-merge行は行 s-1 (rho) のみを初期条件とする。
2. **FAR-ZONE**: R >= M+1 で h_s(R) in {s mod 2, 2}、かつ h_s(R)=2 ⟺ rho(R-1) = (s-1) mod 2。
   far-2二分法の「形式」部分 (値2の逸脱のみ・位置はrhoで特徴付け) が証明される。
3. **NEAR-EQUIV**: 行 s が [0,M] で PM と一致することと、rho が明示的制約 L1(s) を満たす
   ことが同値。L1(s): rho(t)=0 (even t<=s-1)・rho(t)!=1 (odd t<=q(s-1))・[s偶数] rho(s)=1。
4. **MERGE-GENERAL への帰結**: PRE-MERGE COMPLETE (または L1+far-zone値域のみ) が
   sum s で成立すれば、K3510 の Theorem A 制約が自動的に満たされ、Lemma T と合わせて
   MERGE-GENERAL at sum s が従う (s強帰納の組み立て方も確定・下底補題は手証明済み)。

## 1. 設定と既知成果

- エンジン (K3509/K3510 キットと byte一致・sha256検証済み): H(0;X;z)=0, 空ファイバー=0。
  子は (A) x>=2 → x-1 (z不変), (B) x=1 → 除去・z+1, (C) z>=1 → z-1・値 XOR 1。
- K0832 (proved): 単一トークン閉形式 v(x,z,R)。z >= x+1 では v は z に依存しない
  (高レジーム: odd<=q(x) → 2, even<=q(x) → 0, 他 x mod 2)。
- K3509 (proved): 全1族 CF(k,z,R) = H(R;(1^k);z)。CF(k,k,·) = PM(k,·) であることは
  CF の明示形から直接確認できる (本キットの機関でも検証)。
- K3510 (0445z): MERGE-GENERAL 予想 (z >= s+1 で H = v(s,z,R))。s<=18+追加族は
  Scope Theorem で proved。Theorem A (pre-merge行制約⟹merge行 z=s+1) と Lemma T
  (merge行 z0 ⟹ merge行 z0+1) は手証明済み。PM-EXACT-IF-1 と far-2二分法は予想だった。

## 2. ROW-RECURSION 定理 (手・条件付き全称)

**定理R.** X を |X|>=2, s=sum(X)>=2 のマルチセットとし、MERGE-GENERAL が sum s-1 で
成立していると仮定する。このとき任意の z>=s, R>=1 に対して

  H(R;X;z) = mex{ c_s(R-1), 1 XOR H(R-1;X;z-1) },  c_s(t) := v(s-1,s,t)

が成立し、c_s は z に依存しない。R=0 では H=0。

**証明.** (R;X;z) の子を列挙する。A手 (x>=2): 子 (R-1; X_{x→x-1}; z)。このファイバーの
sum は s-1 であり z >= s = (s-1)+1 なので merge 領域、仮定より子の値は v(s-1,z,R-1)。
B手 (1∈X): 子 (R-1; X\{1}; z+1)。sum s-1, z+1 >= s なので同様に v(s-1,z+1,R-1)。
C手 (z>=1): 1 XOR H(R-1;X;z-1)。K0832 の高レジーム (z >= x+1) では v は z に依存
しないので v(s-1,z,R-1) = v(s-1,z+1,R-1) = c_s(R-1)。全 A/B 子の値が一致するので
mex は {c_s(R-1)} ∪ {1 XOR h_{z-1}(R-1)} に崩壊する。∎

**系.** 行 z>=s の全体 (pre-merge行 z=s と merge行 z>=s+1) は、行 s-1 の値関数
rho_X(R) := H(R;X;s-1) だけを初期条件として決まる。X の分解が効くのは rho を通じてのみ。

## 3. FAR-ZONE 定理 (手・条件付き全称)

**定理F.** 定理Rの仮定の下、M = q(s+1) とする。任意の R >= M+1 に対して
c_s(R-1) = (s-1) mod 2 (定数) であり、

  H(R;X;s) ∈ { s mod 2 (= PM(s,R) in this range), 2 },
  H(R;X;s) = 2 ⟺ rho_X(R-1) = (s-1) mod 2。

**証明.** R-1 >= M >= s > q(s-1) (s偶数: M=s+1, R-1>=s+1>s-1; s奇数: M=s, R-1>=s>s-2)
なので c_s(R-1) = (s-1) mod 2 =: c̄。h = mex{c̄, 1 XOR w} (w := rho(R-1)) の場合分け:
- w = c̄: opts = {c̄, 1 XOR c̄} = {0,1} → h = 2。
- w = 1 XOR c̄ = s mod 2: opts = {c̄} → h = s mod 2。
- w = 2: 1 XOR w = 3 → mex{c̄,3} = s mod 2 (c̄=0なら1, c̄=1なら0)。
- w = 3: 1 XOR w = 2 → mex{c̄,2} = s mod 2。
- w >= 4: 1 XOR w >= 4 → mex{c̄} = s mod 2。
いずれも h ∈ {s mod 2, 2} で h=2 は w=c̄ の場合に限る。R >= M+1 では PM(s,R) = s mod 2。∎

**系 (far-2二分法の形式部分・条件付き証明).** pre-merge行の遠方 (R >= M+1) での
逸脱は値2のみで、その位置は「rho(R-1) = (s-1) mod 2」と正確に特徴付けられる。
K3510 の言う「PM + far-2 のみ」の形式はこれで証明される (位置・個数は X 依存)。

**観測 (機械検証・s<=18):** 逸脱位置は奇数 R = M+2, M+4, ..., M+2K (連続・K個) に限る。
すなわち rho(R-1) = (s-1) mod 2 となる R-1 は奇数 M+1, M+3, ..., M+2K-1 に限り、
rho は偶数 t >= M では (s-1) mod 2 を取らない (D3 battery)。

## 4. NEAR-EQUIV 定理 (手・条件付き全称)

**定理N.** 定理Rの仮定の下、行 s が近傍域 [1,M] で PM と一致することと、rho が次の
制約 L1(s) を満たすことは同値:

  L1(s): (i) rho(t) = 0 for even t <= s-1;
         (ii) rho(t) ≠ 1 for odd t <= q(s-1);
         (iii) s 偶数ならば rho(s) = 1。

**証明.** s 偶数 (M = s+1) の場合:
- R 奇数 <= s: c_s(R-1) = 0 (R-1 偶数 <= s-1 = q(s-1))。mex{0, 1 XOR rho(R-1)} は
  rho(R-1)=0 のとき 2、それ以外 (1,2,3,>=4) はすべて 1。PM = 2 ⟺ (i)。
- R = s+1 (奇数, =M): c_s(s) = v(s-1,s,s) = 1 (s-1 奇数, s > q(s-1)=s-1 → tail 1)。
  mex{1, 1 XOR rho(s)} は rho(s)=1 のとき 2、それ以外 0。PM = 2 ⟺ (iii)。
- R 偶数 <= s: c_s(R-1) = 2 (R-1 奇数 <= s-1 = q(s-1))。mex{2, 1 XOR rho(R-1)} は
  rho(R-1)≠1 のとき 0、=1 のとき 1。PM = 0 ⟺ (ii)。
s 奇数 (M = s) の場合:
- R 奇数 <= s: c_s(R-1) = 0 (R-1 偶数: <= s-2 = q(s-1) → 0; R-1 = s-1 → tail (s-1)%2=0)。
  PM = 2 ⟺ rho(R-1) = 0 ⟺ (i) (even t <= s-1)。
- R 偶数 <= s-1: c_s(R-1) = 2 (R-1 奇数 <= s-2 = q(s-1))。PM = 0 ⟺ rho(R-1) ≠ 1 ⟺ (ii)
  (odd t <= s-2 = q(s-1))。
R=0 は両側定義的に 0。∎ (全分岐は D7 battery で正確に機械照合。)

## 5. MERGE-GENERAL への帰結 (組み立て)

**定理G (条件付き).** MERGE-GENERAL が sum s-1 で成立し、かつ sum s のすべての X で
L1(s) (rho制約) と定理Fの値域 (h_s ∈ {PM,2} at R>=M+1) が成り立つなら、
MERGE-GENERAL は sum s でも成立する。

**証明.** 定理N より行 s は [0,M] で PM。定理F より R >= M+1 で h_s ∈ {s mod 2, 2}。
K3510 Theorem A の制約を確認する:
- s 偶数: E1 (even t∈[0,s-2] → 0): PM は even t <= M=s+1 で 0、far-2 は奇数位置のみ ✓。
  E2 (全 t で ≠1): 値域 {0, 2} (近傍 PM ∈ {0,2}, 遠方 {0,2}) ✓。
- s 奇数: O1 (even t∈[0,s-1] → 0) ✓ (PM even <= M=s → 0)。O2 (odd t∈[1,s-2] → ≠1):
  PM は odd <= s で 2 ✓。O3 (odd t>=s → ≠0): t=s は 2、t>=s+2 は {1,2} ✓。
  O4 (even t>=s+1 → ≠0): PM は even > M=s で 1 ✓ (far-2 は奇数位置のみ)。
Theorem A (0445z 手証明済み) より行 z=s+1 は v(s,s+1,·) と一致し、Lemma T (0445z
手証明済み・merge at s-1 も仮定) が z>=s+2 に鎖で及ぶ。∎

**注意.** far-2 の個数・位置は定理Gには不要 (値域 {PM,2} のみを使う)。個数公式
K = floor((min+(s%2)-1)/2) は PRE-MERGE COMPLETE の精密化であり、merge とは独立の
構造情報である。s強帰納の組み立て: (IH) sum < s で MERGE-GENERAL + DESCENT (全レベル
制約) を仮定 → 定理R/F/N が sum s で使える → 残るギャップは L1(s) の降下証明のみ。

**降下戦略 (次回レーンの標的・本次では未完):** L1(s) (行 s-1 の制約) は行 s-2 の制約
L2(s) に帰着する (手導出済み: L2 は A/B子が sum s-1 の pre-merge行=PM(s-1,·) と
merge値 c_s になることを使う)。一般のレベル k では A子 = sum s-1 ファイバーの行 s-k
(DESCENT(s-1) レベル k-1)、B子 = 行 s-k+1 (レベル k-2)、C子 = 行 s-k-1 (レベル k+1)
に帰着し、下底は行 1 の普遍値 (手証明: H(0;X;1)=0, H(1;X;1)=2, H(2;X;1)=1, H(1;X;0)=1
が任意の |X|>=2 で成立・D8 battery) で自動成立する。組み立てれば MERGE-GENERAL の
全称証明が閉じる (レベルk制約ファミリーの一般形の決定と機械検証が残作業)。

## 6. PRE-MERGE COMPLETE と K3510 構造予想との関係

- **PM-EXACT-IF-1 (K3510 予想) は m=1 特殊例**: min(X)=1 → K=0 → 行 s = PM 全域。
  s<=18 の has-1 全マルチセットで直接検証済み (D2)。0445z の D2 と整合。
- **far-2二分法 (K3510 予想) の形式部分は定理Fで条件付き証明**、位置の特徴付け
  (rho(R-1) = (s-1) mod 2) が新しい。D3 で s<=18 全 X で違反0。
- **far-2個数規則 (K3510 open) を解決 (予想+完全検証)**: K = floor((min+(s%2)-1)/2)。
  s偶数では 2∈X (min=2) のとき 0、s奇数では 1。2トークン読み (y=2→x mod 2個,
  y=3→1個, y=4→1+(x mod 2)個, y=5,6→2個, y=7→3個) と全部整合 (y=6 は
  s奇数で3個が正しい — 0445z の暫定読み2個は (x,6) x偶数 (s偶数, K=2) と混同)。
  (9,8) s=17: K=4, (9,9) s=18: K=4 は 0445z D3 の「最大4個」と一致。
- **2形法則 (新発見・D5)**: has-1 X の行 s-1 (rho) は s偶数で全 X 単一形
  (全1族も同じ = CF(s,s-1,·))、s奇数でちょうど2形 (非全1族共通の rhō と全1族の
  CF(s,s-1,·))。s<=14 全 has-1 マルチセットで検証。
- **1-free側の個数交叉検証**: s<=18 の 1-free 367族のうち far-2 保有は
  s<=14: 74 + s=15..18: 157 = 231 で 0445z D3 の 231/367 と完全一致。

## 7. 検証電池 (全PASS・node決定的・2回実行byte-identical)

- **D0** engine cross (H vs Hraw・空ショートカットなし): 1,170点 bad 0。
- **D1** ROW-RECURSION: s=3..14 全マルチセット492族・z∈{s,s+1,s+2}・R<=3s+24:
  全 A/B 子値 = v(s-1,z,R-1) (z非依存) + 行 = mex{c, 1 XOR 行 z-1}: 310,896点 bad 0。
- **D2** PRE-MERGE COMPLETE: s=3..14 全X: 29,526点 bad 0。
  + scope battery census-ext.js s=15..18 (0445z Scope Theorem 範囲):
  s=15: 18,375点 / s=16: 24,610点 / s=17: 32,856点 / s=18: 43,392点、全 bad 0
  (s<=18 全マルチセット1,085族・約5万点)。
- **D3** far-zone law (far-2 ⟺ rho(R-1)=(s-1)%2・偶数R無逸脱・rho(偶数遠方)≠(s-1)%2):
  34,080点 bad 0 (s=15..18 は census-ext で同内容を検証)。
- **D4** L1制約 (rho(t)=0 偶数t<=s-1・≠1 奇数t<=q(s-1)・[s偶数] rho(s)=1):
  s=3..14 全X: 6,028点 bad 0。
- **D5** 2形法則: s=3..14: s偶数1形・s奇数2形・全1族rho=CF(s,s-1,·) 全PASS。
- **D7** NEAR-EQUIV 分岐分析 (手証明の全分岐を正確に照合): 6,028点 bad 0。
- **D8** 下底補題 (H(0;X;1)=0, H(1;X;1)=2, H(2;X;1)=1, H(1;X;0)=1・|X|>=2 全X):
  512点 bad 0。
- **SPOT** s=19,20 (scope外挿): (10,9)K=4, (17,2)K=1, (15,4)K=2, (13,6)K=3, (11,8)K=4,
  (10,10)K=4, (18,2)K=0, (16,4)K=1, (14,6)K=2, (12,8)K=3, (15,3,1)K=0, (14,5)K=2:
  262点 bad 0・far-2位置・近傍PM全一致。
- **TAMPL** 改ざん電池5種 (K+1・位置シフト・PM閾値±2・近傍分岐反転・far-zone値
  (s-1)%2→s%2): 5/5 検知 (違反1/2/2/9/41)。
- **決定性**: verify.js 2回実行で audit JSON byte-identical (sha256 165fa29f...)。

総検証点数: 約55万点 bad 0 (D0-D8 + census-ext + spot)。

## 8. 限界と次課題

- PRE-MERGE COMPLETE の全称 (全 s) は予想。s<=18 完全 + s=19,20 スポット。
  定理R/F/N/G は手証明だが merge at sum s-1 が仮定 (s<=18 では 0445z Scope Theorem
  で成立しているため、s<=19 の範囲で条件付きで確定している)。
- MERGE-GENERAL 全称証明の残作業 = L1(s) の降下 (レベルk制約ファミリーの一般形の
  導出と機械検証・下底は手証明済み)。min(X) が個数 K に入る経路の解明も降下から
  得られる見込み。
- 行 s-1 自体の閉形式 (rhō の明示形) は未導出 (2形法則・L1制約は確定)。
- 標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。verdicts不消費・adoption-pending。
- check.py/build.py 未実行 (慣例開示)。

## 9. ファイル

- verify.js: 主検証器 (D0-D8, TAMPL, 決定的・fail-closed)
- census-ext.js: s=15..18 scope battery (引数で s 指定・JSON出力)
- spot-s19-20.js: s=19,20 外挿スポット
- engine.js / vtoken.js / cf.js: K3510 キットと sha256 完全一致
- output/audit.json: verify.js 実測値正本 (2回実行 byte-identical)
- output/census-ext-s{15..18}.json: scope battery 実測値正本
