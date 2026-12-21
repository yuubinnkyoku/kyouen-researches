# 倍加二分法（奇数側）の全称証明 — doubling-dichotomy-proof-0530z-20261217

## 概要

本kitは **すべての奇数 q0 ≥ 3 に対して first(2q0) ≤ first(q0) − 1**
（したがって first(2q0) < first(q0)）であることの全称証明と、その機械検証を
収録する。q0 = 1 は出版値 first(2) = 4 < 5 = first(1) で別途成立するので、
**すべての奇数 q0 ≥ 1 で倍加二分法が成立する**。

これは K2557 が有限認証値 50/50 で観測し「全称形は予想」として残した
奇数側倍加二分法予想の解決である。また K2561 次課題3の
「M→2M で類は 2 類に分裂し選択亜類の縮みが鍵」という記述を
**像は常に単一の原始類に入る（選択は不要）**という形に精密化する。

証明は K2554 の同一性定理 first(q0) = ncut*(q0)（全称・初等証明済み）を
前提とし、それ以外はすべて本kitで完結する。補題 L1〜L4 は手証明し、
その主張を有限範囲で機械検証した（L4 は広域走査 125,888 類 + 49 witness の全類 444 個・0 違反）。

## 記号と設定

- 標準 n×n 整数格子盤。円は格子点を通るものに限る。
- 類（class）: M の表現 z = (x,y)（x²+y² = M）を剰余類 ρ mod q0 ごとに
  分割したもの。中心 w0/q0（w0 ≡ −ρ mod q0・gcd(w0x, w0y, q0) = 1）、
  点 P = (z + w0)/q0。**類 = 円 ∩ Z²**（P が格子点なら z = q0P − w0 ≡ −w0
  mod q0 は自動的に固定されるため）。
- ncut5(S): 5 点部分集合の min(max(W, H)) + 1（W, H は bbox 幅・高さ）。
- first(q0): 分母ちょうど q0 の円が 5 点を初めて含む最小の n。
- ndiag(Q) := max(range_Q(x−y), range_Q(x+y))、
  ndiagMin(S) := min over 5-subsets of ndiag(Q)。
- S(x, y) := ((x−y)/2, (x+y)/2)（45° 回転・1/√2 縮小相似）。

## 主定理

> **定理（奇数側倍加二分法）**: すべての奇数 q0 ≥ 3 に対し
> first(2q0) ≤ first(q0) − 1 < first(q0)。

証明の鎖:

