# K-PARAM の独立第二証明・p-付値ルート (K3434)

実験 ID: kparam-thm-1050z-20261226 (fastlane 高速レーン・単独セッション)
対象: K3432 open question 1「K-PARAM (m | tb) の全称証明または反例」

## 概要

K3432 が予想として残した K-PARAM（全 1831 witness で m | tb・反例なし）は、
並走 1100z セッションが K3433 K-DIV（x-gap ルート: X = y2+y3 が原始類の
x-gap で EQ-GAP2-GEN により h | X・k = X/h）として 2026-12-26 10:53:22Z に
全称解決した。本キットは**独立の第二証明**を与える。主定理は次の 2 段構成:

- **T2 ROOT2-EXCLUSION-A**: Case-A witness はすべて root-1 受理
  （root-2 根の A 値 tb+h²−m が A2 = tb−h² 未満であるには m > 2h² が必要で
  Case A と矛盾・K3433 の y3− < 0 の A 値版で CASEB-EMPTY 非依存）。
- **T3 THM-KPARAM-ALG**: root-1 積分性 + 原始性 ⟹ m | tb
  （p-付値ルート・クラス実現を仮定しない）。

これらと K3432 MN-REDUCE・CASEA-WINDOW を組み合わせると
**原始 Case-A witness ⟹ m | tb**（系 C1・K-PARAM）が従い、
さらに **K-HEIGHT 恒等式** k = (y2+y3)/h と
**KSCAN-COMPLETENESS**（k-パラメータ化の witness に対する完全性）を得る
（両者は K3433 K-DIV と同時独立の再導出・同値の恒等式）。

手証明 5 本（全称・初等）を、独立の機械検証 4 層
（(m,n) 系全解の場合分け被覆 h=2..200・probe h=2..120・
witness 1831 件の恒等式検証・σ-走査 h=2..50）で補強した。

## K-DIV (K3433) との関係

| | K-DIV (K3433) | THM-KPARAM-ALG (本キット) |
|---|---|---|
| ルート | x-gap 構造（EQ-GAP2-GEN） | (m,n) 系の p-付値解析 |
| 仮定 | 原始 (−h,h,0) 三点点組（クラス実現） | root-1 積分性 + gcd(kx, 2h)=1（クラス実現不要） |
| 結論 | k ∈ ℤ≥2・k = X/h = T/h（正体まで） | m \| tb（k の正体は与えない） |
| root-2 排除 | y3− < 0（CASEB-EMPTY 経由） | A3' < A2 ⟺ m > 2h²（A 値版・Case A 内自足） |

両者で K-PARAM が独立の機構により二重に全称証明される。
THM-KPARAM-ALG はクラス実現を仮定しないため、witness でない
(m,n) 系の解（probe の 80,706 件など）にも適用できる。

## 記号と前提（K3418 GAP-FAM / K3422 / K3432 MN-REDUCE を引き継ぐ）

h ≥ 2、q0 = 2h。kernel 形 (−h, h, 0) の原始三点点組は標準配置で
(t, b)（t = y2−y1 > h、b = y2+y1 > t、t ≡ b mod 2）と書かれ、
A1 = tb+h²、A2 = tb−h²、M = (t²+h²)(b²+h²)。
原始性は kx = A1 mod 2h、gcd(kx, 2h) = 1（K3422 クラス原始性）。

master quadratic（第 3 点の y3）:

```
2h·y3² + (2h·y2 − tb − h²)·y3 + h·tb − y2·(tb+h²) = 0、  y2 = (t+b)/2
```

判別式 disc = [(t+h)(b+h)]² − 8h²·tb、これが MN-REDUCE の (m,n) 系

```
m + n = (t+h)(b+h)、  mn = 2h²·tb
```

に帰着する（K3432）。2 根は

```
y3  = (tb + h² − m)/(2h)   (root-1)
y3' = (m − h(t+b))/(2h)    (root-2)
```

で、y3 + y3' = (tb+h²−h(t+b))/(2h)。各根に対応する第 3 点の A 値は
A 値 = A1 − 2h·(y2 + 根) より

```
A3(root-1)  = m − h(t+b)
A3'(root-2) = tb + h² − m
```

witness の受理条件（K3422・K3432 と同じ）は第 3 点の A 値 < A2 = tb−h²。
Case A は m < 2h²（CASEA-WINDOW・分母 2h²−m > 0）。

