# mncase: CASEB-EMPTY（Case B の全称空洞化）+ K-DIV（K-PARAM 予想の全称解決）+ ROSTER-EXACT（K3432 名簿の完全名簿化）

- 日時: 2026-12-26 1100Z（fastlane 高速レーン・単独セッション）
- 前段: K3418（EQ-GAP2-GEN・x-gap 法則）・K3422（DMIN-FINITE・DMIN-DICHOTOMY）・K3423（FAM-NEC）・K3424（名簿訂正 87）・K3432（MN-REDUCE・CASEA-WINDOW・K-PARAM 予想・1831 witness）
- 本キットの検証器: `scripts/mncase.js`（wit/box・BigInt・決定的）+ `scripts/xcheck.js`（regress/gscanx 比較器）
- 入力データ: K3432 出版済み `research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-{4-60,61-90,91-120}.json`（BCAP=0・全 117 帯・1831 witness）

## 概要

K3432 が残した 2 つの OPEN — **「Case B（m > h(t+h)）は未探索」**と
**「m | tb が全称かは OPEN」（K-PARAM 予想）** — を、どちらも初等論法で
解決した。

1. **CASEB-EMPTY（全称・初等）**: MN 系 m+n=(t+h)(b+h), mn=2h²tb の
   正の解で b > 0, t > h を満たすものは、すべて m < 2h²t/(t+h) < 2h²
   （Case A）にある。Case B は空的。証明は 6 行（下記）。
2. **K-DIV（全称・K-PARAM の解決）**: 原始 (−h,h,0) 三点点組（クラス
   サイズ不問）の第 3 点 y3 に対し k := (y2+y3)/h が整数（k ≥ 2）で、
   y3 = kh − y2・n = 2kh²・m·k = tb・
   ((k−1)t+kh)((k−1)b+kh) = kh²(2k²−2k+1) が全て成り立つ。
   k の正体は **k = X/h = T/h（x-gap 法則で強制される正規化スパン）**。
3. **ROSTER-EXACT（系・有限データの完全名簿化）**: CASEB-EMPTY +
   CASEA-WINDOW により K3432 の mscan（BCAP=0・skippedBig=0）は
   候補 (t,b) の完全列挙である。よって **h ∈ {4..120} の各帯で
   kernel 側 D=h・k=3 クラスは出版済みリストが過不足なく全て**
   （per-band 計数は 1..45、h∈{4..24} の合計は K3424 訂正済み名簿
   87 と帯ごと一致）。h ∈ {2,3} は 0 個で、K3422 DMIN-DICHOTOMY の
   独立第二証明になる。

## 定理 1: CASEB-EMPTY（全称・初等・実数上で成立）

**主張.** h ≥ 1, t > h, b > 0 を実数（整数を含む）、(m,n) を正の実数対
とし m ≤ n とする。連立

```
m + n = (t+h)(b+h),   m·n = 2h²·tb
```

を満たすならば、必ず m < 2h²·t/(t+h) < 2h² が成り立つ。

**証明.** n = 2h²tb/m を第 1 式に代入して m 倍し、b について整理すると

```
b·(2h²·t − m(t+h)) = m·(h(t+h) − m)        … (★)
```

を得る（b-formula。係数が 0 の場合は別途扱う）。まず

```
h(t+h) > 2h²·t/(t+h)  ⟺  (t+h)² > 2ht  ⟺  (t−h)² > 0   … (†)
```

は t > h で常に成立。

(i) **中間帯 2h²t/(t+h) ≤ m ≤ h(t+h)**: (★) の左辺係数 ≤ 0、右辺 ≥ 0。
b > 0 より左辺 ≤ 0 かつ右辺 ≥ 0 なので等号が必要だが、係数 = 0 なら
m = 2h²t/(t+h) かつ m(h(t+h)−m) = 0 より m = h(t+h)、(†) と合わせて
(t−h)² = 0、すなわち t = h で t > h に矛盾。右辺 = 0（m = h(t+h)）も
同様に係数 = 0 を強制して同じ矛盾。よって中間帯に解はない。

