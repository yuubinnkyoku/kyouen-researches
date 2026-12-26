# root-1 受理の自動性・GCD 精密化・スケーリング構造・OQ2 反例・p 進精確恒等式・奇数σ 4 分割・g=1 スライス閉形式 (K3443/K3444/K3450/K3453/K3454/K3455)

実験 ID: r2div-census-1115z-20261226 (fastlane 高速レーン・単独セッション)
対象: K3438 open questions（m=h² 族の個数公式・非原始 witness の
スケーリング構造）+ K3434 R2ONLY-STRUCTURE の除数形式化

## 概要

本セッションが K3438 の open questions（m=h² 型 77 実例の個数公式・
非原始 witness のスケーリング構造）を独立に解決し、その背後にある
**root-2 積分解と約数対の全単射（DIVISOR-CENSUS）** に到達した。
その後の最新 main 確認で、**並走 1050z セッションが同じ結果を
先に出版していた**ことが判明した:

- **K3439 (11:08:37Z): M-H2-COUNT** — m=h² 族の個数公式
  （(e,f) 形式）。本キットの M-H2-COUNT（(d((h/2)²)−1)/2 形式）と
  **同値**（等価証明は本 README の M-H2-COUNT-ALT 節）。
- **K3440 (11:15:39Z): R2-COUNT** — 全 σ の約数双射計数公式
  （X = g·t−σh・C = hσ((σ−h)²+h²)）。本キットの DIVISOR-CENSUS
  （d1 = wt−σh・N = 同一の定数）と**同一の双射**。
  あわせて SIGMA-DOMAIN 訂正（σ-走査の t ≤ h 混入 389 行・
  正準計数 2,877/510）を出しており、本キットの P2 = 2,877・
  P1−P2 = 389 と**完全一致**する。
- **K3441/K3442 (11:18-11:20Z): σ = 2h−2 / 2h−4 スライスの閉形式**
  （本キットでは扱っていない）。

したがって本キットは DIVISOR-CENSUS / M-H2-COUNT を**新規定理として
主張しない**。これらは独立の再発見として記録し、2 セッションが
独立な導出・実装で同じ双射・計数（3,266 / 2,877 / 510 / 77 / 277 /
80,706 / 1,831 包含）に到達したことを**相互検証**とする。
一方、以下は最新 main に存在しない**本キット独自の結果**である:

1. **ACCEPT-AUTO（全称）**: 正準母集団の Case-A MN-解はすべて
   m < tb ⟹ n > 2h² ⟹ root-1 受理条件 A3 < A2 が自動。
   K3434 ROOT2-EXCLUSION-A の双対で、witness の条件は
   「正準 ∧ Case A ∧ root-1 積分 ∧ 原始」に簡約される。
2. **Y3-POS（全称）**: root-1 根は常に正。
3. **GCD-REFINE（全称）**: K3438 補題 A の一般化
   （h/gcd(tb,h) | σ・m = (h²/d)s・候補数 ≤ 2d−1）。
4. **SCALING-LEMMA（全称）**: DESCENT / INT-ASCENT / ASCENT-PRIM。
5. **OQ2-NEGATIVE（有限・h=2..120）**: 「非原始 witness は原始
   witness の定数倍」という予想（K3434/K3439/K3440 open question）に
   **反例 64,603 個**（91.0%）で否定的回答。
6. **PNEG-SCAN（有限・h ≤ 500）**: σ-走査の den>0 フィルタが落とす
   t ≤ h・σ > h 側の本物の MN-解 312 個（K3440 SIGMA-DOMAIN の
   混入側とは逆方向のギャップ）。
7. **M-H2-COUNT-ALT**: K3439 公式の同値な簡潔形
   N(h) = (d((h/2)²)−1)/2 と等価証明。
8. **TB-EXACT / EXACT-FAIL / FAIL-LOCUS / AUTO-DIV（全称・K3453）**:
   v_p(tb) = v_p(h) + v_p(σ) − v_p(2h−σ) + v_p(t+b−σ+h)。
   h | tb の失敗の完全局所化と gcd(tb,h)=h 支配性（93.6%）の
   定量分解（K3450 open 1 に回答）。
9. **R2-ODD-CENSUS / ODD-H-EXCLUSION / COMPLETE-CENSUS-4WAY
   （全称・K3454）**: 出版済み全 census が偶数 σ のみを走査して
   いた盲点を発見。奇数 σ（root-2 積分 ⟺ t+b 奇）の約数双射を
   両側で定式化し、h 奇での空集合（ODD-H-EXCLUSION）を手証明。
   Case-A root-2 積分 MN-解（h | m・b > t ≥ 1）の完全 4 分割。
   census: 奇数 σ den<0 側 214 解・den>0 側 313,092 解（h ≤ 1000）・
   SMALLG-60K・TB-EXACT 新母集団交叉検証（違反 0）。
10. **ODD-R1-EXCLUSION / G1-SLICE（全称・K3455）**: 奇数 σ 解は
   root-1 積分になり得ない（v₂ 論証・奇数 σ 母集団は root-2-only
   であることが全称的に確定・witness 側への二重排除）。
   σ = 2h−1 スライス（g=1）の完全閉形式:
   N(h) = 0（h 奇）・d(h/2^v₂(h))·d(2h−1)·d(2h²−2h+1)（h 偶）。
   3 方式一致検証（閉形式・約数対列挙・独立 t-走査・h ≤ 1000
   全帯一致・総 38,486 解）。

記号は K3432 MN-REDUCE / K3434 / K3438 を引き継ぐ:
h ≥ 2、正準母集団 b > t > h、t ≡ b (mod 2)、MN 系
m+n = (t+h)(b+h)、mn = 2h²tb、Case A: m < 2h²、
root-2 積分性 2h | m−h(t+b)、原始性 gcd(kx, 2h) = 1（kx = (tb+h²) mod 2h）。
R2ONLY-STRUCTURE（K3434）: root-2 積分 ⟺ h|m・σ := m/h・σ ≡ t+b (mod 2)。
正準母集団では t+b が偶数なので σ は常に偶数。

## 定理 DIV-CENSUS（全称・手証明・K3440 R2-COUNT と同一・独立再導出）

以下の DIV-CENSUS は本セッションが独立に導出したものであり、
出版済みの K3440 R2-COUNT（X = g·t−σh・g = 2h−σ・同一の C）と
同一の双射である（d1 = X・d2 = Y）。証明は本キットの検証器の基礎と
して残す。K3440 には t > h ⟺ X > 2h(h−σ) の精密化が含まれる。

h ≥ 2 と偶数 σ（2 ≤ σ ≤ 2h−2）を固定し、w := 2h−σ、
N(h,σ) := hσ((σ−h)²+h²) とおく。このとき

**正準母集団の Case-A root-2 積分 MN-解で m = hσ のもの ⟺
N(h,σ) の約数対 (d1, d2)（d1d2 = N・d1 < d2・d1 ≡ d2 ≡ −σh (mod w)・
t = (d1+σh)/w・b = (d2+σh)/w が t ≡ b (mod 2)・t > h を満たすもの）**