## 補題 L1（k = n/2h²）

k := tb/m（有理数）とおくと mn = 2h²·tb より n = 2h²·k。
特に **K-PARAM（m | tb ⟺ k ∈ ℤ）⟺ 2h² | n**。

## 補題 L2（root-1 積分性 ⟺ 2h | n）

```
n = (t+h)(b+h) − m = (tb + h² − m) + h(t+b) = (tb+h²−m) + 2h·y2
```

t ≡ b (mod 2) より y2 ∈ ℤ。ゆえに **2h | tb+h²−m ⟺ 2h | n**。
成立時は y3 = ν − y2（ν := n/2h）。

## 定理 T1（K-HEIGHT 恒等式・全称）

root-1 積分性の下で n = 2h(y2+y3)、ゆえに **k = n/(2h²) = (y2+y3)/h**。
（k が整数かどうかに依らず A 値の恒等式として成立。整数性は C1 から従う。）

## 定理 T2（ROOT2-EXCLUSION-A・全称）

root-2 受理 witness は A3' = tb+h²−m < A2 = tb−h² を要求するが、
これは 2h² < m と同値であり、Case A（m < 2h²）と矛盾する。
ゆえに **全 Case-A witness は root-1 受理である**。

## 定理 T3（THM-KPARAM-ALG・全称）

**主張**: 2h | tb+h²−m（root-1 積分性）かつ gcd(kx, 2h) = 1（原始性）ならば
m | tb。

**証明（短縮形）**: root-1 積分性より tb+h² ≡ m (mod 2h)、ゆえに
kx = (tb+h²) mod 2h = m mod 2h、したがって gcd(m, 2h) = 1。
m ∤ tb と仮定するとある素数 p で v_p(m) > v_p(tb)。p | m と
gcd(m, 2h) = 1 より p ∤ 2h、特に v_p(h) = 0（p = 2 なら 2 ∤ m で
v_2(m) = 0、bad になり得ない）。mn = 2h²·tb の p-付値比較で

```
v_p(m) + v_p(n) = 2·v_p(h) + v_p(tb) = v_p(tb)
```

ゆえに v_p(m) ≤ v_p(tb) となり矛盾。∎

**証明（場合分け形・機械検証の対象）**: 同じ結論を bad 素数ごとの場合分け
でも得られる。m ∤ tb に対し bad 素数 p（v_p(m) > v_p(tb)）を取る。

- **M1（p 奇素数）**: mn = 2h²tb の付値比較より v_p(m) ≤ 2v_p(h)+v_p(tb)、
  v_p(m) > v_p(tb) より η := v_p(h) ≥ 1（p | h）。root-1 積分性
  2h | tb+h²−m を mod p で読むと p | h²・p | m より p | tb（τ := v_p(tb) ≥ 1）。
  τ < 2η なら v_p(tb+h²) = τ で v_p(m) = μ > τ より
  v_p(tb+h²−m) = τ、2h | tb+h²−m より τ ≥ η。τ ≥ 2η なら当然 τ ≥ η。
  いずれの場合も v_p(tb+h²) ≥ min(τ, 2η) ≥ η かつ v_p(2h·q) ≥ η なので
  kx = (tb+h²) − 2h·q は p^η で割り切れ、p | kx かつ p | 2h で非原始。
- **X1（p = 2、t, b 奇）**: bad より m 偶。h 偶なら tb+h²−m は奇で
  2h | 奇 不成立（積分性矛盾）。h 奇なら v_2(m)+v_2(n) = 1+0+0 = 1 より
  {v_2(m), v_2(n)} = {1, 0}、m ≡ 2 (mod 4)・n 奇で m+n 奇。一方
  m+n = (t+h)(b+h) は (t+h), (b+h) とも偶で偶。矛盾。
- **X2（p = 2、t, b 偶、h 奇）**: bad より m 偶。tb ≡ 0 (mod 4)・h² 奇より
  tb+h²−m は奇で 2h | 奇 不成立（積分性矛盾）。
- **M2（p = 2、t, b, h すべて偶）**: A1 = tb+h² ≡ 0 (mod 4) かつ
  2h ≡ 0 (mod 4) より kx ≡ 0 (mod 4)、gcd(kx, 2h) ≥ 4 で非原始。

