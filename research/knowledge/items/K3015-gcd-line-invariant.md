---
id: K3015
title: "**F_q 有理直線数も gcd(d,360) 型不変量**: 軌道 c の F_{2^d} 有理直線数は L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c) = c₁(target_d(c)) で、**gcd(d,360) のみに依存** (理由: 27 直線置換のサイクル長 ℓ はクラス位数 | 360 を割り、ℓ|d かつ ℓ|360 ⇒ ℓ|gcd(d,360))。**67 fields・2412 rows 全一致 (不一致 0)**、24 型の直線数ヒストグラムを確定 (g=1: {0:14,1:11,2:2,3:5,5:2,9:1,15:1}; g=2: {0:12,1:2,2:4,3:6,7:3,9:7,27:2}; g=360: {27:36}; …)。ヒストグラムの「27」の数は K3006 の n27 と全 24 型で一致。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "the number of F_q-rational lines depends only on gcd(d,360)"
- "line-count histogram by gcd type: g=1 {0:14,1:11,2:2,3:5,5:2,9:1,15:1}, g=2 {0:12,1:2,2:4,3:6,7:3,9:7,27:2}"
- "L_d(c) = sum_{l|d} l*c_l(c) = c_1(target_d(c)) is gcd-type invariant"
relations:
- type: extends
  target: K3006
  note: "n_blocks, n27, Aut に続く gcd 型不変量: 直線数ヒストグラム"
- type: extends
  target: K3003
  note: "gcd(d,360) 依存性: クラス写像だけでなく直線数 (fixed-line formula) も gcd 型のみ"
- type: related
  target: K3004
  note: "未出現 5 型 (d=72..360) の直線数も 67 field の検証に含まれる"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/gcd_line_invariants.py
  role: solver
  note: "L_d(c)=Σ_{ℓ|g} ℓ c_ℓ(c) (g=gcd(d,360), c_ℓ は base class の 27 直線サイクル型) を 24 型で計算し、全 field census の n_lines と照合; 24 型ヒストグラム"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_line_invariants.json
  role: data
  note: "n_fields_checked 67, n_rows_checked 2412, mismatches 0, line_count_histogram_by_gcd (24 型), checks 3 個 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/gcd_line_invariants.log
  role: log
  note: "実行ログ: 67 fields, 2412 rows, mismatches 0, 24 histograms, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "GCDLINE/* 2 ゲート"
---

## 設定

K3003: クラス写像 target_d(c) = class(g^d) は gcd(d,360) のみに依存。
K3006: n_blocks, n27 (=C1 ブロックサイズ), |Aut| も gcd 型不変量。

**直線数**: 27 直線への作用のサイクル型 c_ℓ(c) (F2 クラス c) から
F_{2^d} 有理直線数は `L_d(c) = Σ_{ℓ|d} ℓ·c_ℓ(c)` (= g^d の固定直線数 = c₁(target_d(c)))。

**理由**: サイクル長 ℓ は g の位数を割り、位数は 360 を割る。だから ℓ|360。
gcd(d,360)=g のとき、ℓ|d かつ ℓ|360 ⇔ ℓ|g。よって `L_d(c) = Σ_{ℓ|g} ℓ·c_ℓ(c)` は
g のみの関数。 **直線数は gcd 型不変量**。

## 結果 (gcd_line_invariants.py)

- **67 fields (62 tower + 5 missing)・2412 rows** で、gcd 公式の直線数が
  保存済み `n_lines` と**全一致 (不一致 0)**。
- 24 型の直線数ヒストグラム (36 軌道にわたる分布) を確定。例:
  - g=1: {0:14, 1:11, 2:2, 3:5, 5:2, 9:1, 15:1}
  - g=2: {0:12, 1:2, 2:4, 3:6, 7:3, 9:7, 27:2}
  - g=3: {0:4, 1:9, 2:2, 3:11, 5:2, 7:2, 15:4, 27:2}
  - g=4: {0:12, 2:4, 3:6, 9:9, 27:5}
  - g=6: {0:2, 2:4, 3:10, 7:5, 27:15}
  - g=8: {0:12, 2:4, 9:9, 27:11}
  - g=9: {0:2, 1:9, 2:2, 3:11, 5:2, 7:2, 15:4, 27:4}
  - g=60: {0:2, 3:6, 27:28}; g=72: {2:4, 27:32}; g=360: {27:36}
  - 全 24 型は `output/gcd_line_invariants.json` の `line_count_histogram_by_gcd`。
- ヒストグラムの「27」の個数 (全 27 直線有理な軌道数) は K3006 の n27 と
  **全 24 型で一致** (チェック済み)。
- 注: 点カウント #X = q²+1+q·t は q=2^d に依存するので gcd 型不変量ではない
  (t は gcd 型不変量)。直線数は d の約数構造に依存しうるが、サイクル長が 360 を
  割るため gcd 型に落ちる。

## 検証

- ゲート `GCDLINE/*` 2 個、テスト GcdLineInvariantsTests 2 個; checks 3 個 all True。
- lead 計算 (subagent なし)。

## 限界

- 直線は 27 直線 (F2 クラスから来るもの) のみ; 他の直線 (F_q 上で新たに現れる直線) は
  ない (全 27 直線は F2 上で定義済みの class の cycle type で追跡)。
- ヒストグラムは 36 軌道の分布 (どの軌道が何本かは行データ参照)。


## 追記 (round 67, K3016): 一般原理

- 直線数はクラス関数 cycle_type_27 の固定点公式の一例。任意の W(E6) クラス関数が
  gcd 型不変量 (K3016; trace 分布表付き)。