は一対一対応する。このとき n := (t+h)(b+h) − hσ = 2htb/σ は自動的に
正整数で、m < n（Case A で自動: n = U−m > U−2h² > 2h² > m）である。

**証明**:
(⟹) root-2 積分より h | m・m = hσ・σ ≡ t+b (mod 2)（σ 偶数）。
mn = 2h²tb より n = 2htb/σ。m+n = U への代入を σ 倍して変形すると

```
(2h−σ)·tb − σh(t+b) + hσ(σ−h) = 0          … (C)
```

（hσ² + 2h·tb = σtb + σh(t+b) + σh² を移項）。両辺に w を掛けて
完成平方化すると

```
((2h−σ)t − σh)·((2h−σ)b − σh) = σ²h² − hσ(σ−h)(2h−σ) = hσ(σ²−2hσ+2h²) = N
```

d1 := wt−σh の正値性: t > h より t+h > 2h > σ なので
分子 hσ(t+h−σ) > 0、b > 0 より b = hσ(t+h−σ)/d1 の分母 d1 > 0。
（σ ≥ h では t > pole = σh/w ≥ h も従う。）
d2 > d1 ⟺ b > t、d1 ≡ −σh (mod w) ⟺ t 整数、d2 ≡ −σh (mod w) ⟺ b 整数。

(⟸) 約数対から t, b は正整数（t = (d1+σh)/w > σh/w > 0）。積の恒等式を
w ≠ 0 で割ると (C) が成り立つ。(C) ⟺ hσ + 2htb/σ = (t+h)(b+h)
（有理数としての同値・σ ≠ 0）なので、n := (t+h)(b+h) − hσ は整数かつ
n = 2htb/σ > 0。mn = hσ·n = 2h²tb ✓・m+n = U ✓。
root-2 積分: m − h(t+b) = h(σ−t−b) で 2h | h(σ−t−b) ⟺ 2 | σ−t−b。
σ 偶数と t ≡ b (mod 2)（t+b 偶数）より成立。Case A: m = hσ < 2h² ✓。
t > h・b > t は明示的フィルタ。∎

**系 DIV-FINITE**: 各 (h, σ) の解集合は N(h,σ) の約数から有限列挙できる。
σ-走査（scan3.js / r2prim-check.js）の break ヒューリスティクスは不要で、
本定理が独立の完全な census を与える。
kscan 方程式 ((k−1)t+kh)((k−1)b+kh) = kh²(2k²−2k+1)（K3433 K-DIV・
witness = root-1 側の除数パラメータ化）の root-2 側の対応物である。

## 定理 M-H2-COUNT（全称・手証明・K3439 と同値・独立再導出）

以下の公式は本セッションが独立に導出した。並走セッションの
K3439 M-H2-COUNT（h = 2^a·u・u 奇のとき
N(h) = #{(e,f) : 1 ≤ e ≤ 2a−1, f | u², 2^e·f < 2^a·u}）と同値である
（等価証明は次節）。K3438 open question（m=h² 族の個数公式）は
K3439 が先着で解決済みであり、本キットは独立確認を与える。

h ≥ 2 に対し、m = h² を満たす正準母集団 Case-A root-2 積分 MN-解の個数は

```
N(h) = 0                        (h 奇)
N(h) = (d((h/2)²) − 1) / 2      (h 偶、d = 約数関数)
```

**証明**: m = h² ⟹ σ = h。σ 偶数が必須（R2ONLY-STRUCTURE）なので
h 奇なら解なし。h 偶のとき DIV-CENSUS で σ = h とおくと
w = h、N = h⁴、d1 = h(t−h)、d2 = h(b−h) で、d1d2 = h⁴ ⟹
**(t−h)(b−h) = h²**。t ≡ b (mod 2) と h 偶より u := t−h ≡ v := b−h (mod 2)、
uv = h² が偶数 ⟹ u, v とも偶数。u = 2u'、v = 2v' とおくと
**u'v' = (h/2)²**。b > t ⟺ v' > u' ⟺ u' < h/2（u'v' = (h/2)² のもとで同値）、
t > h ⟺ u' ≥ 1。よって解は「(h/2)² の約数 u' のうち h/2 未満のもの」と
一対一対応し（t, b) = (h+2u', h+2v')）、その個数は
(h/2)² の約数が u' ↔ (h/2)²/u' で h/2 を中心に対をなすことから
(d((h/2)²) − 1)/2（u' = h/2 は t = b で除外）。∎

**系 M-H2-EXACT**: この族では gcd(tb, h) = h ちょうど
（tb = h(t+b) より gcd(h(t+b), h) = h）。kx = 0 ちょうど
（kx = h(t+b+h) mod 2h で t+b+h 偶数）。root-1 も積分
（2h | tb = h(t+b) ⟺ 2 | t+b）。K3438 M-H2-FAM の 77 実例
（h=2..50）は本公式の h 偶 25 帯の総和に一致:

```
Σ_{h even, 2..50} (d((h/2)²)−1)/2 = 77
```

per-h の理論値と census 実測は 25/25 帯で完全一致（h=48 が最大 10 個・
h ∈ {2} は 0）。h 偶 2..120 でも完全一致（総和 277・L5）。
h 偶 2..1000 では総 4,486 個の族員がすべて
族方程式・MN 系・両根積分・kx=0・gcd(tb,h)=h を満たす（L5b）。

## M-H2-COUNT-ALT（K3439 公式との等価・手証明）

**本キットの公式 N(h) = (d((h/2)²)−1)/2 と K3439 の公式
N(h) = #{(e,f) : 1 ≤ e ≤ 2a−1, f | u², 2^e·f < 2^a·u}
（h = 2^a·u・u 奇）は同一の集合を数える。**

**証明**: (h/2)² = 2^(2a−2)·u² の約数は 2^j·g（0 ≤ j ≤ 2a−2・
g | u²）と一意に書ける。写像 2^j·g ↦ (e, f) = (j+1, g) は
{d : d | (h/2)², d < h/2} と K3439 の (e,f) 条件集合の間の全単射
である: j+1 ∈ [1, 2a−1] ✓・g | u² ✓・d < h/2 = 2^(a−1)u ⟺
2^(j+1)·g < 2^a·u ✓。個数側では (h/2)² が完全平方なので約数は
h/2 を中心に対をなし、(h/2) 未満の約数は (d((h/2)²)−1)/2 個。∎

両セッションの実装はこの等価にもかかわらず独立に
77（h=2..50）・277（h=2..120・本キット）・547（h=2..200・K3439）で
整合する（277 は 547 の h ≤ 120 部分和）。

## 定理 ACCEPT-AUTO（全称・手証明）

**正準母集団の Case-A MN-解（積分性不要）はすべて m < tb を満たす。**
したがって n = 2h²tb/m > 2h² であり、root-1 第 3 点の A 値
A3 = m − h(t+b) < A2 = tb − h²（受理条件）が**自動的に成立**する。

**証明**: m ≥ tb と仮定する。n = 2h²tb/m ≤ 2h² なので
m + n < 2h² + 2h² = 4h²。一方 m + n = (t+h)(b+h) ≥ (2h+1)(2h+3)
= 4h² + 8h + 3 > 4h²（t ≥ h+1、b ≥ t+2 ≥ h+3・奇偶条件）。矛盾。∎