いずれの場合も bad は原始性と両立しない。∎

## 系 C1（K-PARAM・全称・独立第二証明）

原始 Case-A witness は T2 より root-1 受理であり、T3 より m | tb。
K-PARAM は K3433 K-DIV（x-gap ルート・10:53:22Z 先着）と本キットの
p-付値ルートで独立に全称証明される（仮定の相補は上表）。

## 系 C2（KSCAN-COMPLETENESS・全称）

k ∈ ℤ（C1）のとき m = tb/k、n = 2h²k。m+n = (t+h)(b+h) への代入を
変形すると

```
(k−1)·tb + k·h·(t+b) = k·h²·(2k−1)
```

両辺に (k−1) を掛けて k²h² を加えると

```
((k−1)t + kh)((k−1)b + kh) = k·h²·(2k²−2k+1)
```

（展開: 左辺 = (k−1)²tb + kh(k−1)(t+b) + k²h² = (k−1)[(k−1)tb+kh(t+b)] + k²h²
= (k−1)kh²(2k−1) + k²h² = kh²(2k²−2k+1)。）

よって **全原始 Case-A witness はこの k-パラメータ化方程式の正整数解として
過不足なく表れる**。kscan（((k−1)t+kh) | kh²(2k²−2k+1) の除数走査・K3432）
は漏れのない探索器である（k の上限は運用上の制約で数学的なものではない）。

## R2ONLY-STRUCTURE（root-2-only 解の構造）

root-2 積分性 2h | m−h(t+b) は h | m と σ := m/h の偶奇条件
σ ≡ t+b (mod 2) に同値。t ≡ b (mod 2) より σ は常に偶数。
m = hσ をシステムに代入すると

```
h(σ² + 2tb) = σ(t+h)(b+h)、  b = hσ(t+h−σ) / (t(2h−σ) − σh)
```

（σ < 2h が Case A m = hσ < 2h²）。σ-走査（scan3.js）は
この式の整数解を直接列挙する独立探索器である。

## 機械検証（4 層・すべて決定的）

1. **kparam-verify**（h = 2..200・(m,n) 系全解）: Case-A の全整数解
   257,720 件（b > t > h・t ≡ b mod 2）を列挙。root いずれかで積分な解
   215,801 件、うち m ∤ tb（bad）75,682 件（root-1 bad 66,883・
   root-2-only bad 8,799）。全 root-1 bad を場合分けで分類:
   **M1 = 38,466、M2 = 34,014、X1 = 0、X2 = 0、原始 bad = 0、
   uncovered = 0**。root-2-only bad 8,799 件は全て m < 2h²
   （r2onlyMle2h2 = r2onlyTotal = 8,799）で T2 の A3<A2 witness
   argument がすべてを除外する（X1/X2 の理論予測 0 と実測 0 が一致）。
2. **probe**（h = 2..120・witness/roster フィルタなし）: 積分解 80,706 件中
   m ∤ tb 26,358 件、**原始 bad 0 件**（mNotDivPrim = 0）。
3. **kident-verify**（K3432 kit の全 1831 witness）: k = (y2+y3)/h
   （T1）・k-パラメータ化式（C2）・root-1 積分性 + A3 < A2・Case A を
   BigInt で検証し **1831/1831 PASS**（nBad = 0）。
   K3432 kit（research/experiments/dmin-mnscan-1015z-20261226/outputs/）
   の mscan 出力を第 1 引数のディレクトリから読む（重複コピーなし）。
4. **scan3**（σ-走査・h = 2..50）: root-2 積分解 3,266 件・root-2-only
   618 件を直接列挙し、**全て非原始**（r2onlyPrim = 0）。
   σ は常に偶数・m = hσ を確認。

## エピステミック区分

- **全称定理（手証明）**: L1・L2・T1・T2・T3・C1・C2・R2ONLY-STRUCTURE
  の積分性部分。
- **有限計算（補強）**: kparam-verify h=2..200・probe h=2..120・
  scan3 h=2..50 の各数値。証明の必要条件ではなく独立確認
  （T3 の場合分けの完全被覆・X1/X2 の不発生・原始 bad の不在）。