(ii) **Case B: m ≥ h(t+h)**（等号は (i) で既に排除済みなので m > h(t+h)）:
mn = 2h²tb より

```
n = 2h²·tb/m < 2h²·tb/(h(t+h)) = 2h·tb/(t+h)      … (‡)
```

また m ≤ n より n ≥ (m+n)/2 = (t+h)(b+h)/2。(‡) と合わせて

```
(t+h)(b+h)/2  <  2h·tb/(t+h)
⟹ (t+h)²(b+h) < 4h·tb
⟹ (t+h)²·b   < 4h·tb          (b+h > b)
⟹ (t+h)²     < 4h·t           (b > 0 で割る)
⟹ t² − 2ht + h² < 0
⟹ (t−h)² < 0                  — 矛盾。∎
```

**注意.** 証明は実数上で完結し、原始性・クラスサイズ・整数性を一切
使わない。dmin-mnscan キットの b-formula（L5）の「分母 > 0 ⟺ Case A」
の記述と合わせ、admissible な (m,t,b) は Case A ちょうどに限る。

## 定理 2: K-DIV（全称・K3432 K-PARAM 予想の解決）

**設定.** q0 = 2h・原始類（gcd(kx, 2h) = 1）が形状 (−h,h,0)
（X = T, Dx = h, Dy = 0, z = −h, D = h）の三点点組を持つとする
（クラスサイズは 3 でもそれ以上でもよい）。K3422/K3423/K3432 L1–L2
（標準配置の完全性）により、点組は (t,b)（t = y2−y1 > h, b = y2+y1 > t,
t ≡ b mod 2）でパラメータ化され

```
A1 = tb + h²,  A2 = tb − h²,  A3 = A1 − 2h(y2+y3),  M = (t²+h²)(b²+h²)
```

master identity A1 − A3 = 2h(y2+y3)、master quadratic
2h·y3² + (2h·y2 − tb − h²)y3 + h·tb − y2(tb+h²) = 0、
disc = [(t+h)(b+h)]² − 8h²tb を満たす（いずれも K3432 で全称証明済み・
恒等式は機械検証済み）。

**主張.** このとき:

1. master quadratic の 2 根は y3± = (n − h(t+b))/(2h), (m − h(t+b))/(2h)
   と書け（T0 := tb+h²−h(t+b) = U − 2h(t+b), T0+s = 2n−2h(t+b),
   T0−s = 2m−2h(t+b) より）。後者は常に負: CASEB-EMPTY より
   m < 2h² かつ t ≥ h+1, b ≥ t+1 ≥ h+2 より h(t+b) ≥ h(2h+3) > 2h² > m。
   **よって非負の整数根は y3 = (n − h(t+b))/(2h) ただ一つ。**
2. **k := (y2+y3)/h は整数で k ≥ 2**。なぜなら A1 > A2 > A3
   （A3 < A2 ⟺ y2+y3 > h は y2 > t > h から）より x-スパン
   X = (A1−A3)/(2h) = y2+y3 であり、X = T（形状条件）で、X は原始類の
   点対の x-gap だから **EQ-GAP2-GEN（K3418・全称証明済み）により
   h | X**。y2 ≥ h+1, y3 ≥ 1 より k > 1。**k の幾何学的正体は
   k = X/h = T/h（スパンの h 単位）である。**
3. y3 = k·h − y2（2 の別表現）。
4. **n = 2h(y2+y3) = 2kh²**（1 の根公式から n = h(t+b) + 2h·y3 かつ
   t+b = 2y2）。よって mn = 2h²tb から **m·k = tb**、すなわち
   **m | tb で k = tb/m**（K-PARAM 予想の全称解決）。
5. **((k−1)t + kh)((k−1)b + kh) = k·h²·(2k²−2k+1)**
   （kscan 方程式の定理化）: m = tb/k を m+n = (t+h)(b+h) に代入して
   (k−1)tb + kh(t+b) = kh²(2k−1)（k 倍して整理）、両辺に (k−1) を
   掛けて k²h² を加えると左辺は ((k−1)t+kh)((k−1)b+kh) に等しく、
   右辺は kh²[(k−1)(2k−1) + k] = kh²(2k²−2k+1)。∎