**A3 < A2 ⟺ n > 2h² の確認**: A3 < A2 ⟺ m + h² < tb + h(t+b)
= m + n − h² ⟺ 2h² < n。tb > m ⟺ n > 2h² と同値。

これは K3434 ROOT2-EXCLUSION-A（root-2 受理 ⟺ m > 2h²・Case A で
不可能）の双対にあたる: **root-1 受理は Case A 正準解で常に成立し、
受理条件は witness 定義から独立の条件を与えない**。
witness の条件は「正準 ∧ Case A ∧ root-1 積分 ∧ 原始」に簡約される。
また k = n/2h² > 1 が全正準 Case-A 解で成立し、K-PARAM（m | tb）と
合わせて k ≥ 2（K3433 K-DIV の帰結）の別経由の説明となる。

**系 Y3-POS（全称）**: 正準 Case-A 解は m < 2h² < tb + h²
（tb > h²）を満たすので n = U − m > h(t+b)、すなわち
**root-1 根 y3 = (n − h(t+b))/(2h) > 0 が自動的に正**。
K3433 K-DIV の「非負根はちょうど 1 本」の非負性側（y3+ ≥ 0）を
強い形（y3+ > 0）で補完する（y3− < 0 側は K3433 で証明済み）。

## 補題 GCD-REFINE（全称・手証明・K3438 補題 A の一般化）

Case-A root-2 積分解（t, b ≥ 1 の任意母集団）に d := gcd(tb, h)、
h₁ := h/d とおくと **h₁ | σ**。とくに h | σ·d、h² | m·d で、
m = (h²/d)·s（整数 s・1 ≤ s < 2d）と書ける。

**証明**: K3438 補題 A と同じ出発点で hσ² + 2h·tb = σ(t+h)(b+h) を
mod h で読むと σ·tb ≡ 0 (mod h)。h = dh₁・tb = d·w・gcd(w, h₁) = 1 と
書くと dh₁ | σdw ⟹ h₁ | σw ⟹ h₁ | σ。σ = h₁s、m = hσ = dh₁²s = (h²/d)s。
Case A: m < 2h² ⟹ s < 2d。∎

d = 1 のとき h₁ = h | σ・s = σ/h < 2 ⟹ s = 1 ⟹ σ = h・m = h² で
K3438 補題 A（gcd(tb,h)=1 ⟹ m=h²）と h 偶制約（σ = h 偶数）を
同時に復元する。d > 1 では m は h²/d の倍数に制限され、
(t, b) を固定したときの root-2 積分候補 m は高々 2d−1 個。

## スケーリング構造（全称補題 3 本 + OQ2 への否定的回答）

**DESCENT（全称）**: MN-解で g := gcd(t, b, h) ≥ 2 ならば
g² | m・g² | n かつ (t/g, b/g, h/g, m/g², n/g²) も MN-解。
証明: m/g², n/g² はモニック整係数多項式
X² − U'X + V'（U' = (t'+h')(b'+h')、V' = 2h'²t'b'）の有理根なので
整数（有理根定理）。∎
各解は g = gcd(t,b,h) を最大のスケーリング因子とし、
gcd(t',b',h') = 1 の core に一意に分解される。

**INT-ASCENT（全称）**: core が root-1（resp. root-2）積分なら
その任意の g-スケーリングも積分。
証明: root-1 は 2h' | X1'（X1' = t'b'+h'²−m'）と書け、
スケーリング解の条件 2gh' | g²X1' ⟺ 2h' | gX1' は 2h' | X1' から従う。∎
（逆は成り立たない: 2h' | gX1' でも 2h' ∤ X1' があり得る。）

**ASCENT-PRIM（全称）**: g ≥ 2 のスケーリング解はすべて kx 非原始。
証明: kx' = (g²(t'b'+h'²)) mod 2gh' = g·((g(t'b'+h'²)) mod 2h') なので
g | kx' かつ g | 2h ⟹ gcd(kx', 2h) ≥ g ≥ 2。∎

**OQ2（K3434/K3438: 非原始 witness は原始 witness の定数倍か）への回答: 否定。**
h=2..120 の正準母集団 Case-A root-1 積分解 77,490 個のうち
kx 非原始（witness 条件から原始性だけ外したもの・受理は ACCEPT-AUTO
で自動）は 70,993 個で、次の 4 類に分かれる:

| 分類 | 個数 | 意味 |
|---|---|---|
| gcd(t,b,h) = 1 | 16,628 | スケーリングではない（core = 自身・kx のみ非原始） |
| core が root-1 非積分 | 35,850 | 積分性はスケーリング因子 g が供給（2h' \| gX1'・2h' ∤ X1'） |
| core が root-1 積分・kx 非原始 | 12,125 | 非原始解のスケーリング |
| core が root-1 積分・kx 原始 | 6,390 | **真に「原始 witness の定数倍」** |

「原始 witness の定数倍」は 6,390 / 70,993 ≈ 9.0% に過ぎない。
**残り 64,603 個（91.0%）が予想の反例**である。
h=2..50 では 11,266 個中 1,221（g=1: 2,985・core 非積分: 5,456・
core 積分 kx 非原始: 1,604）。反例の最小例: (h, m, t, b) = (4, 16, 6, 12)
（g=2・core (2, 4, 3, 6) は X1' = 18 で 2h' = 4 に非積分）。

6,390 個の「真の定数倍」では core の正準偶奇 t' ≡ b' (mod 2) が
**全数で成立**（imprWitness_corePrimParityOk = 6,390・Bad = 0）。
h' 偶ではこれは全称的に必然（t' ≢ b' ⟹ t'b' 偶 ⟹ kx' 偶 ⟹
非原始）。h' 奇では論理的には可能だが h=2..120 で発生 0（有限観測）。
また core は t' ≡ b' (mod 2) を破り得る（root-2 側のスケーリング
15,159 個中 11,092・root-1 側 54,365 個中 34,300）ので、
DESCENT の core は正準母集団の外に出ることがある。

## SCAN-GAP（有限観測・正準 census への影響なし）

**K3440 SIGMA-DOMAIN との関係**: K3440 は σ-走査が t ≤ h の行を
**混入**させる側（σ < h・pole < h・h=2..50 で 389 行）を訂正し、
正準計数 2,877/510 を出版した。本キットの P2 = 2,877・
P1−P2 = 389 はこれと完全一致する（独立実装による相互確認）。
本節は**逆方向**のギャップである: フィルタが**落とす**本物の解。

σ-走査（scan3.js・r2prim-check.js）は den = (2h−σ)t − σh > 0
（t > pole = σh/(2h−σ)）を要求する。正準母集団（t > h）では
これで失うものはない（DIV-CENSUS の正値性証明: t > h ⟹ 分子 > 0
⟹ b > 0 ⟹ den > 0）。しかし t ≤ h の領域では den < 0 側
（σ > h・t < σ−h < h）に本物の MN-解が存在し、den>0 フィルタは
これを列挙しない:

- h ≤ 200 で 58 個、h ≤ 500 で 312 個（pneg-2-500.json・全行 BigInt 検証済み）。
- 最小例 (h, σ, t, b) = (45, 72, 10, 18)・m = 3240・n = 225
  （root-2-only・kx = 35・gcd(35, 90) = 5 で非原始・R2-PRIM と整合）。
- 312 個中 170 個は root-1 も積分。GCD-REFINE は 312/312 で成立。

また published census 数値の母集団は「den>0・b > t ≥ 1」（t > h を
強制しない）なので、h=2..50 の 3,266 個には正準外（t ≤ h）の 389 個が
含まれる。正準（b > t > h）の厳密な計数は **root-2 積分 2,877 個・
root-2-only 510 個**（h=2..50・K3440 SIGMA-DOMAIN の訂正値と一致）。
全称定理（R2-PRIM 等）への影響はない。

## 定理 PNEG-CENSUS（全称・手証明・K3444・SCAN-GAP の理論化）

SCAN-GAP の den<0 側の解集合を全称定理化する。K3440 R2-COUNT
（X > 0 側）の鏡像で、合わせて簡約系の解集合の完全分割
（COMPLETE-CENSUS）が得られる。

h ≥ 2 と偶数 σ（h < σ ≤ 2h−2）を固定し、g := 2h−σ（偶数・正）・
C := hσ((σ−h)²+h²) とおく。このとき

**m = hσ・root-2 積分・b > t ≥ 1・t ≡ b (mod 2)・t < σ−h を満たす
MN-解（den<0 領域: X = gt−σh < 0）⟺ C の約数対 (X′, Y′)
（X′Y′ = C・X′ ≡ Y′ ≡ σh (mod g)・X′ ≡ Y′ (mod 2g)・
σh−g(σ−h) < X′ ≤ σh−g・X′ > Y′）**

が一対一対応する（t = (σh−X′)/g・b = (σh−Y′)/g）。

**証明**: DIV-CENSUS と同じ完成平方 ((2h−σ)t−σh)((2h−σ)b−σh) = C で
X = gt−σh = −X′・Y = gb−σh = −Y′ と置く。領域 t < σ−h では
分子 hσ(t+h−σ) < 0 と b > 0 より X < 0（den<0）で、X·Y = C > 0 より
Y < 0、すなわち X′, Y′ > 0。条件の翻訳:
t 整数 ⟺ X′ ≡ σh (mod g)・b 整数 ⟺ Y′ ≡ σh (mod g)・
t ≡ b (mod 2) ⟺ X′ ≡ Y′ (mod 2g)・t ≥ 1 ⟺ X′ ≤ σh−g・
t < σ−h（b > 0）⟺ X′ > σh−g(σ−h)・b > t ⟺ Y′ < X′。
b ≥ 1 は自動（Y′ < X′ ≤ σh−g）。逆方向は DIV-CENSUS と同様に
恒等式から (C)・MN 系・n = 2htb/σ の正整数性（σ | 2htb は (C) の
mod σ 読みで自動）・root-2 積分（σ 偶数・t ≡ b）が復元される。∎

**系 COMPLETE-CENSUS（全称）**: 偶数 σ ∈ [2, 2h−2] に対し、簡約系の
正整数解（b > t ≥ 1・t ≡ b mod 2・root-2 積分）は
(a) X > 0 側 = K3440 R2-COUNT の約数対（正準 t > h を含む。
σ < h では t ≤ h の非正準解も混入し得る）と
(b) X < 0 側 = PNEG-CENSUS の約数対（σ > h でのみ非空）の
直和で完全に尽くされる。σ ≤ h では X < 0 ⟹ b < 0 で解なし・
σ > h では t > h ⟹ X > 0（pole > h）なので正準解はすべて (a) 側。

**有限観測（pnegcensus）**: 候補窓（√C < X′ ≤ σh−g・
X′ > σh−g(σ−h)）は (h,σ) の 99.2%（62,001/62,475・h ≤ 500）で
非空だが、X′ | C と合同条件を通過するのは 6.67 億候補中 312 個
（h ≤ 500）・10.7 億候補中 1,079 個（h ≤ 1000）。
稀少性は窓の空ではなく合同・整除条件にある。t,b は同奇偶
（312/312・1,079/1,079・うち両奇 25 個・h ≤ 500）。170/312（h ≤ 500）・
570/1,079（h ≤ 1000）は root-1 も積分。g の最小値は 10（h ≤ 500）。
独立実装（約数窓 census と t-走査 scan）が h ≤ 500・h ≤ 1000 で
集合完全一致（miss 0・extra 0・全行 BigInt 検証）。

## 系 GCD-SIGMA（全称・手証明・K3450・GCD-REFINE の系）

GCD-REFINE の h₁ := h/gcd(tb,h) | σ に h₁ | h（自明）を合わせると

**h₁ | gcd(σ, h)**、すなわち **gcd(tb, h) ≥ h / gcd(σ, h)**。

とくに:
- **gcd(σ, h) = 1 ⟹ gcd(tb, h) = h ちょうど**（h₁ | 1 ⟹ h₁ = 1）。
- σ ≠ h なら gcd(σ, h) ≤ h/2（h | σ ⟹ σ = h）なので
  **gcd(tb, h) ≥ 2**（R2-GCD/K3438 の別証明・σ = h の場合は
  M-H2-EXACT で d = h）。

**GCD-DOMINANCE（有限計算・h=2..200・gcdexact/gcdxtab）**:
d = h の支配性（42,731/45,634 = 93.6%・h=2..200）の説明として
「e := gcd(σ,h) = 1 なら d = h」は**不十分**である: e = 1 は
3,012 件（6.6%）しかない。d < h の例外 2,903 個はすべて e ≥ 2
（系の予測どおり・違反 0・h₁ | e は 45,634/45,634 で成立）。
例外の内訳: h₁ = e が 1,285 個・h₁ < e（h₁ ≥ 2）が 1,618 個。
e ≥ 2 の部分母集団（42,622 個）でも h₁ = 1 が 94.0% を占め、
その強制理由は未解決のまま（次課題）。
h=2..200 の census 総数 45,634 は K3440 r2count-2-200 の出版値と
完全一致（第 3 の独立実装による相互検証）・σ = h スライス 547 は
K3439 と一致。h=2..120 では 17,201 = K3443 P2 と一致。

## 定理 TB-EXACT（全称・手証明・K3453・gcd(tb,h)=h 支配性の理論化）

K3450 GCD-DOMINANCE が残した open question「e ≥ 2 でも h₁ = 1 が
94.0%」に構造的に回答する。(C) 恒等式 g·tb = σh(t+b−σ+h) を
p 進で読むとすべてが落ちる。

**TB-EXACT（全称）**: h | m（m = hσ・Case A なので g = 2h−σ ≥ 1）を
満たす MN-解（正準・PNEG・積分性・原始性を問わない）に対し、任意の
素数 p で

```
v_p(tb) = v_p(h) + v_p(σ) − v_p(2h−σ) + v_p(t+b−σ+h)
```