- **適用範囲**: T3 は「root-1 積分性 + kx 原始性を持つ (m,n) 系の解」
  でクラス実現を仮定しない。C1 は「原始 Case-A witness」経由。
  非原始 witness（スケーリングで得られるもの）は T3 の対象外。
  k ≥ 2 は kscan の運用制約。

## open questions（次課題）

1. **k の構造特徴付け**: C2 により witness 探索は
   ((k−1)t+kh) | kh²(2k²−2k+1) の除数問題に帰着。Family A（k = h+1）
   以外の族の存在と h ごとの最小 k の評価式（K3433 open question と共有）。
2. **非原始 witness のスケーリング構造**: 原始 witness の定数倍で
   あることの証明（T3 の原始性仮定を外した場合の分類・M1/M2 の
   bad 素数のスケーリングでの挙動）。
3. **σ-走査の h > 50 延長と root-2-only 非原始の理論説明**:
   R2ONLY-STRUCTURE の原始 bad 不存在の証明は未完（618 件は有限確認）。
4. **2h² | n の直接理論**: L1 より K-PARAM ⟺ 2h² | n。witness の
   n = 2h²k の k への構造的到達（K-HEIGHT 経由の y2+y3 の h-整除）の
   別証明の有無。

## 再現

```
node scripts/kparam-verify.js 2 200 > outputs/kparam-verify-2-200.json
node scripts/probe.js 2 120 > outputs/probe-2-120.json
node scripts/scan3.js 2 50 caseA > outputs/scan3-2-50.json
node scripts/kident-verify.js <K3432-kit-outputs-dir> > outputs/kident-summary.json
```

- kparam-verify.js: h=2..200 で約 6 分（単一 Node.js プロセス・決定的）。
- probe.js: h=2..120 で約 30 秒。
- scan3.js: h=2..50 で約 20 秒。
- kident-verify.js: K3432 kit の outputs ディレクトリ
  （mscan-4-60.json・mscan-61-90.json・mscan-91-120.json）を第 1 引数で
  指定。mscan-2-3.json は witness 0 件のため対象外。
- 出力 JSON は jq で pretty-print 済み（単行 64KB 超過対策）。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
repo checkout なしのため未実施。K3432 kit の mscan 出力は本キットに
複製せず参照のみ。

---

# R2-PRIM / R2-GCD: root-2 積分解の非原始性 (K3438)

K3434 の R2ONLY-STRUCTURE で有限観測した「root-2-only 618 件すべて非原始」
(h=2..50) を**全称定理化**する。

## 補題 A（root-2 積分 + gcd(tb,h)=1 の不可能性・全称）

**主張**: h ≥ 2、Case A (m < 2h²)、b > t > h、t ≡ b (mod 2)、
(m,n) 系 m+n=(t+h)(b+h), mn=2h²tb の正整数解で root-2 積分性
2h | m−h(t+b) を満たすものは gcd(tb, h) = 1 であり得ない。

**証明**: gcd(tb, h) = 1 と仮定する。root-2 積分性より h | m
（h | h(t+b) なので h | m）。m = hσ とおく。mn = 2h²tb より σn = 2h·tb。
m+n = (t+h)(b+h) に n = 2h·tb/σ を代入して両辺 σ 倍:

```
hσ² + 2h·tb = σ(t+h)(b+h) = σ·tb + σh(t+b) + σh²
```

mod h で読むと σ·tb ≡ 0 (mod h)。gcd(tb, h) = 1 より **h | σ**。
σ = hs とおくと m = h²s。Case A より h²s < 2h² すなわち s < 2、
s ≥ 1 より s = 1、**m = h²**。このとき mn = 2h²tb より n = 2tb、
m+n = h²+2tb = tb+h(t+b)+h² より **tb = h(t+b)**。すると

```
gcd(tb, h) = gcd(h(t+b), h) = h·gcd(t+b, h) ≥ h ≥ 2 > 1
```

で仮定に矛盾。∎

## 系 R2-GCD（全称）

Case-A root-2 積分解はすべて gcd(tb, h) ≥ 2 を満たす。

## 系 R2-PRIM（全称）

原始性（gcd(kx, 2h) = 1・kx = (tb+h²) mod 2h）は gcd(tb, h) = 1 を含意
する: kx ≡ A1 = tb+h² (mod h) より gcd(kx, h) = gcd(A1, h) = gcd(tb, h)、
gcd(kx, 2h)=1 ⟹ gcd(kx, h)=1。よって補題 A と合わせて
**Case-A 原始解は root-2 積分になり得ない**。