**系 B2+B3-合同.** master identity の量 B2+B3 = 2h(y2+y3) は
2h² の倍数（B2+B3 ≡ 0 mod 2h²）。これが h | (y2+y3) の言い換えで、
x-gap 法則の直接の帰結として原始 (−h,h,0) 三点点組すべてに課される。

## 系: ROSTER-EXACT（K3432 名簿の完全名簿化）

K3432 の mscan は (a) CASEB-EMPTY により解はすべて m ∈ {1,…,2h²−1}、
(b) CASEA-WINDOW（K3432・全称証明済み）により各 m の admissible な t は
明示的有限窓、(c) b-formula により b は (m,t) から一意に決まり整数性を
検査、の 3 点から **候補 (t,b) の帯ごと完全列挙**である（出版時
BCAP = 0・全帯 skippedBig = 0・候補 95,821 件を verifyTB で完全検証）。
各 witness の形状・クラスサイズ 3・原始性・D 恒等式は K3432 で全件
検証済み（crosscheck 1831/1831 PASS・独立総当たり 189/189）。

よって: **h ∈ {4..120} の各帯において、kernel 側 k = 3 かつ D = h の
原始クラスは出版済み witness リストが過不足なく全て**である
（D = h ⟺ 形状 (−h,h,0) は Dx = h, Dy = 0, X = T, z = −h への一意性
（Dpred = 2h+z, Dpred = −z の場合分けで z = −h に確定）による）。
per-band 計数（h = 4..120 順）:

```
1,1,1,1,2,2,3,1,3,4,3,2,5,9,5,8,3,5,7,13,8 (h=4..24、合計 87 = K3424 訂正名簿),
4,3,5,5,9,1,8,15,10,11,2,7,8,8,7,8,6,11,17,17,5,20,22,11,15,10,5,6,23,7,6,
25,11,27,15,6,17,28,13,28,17,6,32,28,10,18,22,25,26,19,13,31,31,12,28,11,
14,23,24,17,8,21,11,38,28,8,29,34,16,45,22,21,26,33,12,26,29,17,33,38,12,
24,27,11,33,18,17,37,39,17,21,23,15,36,36,14 (h=25..120、合計 1744)
```

h ∈ {2,3} は mscan 候補 4・14 件が全件棄却で 0 個 — K3422
DMIN-DICHOTOMY の独立第二証明（全称・帰着経路が異なる）。

**数値訂正（K3432 prose に対する）**: K3432 item の K-PARAM エイリアスの
「M は 1.66e5 〜 約 3.5e29・k は 12 〜 64,628,677,593,684」は過少。
出版データ（JSON が権威）の実際の範囲は **M ∈ [166225, 5.03e37]・
k ∈ [12, 254,811,235,736,709]**（最大 witness は h=118・
(t,b) = (3285951, 2159413966173)・M = 50,349,362,748,952,274,791,773,017,908,154,716,225）。
本キットで K3432 item の該当行を機械抽出値に訂正済み。

## 検証（全て決定的・BigInt・乱数不使用）

1. **wit（1831 witness 全件・19 項目）**: 出版 (h,t,b) から (m,n,s,y3,k)
   を再計算し、disc 平方・MN 系・4h | T0+s・y3 ≥ 1・**T0−s < 0（負根）**・
   h | y2+y3・k ≥ 2・y3 = kh−y2・m | tb・k = tb/m = 出版値・n = 2kh²・
   Case A 不等式 m(t+h) < 2h²t（整数で正確）・master quadratic・
   master identity・円方程式（第 3 点）・M 再計算を全件検証。
   **1831/1831 PASS・0 fail**（kmin = 12・kmax = 254,811,235,736,709）。
2. **box（CASEB-EMPTY 直接検査）**: (h,t,b) を総当たりし disc が平方に
   なる MN 解を全て列挙し、Cases A/B/中間帯を正確な整数比較で分類。
   h ≤ 12・t ≤ 120・b ≤ 2000: 候補 1,318,283 中 **平方 disc 302 件が
   全て Case A**（違反 0）。h ≤ 20・t ≤ 200・b ≤ 5000: 候補 9,273,825 中
   **881 件全て Case A**（違反 0）。