**証明**: (C) の両辺の p 進付値。t+b−σ+h ≠ 0 は g·tb > 0 から従う。∎

**EXACT-FAIL（全称）**: p^a ∥ h とすると

**p^a ∤ tb ⟺ v_p(2h−σ) > v_p(σ) + v_p(t+b−σ+h)**

（TB-EXACT の言い換え。）h | tb の失敗は「σ が 2h を超える p 濃度で
合同（v_p(2h−σ) > v_p(σ)）」かつ「補償項 t+b−σ+h がその差を埋め
ない」場合に限る。

**FAIL-LOCUS（全称）**: p^a ∥ h で p^a ∤ tb なら

- p 奇: **p^a | σ**（h の p 部分の全べきが σ を割る）
- p = 2: **2^(a+1) | σ**

**証明**: p 奇・v_p(σ) < a なら v_p(2h) = a > v_p(σ) より
v_p(2h−σ) = v_p(σ) で EXACT-FAIL の右辺が不成立。p = 2・
v_2(σ) < a も同様。p = 2・v_2(σ) = a のとき h = 2^a·u（u 奇）・
σ = 2^a·s（s 奇）より 2h−σ = 2^a(2u−s) は奇倍で v_2(2h−σ) = a ≤
v_2(σ) + v_2(t+b−σ+h) が常に成立。∎

**AUTO-DIV（全称・系）**: どの p | h も FAIL-LOCUS の条件を満たさ
ないなら **h | tb（d = h）が自動**。GCD-SIGMA の系 (a)
（gcd(σ,h)=1 ⟹ d=h）と σ=h 族（M-H2-EXACT・v_p(2h−σ)=v_p(σ) で
自動）を構造的に復元し、さらに強い: GCD-SIGMA は
d ∈ {(h/e)j : j | e} しか絞らないが、AUTO-DIV は例えば
(h,σ)=(8,12)（e=4・GCD-SIGMA は d ∈ {2,4,8} を許す）で d=8 ちょうど
を強制する（実測: 8 解すべて d=8）。(h,σ)=(4,6)・(6,10) も同様
（e=2 で d=h を強制・実測 4+4 解）。h=2..120 で e ≥ 2 かつ locus 空
の解は 6,599 個あり、e=1 経路では到達できない AUTO-DIV 適用例である。

**DOMINANCE-DECOMP（有限・h=2..200）**: 93.64% の d=h 支配性の定量
分解。失敗（d<h・2,903 個）はすべて「合同可能類」
M = {∃p: locus ∧ v_p(2h−σ) > v_p(σ)}（8,665 個・19.0%）の中で、
類内失敗率 33.5%（残り 5,762 個は補償項 v_p(t+b−σ+h) が救う）。
locus 空類（19,036 個・41.7%）は 0/19,036 で失敗なし（AUTO-DIV）。
すなわち **失敗率 6.36% = 19.0% × 33.5%** で、K3450 の
「e=1 では説明不能（e=1 は 6.6%）」を超える完全な局所化:
失敗には (i) p^a | σ（p 奇）/ 2^(a+1) | σ（p=2）の全べき割り切り、
(ii) v_p(2h−σ) > v_p(σ) の高次合同、(iii) 解が補償類を外れること、
の 3 条件の積が必要。失敗素数の分布: 2 (1,537)・3 (978)・5 (288)・
7 (107)・11 (3)。正準母集団では S = t+b−σ+h が偶数（t ≡ b・σ 偶・
h 偶）のため p=2 の失敗は v_2(g) − v_2(σ) ≥ 2 を要求する
（実測 1,537/1,537・分布 {2:926, 3:470, 4:115, 5:25, 6:1}）。
(h,σ) ペア単位では解を持つ 5,117 ペア中 locus 非空 2,390・
合同可能 984・実際に失敗するのは 539 ペア。
h=2..500 拡張でも同一構造（T=241,382・locus 空 86,710 で失敗 0・
M=53,878・Mfail=19,923・失敗素数は 13 (130)・17 (5) まで延びる）。

**検証（tbexact.js）**: 正準 h=2..200 の 45,634 解（= K3440 出版値）
と h=2..500 の 241,382 解、PNEG h ≤ 500（312 解）と h ≤ 1000
（1,079 解）の全行で (1) 恒等式・(2) ⟺・(3) FAIL-LOCUS・
(4) AUTO-DIV の違反 0（全行 BigInt MN 再検証・決定的）。
(h/d) | e（TB-DIV/GCD-SIGMA 等価形）も違反 0。σ=h 族は h ≤ 500 で
1,832 解すべて自動（v_p(g)=v_p(σ)）かつ d=h。

## 定理 R2-ODD-CENSUS・ODD-H-EXCLUSION（全称・手証明・K3454・奇数σ 母集団の発見と 4 分割完了）

**盲点の発見**: 出版済みの全 census（K3440 R2-COUNT・K3444
PNEG-CENSUS・本キットの正準 census）は偶数 σ のみを走査してきた
（実装上 `sig % 2 !== 0 continue` / `sig += 2`）。これは
R2ONLY-STRUCTURE（K3434）の「正準母集団では t+b 偶 ⟹ σ 偶」の
帰結であり正準 census としては正しいが、**MN-解空間としては
奇数 σ 側（root-2 積分 ⟺ t+b 奇）が完全に未走査**だった。
奇数 σ では root-2 積分性 2h | m−h(t+b)（m = hσ）は 2 | σ−t−b、
すなわち t+b 奇と同値になる。本節はこの母集団を定義・走査・定理化する。

**定理 R2-ODD-CENSUS（全称）**: DIV-CENSUS / PNEG-CENSUS の約数双射は
奇数 σ にも拡張される。h ≥ 2 と奇数 σ（1 ≤ σ ≤ 2h−1）を固定し、
g := 2h−σ（奇数・正）・C := hσ((σ−h)²+h²) とおく。このとき

- **den>0 側（X = gt−σh > 0）**: b > t ≥ 1・t+b 奇・X > 0 を満たす
  root-2 積分 MN-解 ⟺ C の約数対 (X, Y)（XY = C・X ≡ Y ≡ −σh
  (mod g)・X+Y ≡ g−2σh (mod 2g)・X < Y・X ≥ g−σh）が一対一対応
  （t = (X+σh)/g・b = (Y+σh)/g・b > 0 は pole > σ−h から自動）。
- **den<0 側（X = gt−σh < 0）**: b > t ≥ 1・t+b 奇・t < σ−h を満たす
  root-2 積分 MN-解 ⟺ C の約数対 (X′, Y′)（X′Y′ = C・
  X′ ≡ Y′ ≡ σh (mod g)・X′+Y′ ≡ 2σh−g (mod 2g)・
  σh−g(σ−h) < X′ ≤ σh−g・X′ > Y′）が一対一対応
  （t = (σh−X′)/g・b = (σh−Y′)/g）。