## M-H2-FAM（m = h² 型の族構造）

補題 A の証明は「root-2 積分 + gcd(tb,h)=1」が m = h² に帰着することを
示す。逆に m = h² を満たす root-2 積分解は (t−h)(b−h) = h²・
tb = h(t+b) を満たし、gcd(tb, h) ≥ h で非原始。これらは
**root-1 も積分**（2h | tb+h²−m = tb = h(t+b)、t ≡ b (mod 2) より
2 | t+b）。**m = h² 型は h 偶のみに存在する**（h 奇では σ = m/h = h
が奇で、t ≡ b (mod 2) ⟹ t+b 偶 ⟹ root-2 積分条件 σ ≡ t+b (mod 2)
が不成立）。h 偶の実例は t, b も偶で
kx = (tb+h²) mod 2h = h·((t+b+h) mod 2) = **0 ちょうど**
（t+b+h 偶）すなわち原始性の定義 kx ≠ 0 の段階で自明に非原始。
h=2..50 で 77 実例（すべて h 偶・root-1 積分・kx=0・gcd(tb,h) ≥ h）、
全て族方程式を満たす（r2prim-2-50.json・追加検証 mh2check）。

## ROOT2-EXCLUSION への含意（第三の独立ルート）

Case-A witness（原始）は root-2 受理になり得ない。その理由は
(a) K3434 ROOT2-EXCLUSION-A: root-2 根の A 値 tb+h²−m < A2 は
m > 2h² を要求し Case A と矛盾、(b) K3433 K-DIV: y3− < 0
（CASEB-EMPTY 経由）、に加えて (c) **R2-PRIM: root-2 積分性自体が
原始性と両立しない**。(c) は witness 受理条件・A 値順序・CASEB-EMPTY
のいずれも使わない、積分性の段階での排除で最も強い。

## 機械検証（r2prim-check・h=2..50）

σ-走査（σ 偶数・2 ≤ σ ≤ 2h−2・Case A）で root-2 積分解を全列挙:

- root-2 積分解 **3,266 件**（scan3 の nSol と一致・独立実装）。
- **原始 0 件**（primR2 = 0）。R2-PRIM の予測どおり。
- **gcd(tb, h) = 1 の解 0 件**。R2-GCD の予測どおり。
- m = h² 型 **77 件**、全て (t−h)(b−h) = h² かつ tb = h(t+b) を満たす
  （M-H2-FAM の確認）。

## 再現（追加分）

```
node scripts/r2prim-check.js 2 50 > outputs/r2prim-2-50.json
```

約 9 秒・決定的。

---

# M-H2-COUNT: m = h² 型の計数公式 (K3439)

K3438 M-H2-FAM の h ごとの個数を閉じた式で与える。

## 定理（全称）

h = 2^a·u（u 奇・a ≥ 1）とする。Case-A root-2 積分解のうち m = h² を
満たすものの個数は

```
N(h) = 0                                  (h 奇)
N(h) = #{(e, f) : 1 ≤ e ≤ 2a−1, f | u², 2^e·f < 2^a·u}   (h 偶)
```

## 証明

m = h² 型解は d := t−h、b−h = h²/d とパラメータ表示され
（M-H2-FAM: (t−h)(b−h) = h²）、b > t ⟺ d < h。
root-2 積分条件 σ ≡ t+b (mod 2)（σ = h）と t ≡ b (mod 2) は
h 偶のとき同じ条件 d ≡ h²/d (mod 2) に帰着する
（t = h+d ≡ d、b = h+h²/d ≡ h²/d (mod 2)、t+b ≡ d+h²/d (mod 2)、
σ = h ≡ 0）。d ≡ h²/d (mod 2) で両奇は h² 奇 ⟹ h 奇 の矛盾なので
両偶、すなわち v₂(d) ≥ 1 かつ v₂(h²/d) ≥ 1。v₂(d) + v₂(h²/d) = 2a
より **1 ≤ v₂(d) ≤ 2a−1**。d = 2^e·f（f | u²・f 奇）と書くと
d < h = 2^a·u と合わせて公式を得る。h 奇では σ = h が奇に対し
t ≡ b (mod 2) ⟹ t+b 偶で root-2 積分条件が不成立・解なし。
逆に条件を満たす (e, f) から t = h+d、b = h+h²/d は
tb = h(t+b)（展開で確認）を満たし、m = h²・n = 2tb でシステムが
成立・root-2 積分も σ = h と d ≡ h²/d (mod 2) から成立。∎