1. **TWO（最適 witness は奇数 M）**: ncut5min(M) = first(q0) を達成する
   任意の M が偶数のとき、v2(M) = s ≥ 1 とする。
   - s = 2k: M = 2^{2k} M'' で表現は z = 2^k z''。類 C は
     C = 2^k C'' + t（C'' は奇数 M'' の原始類・アフィン全単射）。
     ncut5(C) ≥ 2^k (ncut5(C'') − 1) + 1 > ncut5(C'') なので C は最適でない。
   - s = 2k+1: M = 2M'（M' 奇数）で、|z|² = 2M' ⟹ z の両座標は奇数で
     **z = (1+i)w と一意に書ける**（w = z/(1+i) ∈ Z²・全単射 reps(2M') ↔
     reps(M')）。q0 奇数なので (1+i) は mod q0 可逆で、w は単一の剰余類
     σ = (1+i)^{-1}ρ を走る。よって C = (1+i)C₁ + t と
     C₁（奇数 M' の原始類・|C₁| = |C|）のアフィン全単射が成立。
     この写像の下で x = x₁−y₁+t_x, y = x₁+y₁+t_y なので
     ncut5(C) = ndiagMin(C₁) + 1 であり、任意の 5 点部分集合で
     max(range x₁, range y₁) ≤ ndiag/2 から
     ncut5(C₁) ≤ ndiagMin(C₁)/2 + 1 = (ncut5(C)+1)/2 ≤ ncut5(C)。
     K2554 同一性定理より first(q0) = ncut*(q0) ≤ ncut5(C₁) ≤ first(q0)
     なので ncut5(C₁) = first(q0)、すなわち **奇数 M' の類 C₁ も最適**。
   以上より最適類は奇数 M を持つとしてよい（WLOG）。以後 M は奇数、
   C を ncut5(C) = first(q0) =: n の最適類とする（|C| ≥ 5）。

2. **L1（一様パリティ）**: M 奇数 ⟹ z の両座標は逆偶奇（x² + y² ≡ 1
   mod 2 ⟹ x + y 奇）。P = (z + w0)/q0 で q0 奇数 ⟹ P の座標も逆偶奇。
   さらに x(P) + y(P) ≡ 1 + x(w0) + y(w0) (mod 2) は全点共通なので、
   類 C の点はすべて E = {x ≡ y mod 2} に入るか、すべて O = {x ≢ y} に
   入る。E ⟺ x(w0) + y(w0) が奇。**系: 類の点の u = x−y, v = x+y は
   すべて同じパリティを持つため range_u, range_v は常に偶数。**

3. **L2（倍加写像・像は単一原始類）**: D の候補を
   w0'' = (w0x − w0y, w0x + w0y)（C ⊂ E のとき）、
   w0'' = (w0x − w0y − q0, w0x + w0y − q0)（C ⊂ O のとき）とする。
   - 剰余類 ρ mod q0 に属する表現 z はすべて逆偶奇なので、
     (1+i)z mod 2q0 の剰余類は単一の偶数剰余類に落ちる
     （2 類への「分裂」は起きない。K2561 次課題3の記述の修正点）。
   - gcd(w0''x, w0''y, 2q0) = 1（原始性）と
     (2M − |w0''|²) ≡ 0 mod 2q0（整合性）は初等的に確認できる。
   - 点ごとの公式: P ∈ C に対し
     D = S(C)（C ⊂ E）または D = S(C) − (1/2,1/2)（C ⊂ O）。
     すなわち **倍加類は元の類の 45° 回転 1/√2 相似像そのものである**。
     |D| = |C| ≥ 5・D は分母ちょうど 2q0（≥ 6）の原始類。
   - 機械検証: 2q0·P − w0'' の全走査（円の bbox 直接走査）で D を
     独立に構成し、公式と点集合が一致することを全対象類で確認。

4. **L3（スパン等式）**: ncut5(D) = ndiagMin(C)/2 + 1。
   S は相似（range(x−y)/2 が D の W、range(x+y)/2 が D の H）なので
   ncut5(S(Q)) = ndiag(Q)/2 + 1 が各 5 点部分集合で成り立ち、最小化で
   等式が従う。O のときの (1/2,1/2) 平行移動は range を保存。

5. **L4（厳密対角束縛）**: 任意の原始類（M 奇・q0 奇 ≥ 3・|C| ≥ 5）で
   **ndiagMin(C) ≤ 2·ncut5(C) − 4**。証明は下節。

6. **結合**: n = ncut5(C) = first(q0) に対し
   first(2q0) = ncut*(2q0) ≤ ncut5(D) = ndiagMin(C)/2 + 1
   ≤ (2n − 4)/2 + 1 = n − 1 < n = first(q0)。∎

## L4 の証明

n := ncut5(C)、span 最適な 5 点部分集合 Q*（max(W, H) = n − 1）を取る。
座標交換 (x,y) ↦ (y,x)（span・ndiag・類構造を保存）で W = n−1 としてよい。
ndiag(Q*) ≤ W + H かつ range_u, range_v は偶数（L1）なので:

- **場合1: H ≤ n−3** — ndiag(Q*) ≤ W + H ≤ 2n−4。完了。
- **場合2: H = n−2** — W + H = 2n−3 が奇数なので ndiag(Q*) ≤ 2n−4。完了。
- **場合3: H = n−1（正方形 bbox・m := n−1）** — ndiag(Q*) は偶数で
  ≤ 2n−2 なので、悪いのは ndiag(Q*) = 2n−2 のみ。このとき
  range_v = 2n−2 または range_u = 2n−2 が飽和する。両方の飽和は
  4 コーナー ∈ Q* ⟹ 円中心 = bbox 中心 ⟹ 分母 ≤ 2 ⟹ q0 ≤ 2 で排除済み。
  y ↦ −y の対称性（類を類に写す）で range_v 飽和、すなわち
  **SW, NE ∈ Q*** としてよい。

  **場合3の排除（ここが本証明の核）**: 円中心は SW-NE の垂直二等分線
  x + y = c（c = x0 + y0 + m）上にある。鏡映 ρ(x,y) = (c−y, c−x) は
  格子の対合で、軸が中心を通るため円を保ち ρ(C) = C。
  ρ は u = x−y を保存し v = x+y を c について反転する。
  さらに v(SW) ≡ v(NE) (mod 2)（L1）から **m は偶数**。

  固定点: ρ の固定直線は x + y = c。円とこの直線の交点を P± とすると
  P+ + P− = 2·中心。両方が格子点なら 2w0/q0 ∈ Z² ⟹ q0 | 2w0 ⟹
  q0 ≤ 2（q0 奇・原始）で矛盾。よって **C の固定点は高々 1 点**。

  円と bbox 境界の交点: 左辺 x = x0 上は SW ともう 1 点
  (x0, y0 + 2m − τ)（τ := 2·(中心の x 座標 − x0)）。これが格子点なら
  τ ∈ Z ⟹ 中心は整数か半整数 ⟹ q0 ≤ 2 で矛盾。他の 3 辺も同様。
  よって **C ∩ ∂bbox = {SW, NE}** であり、
  C ∩ bbox = {SW, NE} ∪ INT（INT は厳密内部の格子点）。

  span 最適性から、どの (m−1)×(m−1) 窓にも C の点は 4 個以下。
  右上窓 [x0+1, x0+m]×[y0+1, y0+m] は NE と INT 全部を含むので
  1 + |INT| ≤ 4。一方 Q* = {SW, NE} ∪（INT から 3 点）なので
  |INT| ≥ 3。よって **|INT| = 3**。

  ρ は bbox を保存し内部を内部に写すので ρ(INT) = INT。
  3 点集合上の対合は不動点を持つため、**固定点 p\* ∈ INT が存在**し、
  p\* は固定直線上（v(p\*) = c、 shifted 座標で v = m）。
  p\* は bbox 中心 G ではない（G は円上にない: |G − 中心|² = (m−τ)²/2
  ≠ r²）。よって u_p := u(p\*) = 2px − m ≠ 0。

  (u, v) 座標で円は u² + v² = 2(τ−m)u + 2mv（中心 (τ−m, m)・半径²
  (τ−m)² + m²）。p\* = (u_p, m) を代入して
  **τ − m = (u_p² − m²)/(2u_p) ∈ Q**。τ = A/B（既約）と書く。

  - A が奇数: 中心の分母は q0 = 2B（偶数）⟹ q0 奇数の仮定に矛盾。
  - A が偶数: B は奇数で、q0 = B。M = q0²r² = B²(τ²/2 − mτ + m²)
    = A²/2 − mAB + m²B² = 2A'² − 2mA'B + m²B²（A = 2A'）。
    m 偶数から m²B² ≡ 0 (mod 4)、2A'² − 2mA'B ≡ 2A'² (mod 4) なので
    **M は偶数** ⟹ M 奇数の仮定に矛盾。

  両ケースとも矛盾するため、**場合3で ndiag(Q*) = 2n−2 は不可能**。
  ndiag(Q*) ≤ 2n−4 が従い、L4 が証明される。∎

### L4 証明の実験的裏付け

- 広域走査 125,888 類（奇数 q0 = 3..33 × 奇数 M ≤ 10⁶）と
  49 witness の全類 444 個（q0 = 3..99）で
  ndiagMin ≤ 2·ncut5 − 4 を直接検証: **違反 0**（最小 slack は 4、
  つまり実データでは ndiagMin ≤ 2n−8 が普遍的に成り立っている）。
- 場合3飽和の「困難ケース」（span 最適部分集合が正方形 bbox +
  対角コーナー対を持つ）の実現は **86,880 個の正方形 span 最適部分集合
  中 0 件**。
- 円幾何の直接全列挙（(0,0), (m,m) を通る円・m 偶数 4..40・有理中心
  分母 ≤ 48・1,916 円）では、L4 違反 22 件と困難ケース実現 234 件が
  すべて観測されたが、**すべて中心分母 ≤ 2（q0 ∈ {1,2}）で、
  かつ M は偶数**。これは上の証明の排除範囲（A 奇数 ⟹ q0 偶数・
  A 偶数 ⟹ M 偶数）と完全に一致する。

## 機械検証の構成

| 検証 | 内容 | 結果 |
|---|---|---|
| verify_doubling.js (Node) | 49 witness（奇数 q0=3..99）の全類で L1/L2/L3/L4 と ncut5(D) ≤ first−1・ncut5(D) ≥ first(2q0)（2q0 ≤ 100）を検証 + 小規模全列挙（奇数 q0 3..25 × 奇数 M 5..20000・1,124 類） | 全合格 |
| verify_doubling.py (Python・独立実装) | 類構築を「中心全走査 + bbox 直走査」で行う別アルゴリズム + itertools.combinations による ncut5/ndiag。q0 = 3..31 奇数 + {81, 91, 99} の witness 交叉照合 + 小規模全列挙 340 類 | 全合格・Node と数値一致 |
| mutations.js | 4 変異（パリティ分岐反転・(1/2,1/2) シフト除去・L3 の +1 除去・w0'' 成分交換）| 4/4 KILL（baseline 完全合格）|
| probe_l4.js | L4 slack 分布（1,516 類）| 最小 slack 4・違反 0 |
| probe_hardcase.js | 125,888 類で困難ケース探索 | 0 件 |
| probe_critical.js / probe_critical2.js | 円幾何直接全列挙（L4 違反・困難ケースの分母別集計）| q0 ≥ 3 で 0 件 |
| 決定性 | verify_doubling.js 3 回実行 | byte-identical |

## エピステミック状態

- 定理（奇数側倍加二分法）は**全称・初等証明**（K2554 同一性定理に依存）。
  機械検証はあくまで有限の整合確認で、定理の成立は証明に依る。
- L1〜L4 は手証明済み。L2 の「像は単一原始類」は K2561 の
  「2 類分裂・選択亜類」記述の修正（erratum 的追記を K2561 に行う）。
- 偶数側（first(2q0) > first(q0) for even q0）は本証明の対象外。
  下界 first(2q0) ≥ first(q0) に相当する構成が必要で未解決。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## 再現手順

```sh
node scripts/verify_doubling.js    # outputs/outputs-verify.json, outputs-summary.json
python3 scripts/verify_doubling.py # outputs/outputs-python.json（要 outputs/outputs-verify.json）
node scripts/mutations.js          # outputs/outputs-mutations.json
node scripts/probe_l4.js            # outputs/outputs-l4probe.json
node scripts/probe_critical.js     # 広域 L4（125,888 類）+ 円幾何 → stdout
node scripts/probe_critical2.js    # 円幾何直接全列挙 → stdout
node scripts/probe_hardcase.js     # 広域困難ケース探索（約 2 分）→ stdout
```

スクリプトは kit 内の相対パス（`../data/`・`../outputs/`）で入出力を解決する。
kit ルートから上記のコマンドでそのまま再現できる（probe 系の stdout は
outputs/outputs-critical.txt・outputs-critical2.txt・outputs-hardcase.txt
として保存済み）。

data/ 以下の first 表・witness 表は先行セッション（0130z・0230z・
0315z・0430z kit）由来の成果物で、本 kit の検証器入力として
使用するもの（一部は q0=1..100 のマージ表・witness 表への
正規化済み）。本 kit の自己完結性のために同梱する。

## ファイル

- `scripts/verify_doubling.js` — 主検証器（Node）
- `scripts/verify_doubling.py` — 独立検証器（Python・別アルゴリズム）
- `scripts/mutations.js` — 変異テスト
- `scripts/probe_l4.js` — L4 slack 分布
- `scripts/probe_hardcase.js` — 広域 L4・困難ケース探索
- `scripts/probe_critical.js`, `scripts/probe_critical2.js` — 円幾何直接全列挙
- `outputs/outputs-verify.json` — 主検証結果（49 witness・1,124 類）
- `outputs/outputs-python.json` — 独立検証結果
- `outputs/outputs-mutations.json` — 変異テスト結果
- `outputs/outputs-l4probe.json` — L4 slack 分布
- `outputs/outputs-critical.txt` — 広域 L4（job1: 125,888 類・違反 0）+ 円幾何（job2）の stdout
- `outputs/outputs-critical2.txt` — 円幾何直接全列挙（1,916 円・分母別集計）の stdout
- `outputs/outputs-hardcase.txt` — 広域困難ケース探索（86,880 中 0 件）の stdout
- `outputs/outputs-l4probe.txt` — probe_l4.js の stdout
- `outputs/outputs-summary.json` — 主検証サマリ
- `data/*.json` — first 表・witness 表（先行 kit 由来）
- `MANIFEST-sha256` — 全ファイルの SHA-256