3. **regress**: 出版 ksolve.js で mscan h = 4..12 を再実行し出版 JSON と
   hit 集合が完全一致（決定性の再確認・9/9 バンド）。
4. **gscanx（MN 帰着の独立完全性交差検査）**: 出版 ksolve.js の gscan
   （(t,b) 並列走査・MN 構造を一切仮定しない・verifyTB による完全
   検証）を h = 4..12・t,b ≤ 500 で実行し、mscan 名簿のボックス内
   制限と完全一致（8 witness・9/9 バンド・差 0）。MN 帰着がボックス内
   で候補を落としていないことの独立確認。
5. **決定性**: mncase.js の 2 回実行で byte-identical（wit/box とも）。

実行コマンド（要 K3432 キットの outputs と scripts/ksolve.js）:

```sh
node scripts/mncase.js wit  <mnscan-outputs-dir>            > outputs/wit-1831.json
node scripts/mncase.js box  12 120 2000                     > outputs/box-12-120-2000.json
node scripts/mncase.js box  20 200 5000                     > outputs/box-20-200-5000.json
node <mnscan>/scripts/ksolve.js mscan 4 12                  > /tmp/regress-mscan.json
node scripts/xcheck.js regress <mnscan>/outputs/mscan-4-60.json /tmp/regress-mscan.json > outputs/regress-mscan-4-12.json
for h in 4 5 6 7 8 9 10 11 12; do node <mnscan>/scripts/ksolve.js gscan $h 500 > /tmp/gscan-$h.json; done
node scripts/xcheck.js gscanx <mnscan>/outputs/mscan-4-60.json 500 /tmp/gscan-{4..12}.json > outputs/gscan-xcheck-4-12.json
```

## エピステミック区分

- CASEB-EMPTY・K-DIV は**全称定理**（手証明。仮定は K3418 EQ-GAP2-GEN・
  K3422/K3423/K3432 の標準配置帰着・master identity の各全称定理。
  恒等式・根公式は wit 検証で 1831/1831 機械確認）。クラスサイズ 3 は
  K-DIV に不要で、K-DIV は **(−h,h,0) 原始三点点組すべて**（任意の
  クラスサイズ ≥ 3）に適用できる。
- ROSTER-EXACT は**全称系**（完全列挙の根拠は上記 2 定理 + CASEA-WINDOW
  + 出版時の全 witness 完全検証）。計数の有限データは JSON 出力が権威。
- box 検査・gscanx は有限計算（独立確認）であって全称主張の根拠ではない。
- KERNEL-DMIN-EQ の全 h ≥ 4 全称構成は引き続き OPEN（本定理で探索空間
  の構造は明らかになったが、k は非有界であり、kscan 方程式
  V_k = kh²(2k²−2k+1) の因数分解解析による一般構成が次の自然な道）。
- k の観測下界は 12（k ≥ 2 のみ証明済み。下界 12 の証明は OPEN）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 未解決（次課題）

1. kscan 方程式の因数分解構造の理論化: V_k = kh²(2k²−2k+1) の因数対と
   (t,b) の対応。Family A（k = h+1）の帯被覆 {11,15,23,55,59,…} の
   特徴付け（N_h = h(h+1)(2h²+2h+1) の窓内因数の存在条件）。
2. KERNEL-DMIN-EQ の全 h ≥ 4 全称構成（k 多項式族の明示的構成）。
3. k ≥ 12 観測下界の証明（積分条件・原始性・クラスサイズ 3 のフィルタ
   が小 k を全て殺す機構の解明）。
4. (u,v) 座標での k=3 条件の特徴付け（K3423 からの継続課題）。K-DIV で
   k の幾何学的意味（k = X/h = T/h・y3 = kh − y2）が確定したので、
   第 3 点の y 座標が k と y2 で書けることが (u,v) 座標の解析の新しい
   入力になる。