## 機械検証（mh2count・h=2..200）

σ-走査の直接列挙と約数対公式を h = 2, 4, ..., 200 の全偶数帯で
照合: **走査 547 件 = 公式 547 件・不一致 0**。
h = 2..50 の部分計数 77 は K3438 の r2prim-2-50.json の mIsH2 = 77
と一致。

## 再現（追加分）

```
node scripts/mh2count.js
```

約 1 秒・決定的。

---

# R2-COUNT: 全 σ の約数双射と計数公式 + SIGMA-DOMAIN 訂正 (K3440)

K3439 の σ = h スライス（M-H2-COUNT）を全 σ に一般化する双射定理と、
K3434/K3438 の σ-走査の定義域に関する訂正をまとめる。

## 定理 R2-COUNT（全称）

h ≥ 2・偶数 σ ∈ [2, 2h−2] を固定し、g := 2h−σ > 0・
C := hσ((σ−h)² + h²) と置く。X := g·t − σh・Y := g·b − σh と
定めると、(t, b) が簡約系 h(σ² + 2tb) = σ(t+h)(b+h) を満たすのは
X·Y = C のとき、かつそのときに限り、さらに

- t 整数 ⟺ X ≡ −σh (mod g)・b 整数 ⟺ Y ≡ −σh (mod g)
- t ≡ b (mod 2) ⟺ X ≡ Y (mod 2g)（両方が −σh (mod g) の下で）
- b > t ⟺ Y > X・t > h ⟺ X > 2h(h−σ)（σ ≥ h では自動）

が成り立つ。よって Case-A root-2 積分 MN 解（m = hσ・n = 2h·tb/σ・
b > t > h・t ≡ b (mod 2)）の (h, σ) ごとの個数は

```
N(h, σ) = #{X : X | C, X ≡ −σh (mod g), C/X ≡ −σh (mod g),
              X ≡ C/X (mod 2g), X > max(0, 2h(h−σ)), X² < C}
```

であり、N(h) = Σ_σ N(h, σ) は有限確定値（X² < C から各 (h, σ) の
解集合の有限性が即座に出る。scan3/r2prim の break ヒューリスティクス
が暗黙に仮定していた完全性がこの形で閉じる）。

**σ = h スライス**: g = h・C = h⁴・X = h·d と置くと
d | h²・d ≡ h²/d (mod 2)・0 < d < h となり、M-H2-COUNT (K3439) の
約数対公式に正確に一致する（R2-COUNT は M-H2-COUNT の厳密な一般化）。

**証明**: 恒等式 X·Y = g²tb − σhg(t+b) + σ²h² と
C = hσ(σ² − 2hσ + 2h²) を比較すると X·Y = C ⟺
g·tb = σh(t+b−σ+h) ⟺ 簡約系（g ≠ 0 で割る）。合同条件は
t = (X+σh)/g・b = (Y+σh)/g の整数性・偶奇の直接の翻訳。
t > h ⟺ X + σh > gh ⟺ X > h(g−σ) = 2h(h−σ)。逆方向は
t, b の定義から簡約系・m = hσ・n = 2h·tb/σ（簡約系から自動に整数）
・m + n = (t+h)(b+h) が復元される。∎

## SIGMA-DOMAIN 訂正（K3434/K3438 へする訂正）

scan3.js・r2prim-check.js の σ-走査は t > h を検査しておらず、
pole = σh/(2h−σ) < h となる σ < h で t ≤ h の行（MN 系の定義域
b > t > h の外）が混入していた。h = 2..50 で **389 行の混入**:

| 量 | 出版値 (σ-走査) | MN 定義域の正しい値 |
|---|---|---|
| root-2 積分解 (h=2..50) | 3,266 | **2,877** |
| root-2-only (h=2..50) | 618 | **510** |
| m = h² 型 (h=2..50) | 77 | 77（不変・σ=h ⟹ pole=h ⟹ t>h 自動） |
| m ≠ h² 型 (h=2..50) | 3,189 | **2,800** |

