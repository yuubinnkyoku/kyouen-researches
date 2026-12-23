---
id: K3004
title: "gcd(d,360) 型の完成: d=1..64 に現れない 5 型 (gcd=72,90,120,180,360; 代表 d=72,90,120,180,360) の底変換 census。d=72 → **2 類** (C1:32, C15:4) ・closure 19 → 2 ≤ N ≤ 19; d=90 → **4 類** (C1:21, C2:5, C3:4, C4:6) ・closure 20 → 4 ≤ N ≤ 20; d=120 → **2 類** (C1:34, C11:2) ・closure 18 → 2 ≤ N ≤ 18; d=180 → **2 類** (C1:30, C3:6) ・closure 18 → 2 ≤ N ≤ 18; d=360 → **1 類 (C1:36, g³⁶⁰=1 で全体が 1 Frobenius 類)** ・closure 18 → 1 ≤ N ≤ 18。これで **24 個の gcd 型すべてが実現**。"
kind: computation
status: computed
topics: [geometry]
aliases:
- "five missing gcd(d,360) types completed: d=72,90,120,180,360"
- "all 24 gcd(d,360) Frobenius-partition types realised; d=360 gives the single C1:36 class"
- "d=72: 2 classes; d=90: 4 classes; d=120: 2 classes; d=180: 2 classes; d=360: 1 class"
relations:
- type: extends
  target: K3003
  note: "gcd(d,360) 型 24 種のうち d=1..64 に未出現の 5 型 (gcd=72,90,120,180,360) を代表 d で計算し、24 型すべてを実現"
- type: related
  target: K2977
  note: "64 体タワー (d=1..64) の外側の 5 体。tower_summary には入れず別 JSON に記録"
- type: extends
  target: K2950
  note: "36 の F2 類の base change: d=72,90,120,180,360 の点・直線・27 直線軌道"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_missing_types_census.py
  role: solver
  note: "d=72,90,120,180,360 の cls (M[d mod order]), t, #X=q^2+1+q*t, 直線 sum_{l|d} l c_l, 27 直線軌道, 部分体 closure union, bounds"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_missing_types.json
  role: data
  note: "fields 5 (degree, gcd_360, q, classes, rows, point/line histograms, t_values, n_27_line_orbits, closure, bounds), checks 6 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_missing_types_census.log
  role: log
  note: "実行ログ: 5 体の classes/t/n27/closure/bounds と checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDTYPES/* 2 ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_gcd_missing_types.json
  role: verifier
  note: "subagent verifymissingtypes の独立検証: 5 fields 全一致, W(E6) 再列挙, closure subfield 妥当性, 24 型完全性"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_gcd_missing_types.py
  role: verifier
  note: "subagent の独立検証スクリプト (W(E6) 実冪, class maps, counts, closure union, completeness)"
---

## 設定

K3003: Frobenius クラス写像 (class(g^d))・分割は gcd(d, 360) のみで決まり、360 の 24 約数 →
24 型。d=1..64 では 19 型しか現れない。残る **5 型** gcd = 72, 90, 120, 180, 360 の代表 d で
base-change census を行った。

- class map = `M[d mod order(c)]` (M[k]=class(g^k), k=0..11; K3003 の計算と同じ)。
- `#X(F_{2^d}) = q²+1+q·t` (q=2^d)。
- `#F_{2^d}-直線 = Σ_{l|d} l·c_l`。
- 27 直線軌道 = 行き先が C1 の rep。
- closure = 「d' | d, d' < d の部分体で closure データがあるもの」の同型 closure の和
  (d'=2: F4 同型, 3: F8 tangent, 4: F16 同型, 5: F32 同型, その他は各 base-change JSON の
  isomorphism_closure; d'=72,90,120,180 は本計算のものを逐次使用)。
- bounds = [Frobenius 類数, closure 成分数]。

## 結果

| d | gcd | Frob 類 | クラスサイズ | t 値 | 27直線軌道 | closure | bounds |
|---|-----|---------|--------------|------|-----------|---------|--------|
| 72 | 72 | 2 | C1:32, C15:4 | 2,7 | 32 | 19 | 2..19 |
| 90 | 90 | 4 | C1:21, C2:5, C3:4, C4:6 | −1,3,7 | 21 | 20 | 4..20 |
| 120 | 120 | 2 | C1:34, C11:2 | −2,7 | 34 | 18 | 2..18 |
| 180 | 180 | 2 | C1:30, C3:6 | −1,7 | 30 | 18 | 2..18 |
| 360 | 360 | 1 | C1:36 | 7 | 36 | 18 | 1..18 |

- d=360: g³⁶⁰=1 (クラス位数の lcm) なので写像は恒等的に C1 → **1 Frobenius 類 (36 すべて C1)**、
  点 #X = q²+1+7q、直線 27 本すべて F_q 有理 (36 軌道)。
- closure: 72→19, 90→20, 120→18, 180→18, 360→18。
  部分体 closure の和; 各成分は 1 つの行き先クラスに属することを確認。
- **gcd 型の完全性**: {gcd(d,360): d=1..64} ∪ {72,90,120,180,360} = 360 の全 24 約数。
  24 型すべてが実現された。

## 検証

- ゲート `GCDTYPES/*` 2 個、テスト GcdMissingTypesTests 2 個; checks 6 個 all True。
- 独立検証 (subagent verifymissingtypes; verify_gcd_missing_types.json): **5 fields 全一致, verdict agree**,
  不一致なし。W(E6) の実べき乗で class map (k=0..11 のルール) を再確認、5 体の class map・
  サイズ・t・ヒスト・n27・closure union・bounds を独立再計算、closure ソースが全て
  真の部分体分割であること、24 型完全性を確認。

## 限界

- 各 d の closure は部分体 closure の union で、F512 等 iso データ未計算の部分体は含まない
  → upper は非タイトの可能性 (特に d=90 の 20、d=120/180/360 の 18)。
- 点カウントは公式のみ (q=2^360 など直接列挙は不可)。
- d=360 は 24 型のうち最も粗い型 (1 分割)。他の 5 体は d=1..64 のタワー JSON とは別ファイル。