**証明**: 完成平方 (gt−σh)(gb−σh) = C と整数性条件の翻訳は
DIV-CENSUS / PNEG-CENSUS と同一。違いは同奇偶条件の置換のみ:
t+b = (X+Y+2σh)/g（den>0 側）が奇 ⟺ X+Y ≡ g−2σh (mod 2g)・
t+b = (2σh−X′−Y′)/g（den<0 側）が奇 ⟺ X′+Y′ ≡ 2σh−g (mod 2g)。
逆方向で n = 2htb/σ の正整数性は (C) の mod σ 読みで自動
（2h = σ+g なので σ | 2htb ⟺ σ | gtb・(C) より gtb = σhS）。
root-2 積分は σ−t−b 偶（σ 奇・t+b 奇）で自動。∎

手照合（h=2・σ=3・g=1・C=30）: 約数対 (1,30),(2,15),(3,10),(5,6) は
すべて X+Y 奇を満たし (t,b) = (7,36),(8,21),(9,16),(11,12) に対応
（4 解・全行 MN 系 BigInt 検証済み・m = 6・n = 336）。

**定理 ODD-H-EXCLUSION（全称）**: h 奇なら奇数 σ の root-2 積分
MN-解は存在しない（den>0・den<0 両側）。
**証明**: (C) g·tb = σhS（S = t+b−σ+h）を mod 2 で読む。
h 奇・σ 奇 ⟹ g = 2h−σ 奇・k = σ−h 偶。root-2 積分より
t+b 奇 ⟹ S = t+b−k 奇。g・σ・h・S すべて奇なので
tb ≡ 1 (mod 2) ⟹ t, b とも奇 ⟹ t+b 偶で矛盾。∎
実測: den<0 側で h 奇 499 帯（h ≤ 1000）0 解・den>0 側 313,092 解中
h 奇 0（観測全解 214 + 313,092 がすべて h 偶）。

**系 COMPLETE-CENSUS-4WAY（全称）**: h ≥ 2 に対し、Case-A root-2 積分
MN-解で h | m・b > t ≥ 1 のものは、σ の偶奇と X = gt−σh の符号で
4 領域に**完全分割**される: (1) 偶数 σ・X > 0（K3440 R2-COUNT・
正準解を含む）・(2) 偶数 σ・X < 0（K3444 PNEG-CENSUS）・
(3) 奇数 σ・X > 0・(4) 奇数 σ・X < 0（いずれも R2-ODD-CENSUS）。
X = 0 は den = 0 で解なし・σ = 2h は Case A（m < 2h²）で不可。
各領域は C の約数対の有限列挙に落ちる。正準母集団の定義
（t ≡ b mod 2）上、領域 (3)(4) の解は正準外であり、witness の
定義・受理条件（K3434 系）への影響はない（t > h の解も
t+b 奇なので正準母集団には属さない）。

**census 数値（有限・決定的・全行 BigInt MN 検証）**:
- 奇数 σ den<0 側: h ≤ 1000 で **214 解**（83,208,250 候補）。
  最小例 (h,σ,t,b) = (90,135,20,27)・m = 12,150・n = 720・g = 45。
  g はすべて奇数（最小 17・gDist は pnegodd-2-1000.json）。
- 奇数 σ den>0 側: h ≤ 1000 で **313,092 解**（2,498,517,825 候補）。
  うち t > h は 290,509（92.8%・ただし正準母集団の条件 t ≡ b
  (mod 2) は満たさない）。最小例 (2,3,7,36)・m = 6・n = 336・g = 1。
  偶数 σ の census では原理的に列挙できなかった大母集団である。
- **SMALLG-60K**: den<0 側の小 g 空集合性を 60 倍拡張。
  偶数 g ∈ {2,4,6,8,12,16}: h ≤ 60,000（1.08×10¹⁰ 候補）で空。
  奇数 g ∈ {1,3,…,15}: h ≤ 60,000（8.10×10⁹ 候補・h 偶のみ）で空。
  最小 g は 17（7 ヒット・h ≤ 60,000・すべて 17 | h）。
  g = 1 は den>0 側では到達可能（h = 2）なので、空集合性は
  den<0 固有の現象。

**TB-EXACT 交叉検証（有限）**: K3453 の母集団非依存定理群を、
出版時に未知だった母集団で検証した。新 214 行 + g=17 の 7 行の
すべてで恒等式・⟺・FAIL-LOCUS・AUTO-DIV の違反 0・
d = h は 125/214・7/7。rad(g) | h は 188/214（有限観測・非全称）。

## 定理 ODD-R1-EXCLUSION・G1-SLICE（全称・手証明・K3455・奇数σ 母集団の root-2-only 性と g=1 スライス閉形式）

**定理 ODD-R1-EXCLUSION（全称）**: 奇数 σ の root-2 積分 MN-解は
root-1 積分になり得ない（den>0・den<0 両側）。
**証明**: root-1 積分性は 2h | tb + h² − m = tb − hk
（m = hσ・k = σ−h・K3444 と同じ定義）。奇数 σ 解では h 偶
（ODD-H-EXCLUSION）・k 奇・t+b 奇（root-2）⟹ S = t+b−k 偶。
(C) g·tb = σhS で g・σ は奇なので v₂(tb) = v₂(h) + v₂(S) ≥
v₂(h)+1。一方 v₂(hk) = v₂(h)（k 奇）。2 進付値が不等なので
v₂(tb−hk) = min(v₂(tb), v₂(hk)) = v₂(h) < v₂(h)+1 ⟹ 2h ∤ tb−hk。∎

**系 ODD-R2ONLY（全称）**: 奇数 σ 母集団の解はすべて root-2-only。
witness は正準母集団（t ≡ b mod 2）・Case A・root-1 積分・原始を
要求するので、奇数 σ 解は (i) 正準の定義外（K3454）に加えて
(ii) root-1 積分性でも排除され、**witness 側に一切寄与しないことが
全称的に確定**した（K3454 の「影響なし」の注記の強化）。
実測: den>0 313,092 解・den<0 214 解（h ≤ 1000）で root-1 積分
ヒット 0（oddr1.js・全ヒット行 BigInt MN 再検証・pnegoddp/pnegodd
との独立再計数も一致）。

**定理 G1-SLICE（全称）**: σ = 2h−1（g=1）スライスの den>0 解数は

```
N(h) = 0                                        (h 奇)
N(h) = d(ho)·d(2h−1)·d(W)                       (h 偶)
  ho = h / 2^v₂(h)・W = 2h²−2h+1
```

**証明**: R2-ODD-CENSUS で g=1 は合同条件が自明化し、解 ⟺ C の
約数対 (X, Y)（XY = C・X < Y・X+Y 奇・t = X+σh・b = Y+σh・窓条件は
すべて自明）。h 奇なら C 奇 ⟹ X+Y 偶で 0 解。h 偶なら
v₂(C) = v₂(h) ≥ 1 なので、X+Y 奇 ⟺ ペアの片方だけ奇 ⟺
**奇数メンバーで数える**と各ペアをちょうど 1 回数える。
C の奇数部は ho·(2h−1)·W（3 因子は互いに素:
gcd(h,2h−1) = gcd(h,W) = gcd(2h−1,W) = 1）なので
N(h) = d(ho)·d(2h−1)·d(W)。∎