影響: **K3434/K3438/K3439 の全称定理はすべて無影響**（証明は t > h
を一切使わず、より大きな集合（簡約系の全整数解）の上で成立している。
混入行も含めて「原始 0・gcd(tb,h)=1 は 0」は検証済みなので、MN 定義域
の部分集合でも成立）。kparam-verify.js・probe.js（tlo = h+1 使用）の
出版値（257,720・8,799・80,706）は無影響。M-H2-COUNT の 547 は無影響
（σ = h ⟹ tStart = h+1 が自動）。訂正されるのは σ-走査由来の計数
（K3434 README の「root-2-only 618」・K3438 の「3,266 / 618 / 3,189」・
K3439 open question 1 の「3,189」）。

## 機械検証（r2count・三方/二方照合）

- h = 2..50 **三方一致**: σ-走査 (t>h フィルタ) = MN 直接 (明示的
  root-2 判定・独立実装) = 約数公式 = **2,877**、(h, σ) 件ごとの
  不一致 0。σ-走査の無フィルタ計数 (3,266・618・smallT=389) も
  同時に記録し、訂正の根拠とする。m=h² スライス 77 = K3438 出版値。
- h = 2..200 **二方一致**: MN 直接 = 約数公式 = **45,634**、
  (h, σ) 件ごとの不一致 0。root-2-only 8,799 は kparam-verify の
  出版値 (K3434) と一致（正しい定義域での相互確認）。
  σ=h スライス 547 = M-H2-COUNT (K3439) と正確に一致。

## 再現（追加分）

```
node scripts/r2count.js 2 50      # 三方照合 (σ-走査込み)・約 8 秒
node scripts/r2count.js 2 200 0   # 二方照合・約 1 秒
```

決定的。

---

# SIGMA-MAX-COUNT: σ = 2h−2 スライスの閉形式と完全特徴付け (K3441)

R2-COUNT (K3440) の最大 σ スライス σ = 2h−2 は g = 2 に帰着し、
M-H2-COUNT と同じ v₂-窓パターンの閉形式を持つ。

## 定理（全称）

h ≥ 3 とする（h = 2 は σ = h の退化スライスで両者とも 0）。
C' := h(h−1)((h−1)² + 1) と置くと

```
N(h, 2h−2) = #{d : d | C', 1 ≤ v₂(d) ≤ v₂(C') − 1, d² < C'}
```

であり、特に **N(h, 2h−2) = 0 ⟺ h ≡ 3 (mod 4)**（完全特徴付け）。
h ≢ 3 (mod 4) では N ≥ 1 が明示的 witness で構成できる:
h 偶なら d = 2(h−1)・h ≡ 1 (mod 4) なら d = (h−1)/2^{v₂(h−1)−1}。

