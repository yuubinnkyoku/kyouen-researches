# root-1 受理の自動性・GCD 精密化・スケーリング構造・OQ2 反例 (K3443)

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
```

- r2div.js 2 120: 約 34 秒（L1 除数 census + L2 厳密 σ-走査 + L3 m-走査 + 全チェック）。
- pnegcensus.js 2 1000: 約 2 分（10.7 億候補の窓走査込み・決定的）。
- K3432 kit（research/experiments/dmin-mnscan-1015z-20261226/outputs/）の
  mscan 出力は参照のみ（本キットに複製なし・K3434 と同じ規約）。
- witset-2-120.json（160KB・6,497 witness 行）は witdump モードで
  再生成可能なためキットには含めない。

## エピステミック区分

- **全称定理（手証明・本キット独自）**: ACCEPT-AUTO・Y3-POS・
  GCD-REFINE・DESCENT・INT-ASCENT・ASCENT-PRIM・M-H2-EXACT・
  PNEG-CENSUS・COMPLETE-CENSUS。
  いずれも初等（合同・gcd・有理根定理・不等式）で CASEB-EMPTY に依存しない。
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

## open questions（次課題）

1. **Pneg（den<0 側）の個数理論**: PNEG-CENSUS（K3444）で解集合は
   (h,σ) ごとの約数対の有限列挙に落ちたが、個数 N⁻(h,σ) の閉形式・
   漸近は未解決。稀少性の源泉は合同・整除条件（窓は 99.2% で非空・
   候補の通過率 ~5×10⁻⁷）。g ≥ 10（h ≤ 500）の理論的説明も未解決。
2. **gcd(tb,h) = h の普遍性**: root-2 積分解の 94.7%（h=2..120・P2 で
   16,284/17,201）が gcd(tb,h) = h ちょうど。GCD-REFINE の s = 1
   （m = h²/d）が支配的である理由の理論化は未解決。
3. **k の構造特徴付け（K3433/K3434 と共有・並走注意）**:
   DIV-CENSUS は root-2 側の鏡像として kscan 方程式の因数対解析に
   形式的に対応するが、witness 側の族の問題には本キットでは寄与しない。
4. **root-1 側の除数パラメータ化**: root-1 積分解は ν = n/2h で
   2 次の合同方程式になり DIV-CENSUS のような線形化はできない。
   非原始 witness の完全分類（OQ2 の全称版）には root-1 側の
   core 積分性 2h' | X1' の構造解析が必要。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
repo checkout なしのため未実施（次回統合時に実施）。
K 番号は push 時点の最新 main と照合して決定（K3439-K3442 は
1050z セッションが使用済みを確認済み・本キットは K3443 と
PNEG-CENSUS 部分の K3444 の 2 項目）。