**注意（閉形式の罠）**: 素朴な floor(d(C)/2) は**過大計数**する。
v₂(C) = v₂(h) の 2 冪は X と Y の間で分割でき（例: h=4・C=700 で
X=10・Y=70 は両偶）、両偶ペアは X+Y 奇で排除される。h ≤ 1000 で
両偶ペアは 16,029 個（偶奇ペア 38,486 個に対して）。奇数メンバー
による数え上げが正確。

**系 G1-NONEMPTY（全称）**: h 偶 ≥ 2 なら N(h) ≥ 4
（d(2h−1) ≥ 2・d(W) ≥ 2・d(ho) ≥ 1）。**すべての偶数 h ≥ 2 が
このスライスだけで少なくとも 4 個の奇数 σ den>0 解を持つ**
（実測も min N = 4・h = 2^a 型で達成）。

**検証（g1slice.js・3 方式一致・h ≤ 1000 の 500 偶数帯全て）**:
(a) 閉形式（3 因子の素因数分解から積の約数関数）・
(b) 約数対列挙（C の全約数対を構成し全ヒットを BigInt で MN 系・
root-2・Case A・den>0・b > t で再検証）・(c) 独立 t-走査
（pnegoddp と同じループ形状）が全帯で一致。総数 38,486 =
sum of N(h)（h 偶 ≤ 1000）= den>0 census 313,092 の 12.3%。
最大 N = 576。ODD-R1-EXCLUSION の違反も 0。

## 機械検証（すべて決定的・byte-identical 再現）

1. **L1 除数 census**: P1（scan と同母集団）= 3,266 件で
   r2prim-2-50.json の nSol と完全一致。primR2 = 0・mIsH2 = 77・
   mIsH2FamOk = 77・gcdTbH_ge_h = 3,108（すべて gcd = h ちょうど）。
   P2（正準）= 2,877。各解は BigInt で MN 系・root-2 積分性を再検証。
2. **L2 独立 σ-走査（厳密 t 上限・ヒューリスティクスなし）**:
   P1 と集合として完全一致（h=2..50・h=2..120 とも miss 0・extra 0）。
   t 上限は b > t ⟺ w·t² − 2hσ·t − hσ(h−σ) < 0 の大きい根で厳密に与える。
3. **L3 独立 CASEA-WINDOW m-走査（K3432 ルート）**: P2 と集合完全一致
   （両範囲とも miss 0・extra 0）。h=2..120 で正準 Case-A 解 95,839 個・
   積分解 80,706 個（**K3434 probe の出版値 80,706 と完全一致**）。
   ACCEPT-AUTO 違反 0・Y3-POS 違反 0（95,839 個全数）。
4. **L5 M-H2-COUNT**: h 偶 2..50 の 25 帶で census = 公式が完全一致
   （総和 77）。h 偶 2..120 でも完全一致（総和 277）。
5. **L5b 族の直接検証**: h 偶 2..1000 の族員 4,486 個がすべて
   (t−h)(b−h) = h²・tb = h(t+b)・MN 系・両根積分・kx = 0・gcd(tb,h) = h
   を満たす（2 つの独立した約数計数実装の一致を含む）。
6. **GCD-REFINE**: h=2..50 で 3,267/3,267（P1 + Pneg）・
   h=2..120 で 19,282/19,282 が h | σ·gcd(tb,h) を満たす（違反 0）。
7. **外部相互検証（mscan-xcheck）**: K3432 出版名簿の全 1,831 witness
   （h=4..120・3 ファイル）が本キットの独立 witness 集合
   （正準 ∧ Case A ∧ root-1 積分 ∧ 原始・h=2..120 で 6,497 個）に
   **1,831/1,831 で包含**（m = tb/k は K-DIV の k から復元）。
   本キットの witness 側 census は mscan の k=3 クラス条件を課さない
   上位集合であり、包含検証が両者の整合を保証する。
8. **スケーリング**: DESCENT（g² | m, n・core MN）15,159/15,159・
   ASCENT-PRIM（g | kx）15,159/15,159（root-2 側・h=2..120）。
9. **決定性**: 全出力 2 回実行で byte-identical（壁時計フィールドなし）。
10. **PNEG-CENSUS（pnegcensus.js）**: 約数窓 census と独立 t-走査が
    h ≤ 500（312 = 312・miss 0・extra 0）・h ≤ 1000（1,079 = 1,079）で
    集合完全一致。全行 BigInt で MN 系・root-2 積分を再検証。
    r2div.js の censusNeg（Pneg 掃引）とも 312 行完全一致。
11. **TB-EXACT（tbexact.js）**: 正準 h=2..200 の 45,634 解（K3440
    出版値と一致）・h=2..500 の 241,382 解・PNEG 312 解（h≤500）・
    1,079 解（h≤1000）の全行で恒等式・⟺・FAIL-LOCUS・AUTO-DIV の
    違反 0・(h/d) | e の違反 0（全行 BigInt MN 再検証・決定的）。
12. **PNEG-ODD（pnegodd.js / pnegoddp.js / pnegsmallg.js）**:
    奇数 σ den<0 census 214 解（h≤1000）と den>0 count 313,092 解
    （h≤1000）・小 g 空集合 scan（偶数 g・奇数 g・h≤60,000）。
    全ヒット行で MN 系・root-2 積分・Case A を BigInt 再検証。
    ODD-H-EXCLUSION の実測（h 奇 0 解）。TB-EXACT 交叉検証は
    pnegodd.js 内蔵（214 + 7 行で違反 0）。決定性: 全出力
    2 回実行で byte-identical（pnegodd small は tbx ブロック
    統合後に再採取・両回一致）。
13. **G1-SLICE / ODD-R1（g1slice.js / oddr1.js）**: σ=2h−1 スライス
    の 3 方式一致（閉形式・約数対列挙・独立 t-走査・h ≤ 1000 の
    500 偶数帯全て・総 38,486 解・全ヒット BigInt MN 再検証・
    両偶ペア 16,029 個の排除も明示）。ODD-R1-EXCLUSION の全領域
    検証: den>0 313,092 解・den<0 214 解で root-1 積分ヒット 0
    （oddr1.js は pnegoddp/pnegodd との独立再計数を兼ね、
    ヒット数は出版値と完全一致）。

## 再現