**証明**: σ = 2h−2 で g = 2・C = h(2h−2)((h−2)²+h²) = 4C'。
残留 −σh = −(2h−2)h は偶なので X, Y は偶。X = 2X'・Y = 2Y' と
置くと X'Y' = C'。偶奇条件 X ≡ Y (mod 4) は X' ≡ Y' (mod 2)。
h(h−1) が偶なので C' は偶で X', Y' が両奇は不可能、同奇偶なら
両偶、すなわち 1 ≤ v₂(X') ≤ v₂(C')−1（このとき v₂(Y') ≥ 1 自動）。
σ = 2h−2 > h (h > 2) で t > h は自動。順序は X'² < C'。∎

**ゼロ判定の証明**: v₂(C') を計算すると、h 偶なら v₂(h) + 1 ≥ 2
（(h−1)² + 1 ≡ 2 (mod 8)）・h 奇なら v₂(h−1)（(h−1)² + 1 は奇）。
よって v₂(C') = 1 ⟺ h ≡ 3 (mod 4)。h 偶の witness:
d = 2(h−1) は v₂ = 1 ≤ v₂(h) = v₂(C')−1・d | C'
（C'/d = h((h−1)²+1)/2 は整数）・d² < C'（4(h−1) < h((h−1)²+1)・
h ≥ 4）。h ≡ 1 (mod 4) の witness: s := v₂(h−1) ≥ 2・
d = (h−1)/2^{s−1} は v₂ = 1・d | C'（C'/d = 2^{s−1}·h·w·((h−1)²+1)・
w = (h−1)/2^s）・d² < C'（d ≤ (h−1)/2 と C' ≥ h(h−1)² で
h ≥ 5）。∎

## 機械検証（sigmax・h=2..500）

- 約数公式 (R2-COUNT) = 閉形式 = **16,640**・不一致 0。
- ゼロ判定: h ≡ 3 (mod 4) で N ≠ 0 の例外 0 件・h ≢ 3 (mod 4) で
  N = 0 の例外 0 件（h ≥ 3）。
- witness 構成: **373/373 OK・fail 0**（h = 3..500 の h ≢ 3 (mod 4)
  全部で明示的 witness が条件を満たすことを直接検証）。

## 再現（追加分）

```
node scripts/sigmax.js 2 500
```

約 1 秒・決定的。

---

# SIGMA-4-COUNT: σ = 2h−4 スライスの閉形式と完全特徴付け (K3442)

R2-COUNT (K3440) の第2最大 σ スライス σ = 2h−4（g = 4）も完全に決定できる。

## 定理（全称）

h ≥ 3 とする（σ = 2h−4 ≥ 2 は h ≥ 3 を要求）。

1. **h 奇 ⟹ N(h, 2h−4) = 0**。g = 4・σh = (2h−4)h ≡ 2 (mod 4)
   （h 奇）なので X = 2X'・Y = 2Y' で X', Y' は奇。X'Y' = C/4 =: C'' =
   h(h−2)((h−2)²+4)（奇）。偶奇条件 X ≡ Y (mod 8) は X' ≡ Y' (mod 4)。
   ところが **C'' ≡ 3 (mod 4) がすべての奇 h で成立**
   （h ≡ 1: 1·3·1・h ≡ 3: 3·1·1）ので X', Y' は常に逆の mod-4 類に
   あり、条件は決して成立しない。
2. **h 偶 = 2k（h ≥ 4）**: C'(k) := k(k−1)((k−1)²+1)（K3441 の定数）
   と置くと
   ```
   N(h, 2h−4) = #{d : d | 4C'(k), 1 ≤ v₂(d) ≤ v₂(C'(k))+1, d² < 4C'(k)}
   ```
   証明: σh = 8k(k−1) ≡ 0 (mod 8) なので X ≡ 0 (mod 4)・X = 4X'。
   C = 64·C'(k)・Y = 16C'(k)/X' で、Y ≡ 0 (mod 4) ⟺ X' | 4C'(k)。
   偶奇条件 X ≡ Y (mod 8) ⟺ X' ≡ 4C'(k)/X' (mod 2) で、
   X'·(4C'(k)/X') = 4C'(k) が偶なので両奇は不可能・両偶のみ、
   すなわち 1 ≤ v₂(X') ≤ v₂(C'(k))+1。順序は X'² < 4C'(k)。
   t > h は自動（h > 4 で σ > h・h = 4 は σ = h の退化スライス）。
3. **完全ゼロ判定: N(h, 2h−4) = 0 ⟺ h 奇**。h 偶では明示的 witness
   d = X' = h−2 = 2(k−1) で N ≥ 1: d | 4C'(k)（商 2k((k−1)²+1)）・
   v₂(d) = 1+v₂(k−1) ≤ v₂(C'(k))+1（(k−1) | C'(k)）・
   d² < 4C'(k) ⟺ (k−1) < k((k−1)²+1)（k ≥ 2）。∎

σ = 2h−2（K3441・ゼロ ⟺ h ≡ 3 (mod 4)）と σ = 2h−4（本項目・
ゼロ ⟺ h 奇）で、上位2つの σ スライスの計数が完全決定された。
g ≥ 6 のスライスはより複雑（h=4..300 の g=6 帯で総計 5,082・
非零多数）。

## 機械検証（sig4・h=3..600）

- 約数公式 (R2-COUNT) = 閉形式 = **20,933**・不一致 0。
- ゼロ判定: h 奇で N ≠ 0 の例外 0 件・h 偶で N = 0 の例外 0 件。
- witness 構成: **299/299 OK・fail 0**（h = 4..600 の偶数全部で
  d = h−2 が条件を満たすことを直接検証）。

## 再現（追加分）

```
node scripts/sig4.js 3 600
```

約 2 秒・決定的。