```
node scripts/r2div.js 2 50  > outputs/r2div-2-50.json
node scripts/r2div.js 2 120 > outputs/r2div-2-120.json
node scripts/r2div.js 2 500 pneg > outputs/pneg-2-500.json
node scripts/r2div.js 2 120 witdump > /tmp/witset-2-120.json
node scripts/mscan-xcheck.js /tmp/witset-2-120.json \
  <K3432-kit>/outputs/mscan-4-60.json \
  <K3432-kit>/outputs/mscan-61-90.json \
  <K3432-kit>/outputs/mscan-91-120.json > outputs/mscan-xcheck-4-120.json
node scripts/pnegcensus.js 2 500 dump > outputs/pnegcensus-2-500.json
node scripts/pnegcensus.js 2 1000 > outputs/pnegcensus-2-1000.json
node scripts/tbexact.js 2 200 outputs/pnegcensus-2-500.json > outputs/tbexact-2-200.json
node scripts/pnegcensus.js 2 1000 dump > /tmp/pneg1000-dump.json
node scripts/tbexact.js 2 500 /tmp/pneg1000-dump.json > outputs/tbexact-2-500.json
node scripts/pnegodd.js 2 1000 census > outputs/pnegodd-2-1000.json
node scripts/pnegoddp.js 2 1000 count > outputs/pnegoddp-count-2-1000.json
node scripts/pnegodd.js 2 60000 small > outputs/pnegodd-small-2-60000.json
node scripts/pnegsmallg.js 2 60000 > outputs/pnsg-2-60000.json
node scripts/g1slice.js 2 1000 > outputs/g1-2-1000.json
node scripts/oddr1.js 2 1000 denpos > outputs/oddr1-denpos-2-1000.json
node scripts/oddr1.js 2 1000 denneg > outputs/oddr1-denneg-2-1000.json
```

- r2div.js 2 120: 約 34 秒（L1 除数 census + L2 厳密 σ-走査 + L3 m-走査 + 全チェック）。
- pnegcensus.js 2 1000: 約 2 分（10.7 億候補の窓走査込み・決定的）。
- tbexact.js 2 500: 約 3 秒（合同ステップ列挙・PNEG h≤1000 行検証込み）。
- pnegodd.js 2 1000 census: 約 1 秒・pnegoddp.js 2 1000 count: 約 27 秒・
  pnegodd.js 2 60000 small: 約 1 分 40 秒・pnegsmallg.js 2 60000:
  約 2 分（すべて決定的・候補数は各出力の candidates フィールド）。
- g1slice.js 2 1000: 約 40 秒（素因数分解・約数対列挙・t-走査込み）・
  oddr1.js 2 1000 denpos: 約 27 秒・denneg: 約 1 秒（決定的）。
- K3432 kit（research/experiments/dmin-mnscan-1015z-20261226/outputs/）の
  mscan 出力は参照のみ（本キットに複製なし・K3434 と同じ規約）。
- witset-2-120.json（160KB・6,497 witness 行）は witdump モードで
  再生成可能なためキットには含めない。

## エピステミック区分

- **全称定理（手証明・本キット独自）**: ACCEPT-AUTO・Y3-POS・
  GCD-REFINE・DESCENT・INT-ASCENT・ASCENT-PRIM・M-H2-EXACT・
  PNEG-CENSUS・COMPLETE-CENSUS・TB-EXACT・EXACT-FAIL・FAIL-LOCUS・
  AUTO-DIV・R2-ODD-CENSUS・ODD-H-EXCLUSION・COMPLETE-CENSUS-4WAY・
  ODD-R1-EXCLUSION・ODD-R2ONLY・G1-SLICE・G1-NONEMPTY。
  いずれも初等（合同・gcd・有理根定理・不等式・p 進付値）で
  CASEB-EMPTY に依存しない。
- **独立再発見（出版済み・新規主張なし）**: DIV-CENSUS（= K3440
  R2-COUNT）・M-H2-COUNT（= K3439・同値形 M-H2-COUNT-ALT）。
  2 セッションの独立した導出・実装が同じ計数に到達したことを
  相互検証として記録する。
- **有限計算（補強・独立確認）**: 各 census 数値（P1/P2/Pneg・
  スケーリング統計・族員 4,486・包含検証 1,831）。証明の必要条件ではない。
- **OQ2 への回答**: DESCENT/INT-ASCENT/ASCENT-PRIM は全称だが、
  「9.0% だけが原始 witness の定数倍」という分解は h=2..120 の有限計算。
  反例の存在（core 非積分・g=1 クラス・計 64,603 個）は有限計算による
  反例提示であって「非原始 witness の完全分類」の全称定理ではない。
- **母集団の区別**: published 3,266/618（h=2..50）は den>0 母集団
  （t > h を含まない）で、正準母集団の厳密値は 2,877/510
  （K3440 SIGMA-DOMAIN と一致）。全称定理への影響なし（SCAN-GAP 節）。
- **奇数σ 母集団の位置づけ（K3454）**: 214 + 313,092 解
  （h≤1000）は本物の Case-A root-2 積分 MN-解だが、正準母集団の
  定義（t ≡ b mod 2）の外にある（t+b 奇）。census 数値は有限計算。
  COMPLETE-CENSUS-4WAY の分割構造は全称。SMALLG-60K の空集合性は
  有限観測（h≤60,000）。rad(g) | h（188/214）も有限観測・非全称。
  witness の定義・受理条件への影響なし（正準母集団外のため）。

## open questions（次課題）

1. **Pneg（den<0 側）の個数理論**: PNEG-CENSUS（K3444）で解集合は
   (h,σ) ごとの約数対の有限列挙に落ちたが、個数 N⁻(h,σ) の閉形式・
   漸近は未解決。稀少性の源泉は合同・整除条件（窓は 99.2% で非空・
   候補の通過率 ~5×10⁻⁷）。g ≥ 10（h ≤ 500）の理論的説明も未解決。
2. **gcd(tb,h) = h の普遍性**: TB-EXACT/FAIL-LOCUS/AUTO-DIV（K3453）
   で失敗の完全局所化は完了（失敗は 3 条件の積でのみ発生・
   DOMINANCE-DECOMP で 6.36% = 19.0% × 33.5% と定量分解）。
   残る標的は合同可能類内の失敗率 33.5%（補償項 v_p(t+b−σ+h) の
   分布）の理論化。
3. **k の構造特徴付け（K3433/K3434 と共有・並走注意）**:
   DIV-CENSUS は root-2 側の鏡像として kscan 方程式の因数対解析に
   形式的に対応するが、witness 側の族の問題には本キットでは寄与しない。
4. **root-1 側の除数パラメータ化**: root-1 積分解は ν = n/2h で
   2 次の合同方程式になり DIV-CENSUS のような線形化はできない。
   非原始 witness の完全分類（OQ2 の全称版）には root-1 側の
   core 積分性 2h' | X1' の構造解析が必要。
5. **奇数σ 側の構造（K3454・K3455 で部分的に解決）**: g=1
   スライスは閉形式で完全解決（G1-SLICE）。残り: g ≥ 3 の奇数
   スライス（合同条件 X ≡ −σh (mod g) が残るため単純な約数計数に
   落ちない）・den<0 側で g ≥ 17 が必要な理論的説明・17 | h の強制
   （7/7・rad(g) | h は 188/214）が全称か・den>0 側の密度・漸近。
   kx primitivity は奇数σ 解では root-1 積分性が常に不成立
   （ODD-R1-EXCLUSION）のため witness 側の関心からは閉じた。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
repo checkout なしのため未実施（次回統合時に実施）。
K 番号は push 時点の最新 main と照合して決定（K3439-K3442 は
1050z セッション・K3445/K3446 は w37・K3447-K3452・K3457-K3459・
K3460-K3465 は 1113z 等の並走セッションが使用済みを確認済み・
K3454・K3455 は空きを確認して本キットが使用・本キットは K3443・
K3444・K3450・K3453・K3454・K3455 の 6 項目）。
