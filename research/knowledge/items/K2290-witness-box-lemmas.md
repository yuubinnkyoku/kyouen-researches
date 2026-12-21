---
id: K2290
title: "s0モーメント曲線3列証人の箱補題（和保存関係・incのm²消滅・c≤20箱境界・妥当性のm非依存性の4補題を全称証明——K2288 §3e 全クラスcensusの「箱の完全性」部分をcomputedからprovedへ昇格）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, exchange-graph, omega-algebra]
aliases: [witness-box-lemmas, column-witness-box, census-box-completeness]
relations:
  - type: related
    target: K2288
    note: "§3e 全7クラスcensus（S20 = inc形式≤20mの有効3列証人の全体）のうち箱の完全性を本補題が証明で埋める。残るcomputed成分は206パターンのラベリング（§3c）と有限列挙照合そのもの"
  - type: related
    target: K2287
    note: "3列フレーム（L: a→−f 傾き0・H: m−b→m 傾き1・R: 4m−e→4m+g 傾き4）はΩ代数の状態レベル明示化"
  - type: related
    target: K2289
    note: "補題3のc≤20と偶数性補題（c全偶数）は整合。H+L+L+Rクラスはc≥10も強制"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/scripts/q20_census.py
    role: verifier
    note: "全7クラスの箱列挙+c≤20フィルタ+妥当性検証（m=1000）+206ラベル完全照合（CENSUS OK bad=0・3回実行byte-identical）。列挙箱は本補題のtight箱を含む"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/scripts/q20_beyond.py
    role: verifier
    note: "4石H+L+L+R単ークラスcensus（B1箱被覆assert・17証人全安定・beyond-J/NはP041/P106の2つちょうど）"
  - path: research/experiments/parabola-ddim-moment-curve-s0-theorem-q20-2035z-20261213/output/q20-census-run1.log
    role: experiment-output
    note: "検証ログ（run1 == run2 == run3・CENSUS OK bad=0）"
---

# 3列証人の箱補題（Witness-Box Lemmas）

## 1. 対象と主張

s0放物線モーメント曲線・d=2m・W=[0..m−1]∪[m+1..4m]（相対座標・
ホール m）。**3列ムーブフレームワーク**（K2287 Ω代数の状態レベル
明示化）:

- 列 L: 石 a（傾き0）を除去し −f（傾き0）を添加（a ∈ [0..m−1], f ≥ 1）
- 列 H: 石 m−b（傾き1）を除去し m（傾き1）を添加（b ≠ 0, −3m ≤ b ≤ m）
- 列 R: 石 4m−e（傾き4）を除去し 4m+g（傾き4）を添加（0 ≤ e ≤ 3m−1, g ≥ 1）

**k石証人** = 各列 i ∈ {L, H, R} に属する除去・添加対の非交和で
構成される多重交換で、状態として有効（除去石は W 内で互いに非重複・
添加石は W 外で互いに非重複・和保存）なもの。inc = Σ(添加石²) −
Σ(除去石²)。

**補題1（和保存関係・全称）**: 有効証人はそのクラス構成に応じて
次の関係式を強制する:

| クラス | 関係式 |
|---|---|
| H+L | b = a+f |
| H+R | g = −b−e（b ≤ −1 を強制） |
| L+R | g = a+f−e |
| H+L+R (Ω) | g = a+f−b−e |
| H+L+L | b = a₁+a₂+f₁+f₂ |
| H+L+L+R | b = a₁+a₂+f₁+f₂−e−g |
| H+L+L+L | b = a₁+a₂+a₃+f₁+f₂+f₃ |

**補題2（incのアフィン性・全称）**: 証人の inc は m のアフィン形式
c·m+d であり、m²項は消える。c = 2(Σαβ添加 − Σαβ除去)・
d = Σβ²添加 − Σβ²除去（石 = αm+β 表記）。

**補題3（箱境界・全称）**: 値形式 c·m+d が「すべての十分大きな m で
cap = 20m 以下」（⟺ c < 20 or (c=20, d ≤ 0)）なら c ≤ 20 であり、
補題1と合わせて各クラスのパラメータは次の明示的tight箱に収まる:

| クラス | c の式 | tight箱 |
|---|---|---|
| H+L | 2b | b ∈ [1..10]（→ a ≤ 9, f ≤ 10） |
| H+R | −6b | b ∈ {−1,−2,−3}, e ≤ −b−1 |
| L+R | 8(a+f) | a+f ≤ 2 |
| H+L+R | 2(4g+4e+b) | b ∈ [−2..6], e+g ≤ 2, a+f ≤ 7 |
| H+L+L | 2b | a₁+a₂+f₁+f₂ ≤ 10 |
| H+L+L+R | 2Σ+6(e+g) | Σ+3(e+g) ≤ 10（→ Σ ≤ 7, e+g ≤ 2） |
| H+L+L+L | 2b | Σa+Σf ≤ 10 |

**補題4（妥当性のm非依存性・全称）**: tight箱内のパラメータ
（全て |·| ≤ 10）について、証人としての有効性はすべての m ≥ 26 で
同値（m の値に依らない）。

## 2. 証明

**補題1**: 和保存 Σ(除去) = Σ(添加) を m 係数と定数項に分けて展開
する。例（H+L+L+R）: 除去 {a₁, a₂, m−b, 4m−e}・添加 {−f₁, −f₂,
m, 4m+g} から a₁+a₂−b−e = −f₁−f₂+g、すなわち
b = a₁+a₂+f₁+f₂−e−g。他のクラスも同一の機械的展開（H+R では
g = −b−e と g ≥ 1 から b ≤ −1）。∎

**補題2**: 各列は傾きを保存する（L: 0→0・H: 1→1・R: 4→4）ので、
除去・添加の傾き多重集合が一致し、Σα²も一致する。よって
inc = Σ(αm+β)² の m²項 = Σα²添加 − Σα²除去 = 0。残る m 係数は
2Σαβ差、定数項はΣβ²差。∎

**補題3**: c·m+d ≤ 20m が非有界個の m で成立するには c ≤ 20
（c > 20 なら m > d/(c−20) で超過）。c = 20 なら d ≤ 0。逆に
c < 20 なら十分大きな m で常に cap 以下。以下、補題1で関係式を
代入して c を独立パラメータで書く:

- H+L: c = 2b、b = a+f ≥ 1 → b ≤ 10。
- H+R: c = 2b+8(e+g) = 2b+8(−b) = −6b（g = −b−e）→ −6b ≤ 20
  → b ≥ −10/3 → b ∈ {−1,−2,−3}（補題1で b ≤ −1）。g ≥ 1 から
  e ≤ −b−1 ≤ 2。
- L+R: c = 8(e+g) = 8(a+f)（g = a+f−e）→ a+f ≤ 2。
- H+L+R: c = 2(4g+4e+b) ≤ 20 → 4(e+g) ≤ 10−b。g ≥ 1, e ≥ 0 から
  b ≤ 6。b ≤ −3 とすると e+g ≤ (10−b)/4 ≤ 13/4 → e+g ≤ 3 で
  a+f = b+e+g ≤ 0、f ≥ 1 に矛盾 → b ≥ −2。a+f = b+e+g で、
  b = 6 のとき e+g = 1、b ≤ 5 でも 4(e+g) ≤ 10−b ≤ 15 から
  a+f ≤ b+3 ≤ 8…厳密には a+f = b+e+g ≤ b+(10−b)/4 = (3b+10)/4 は
  b について増加なので b = 6 で最大値 7。
- H+L+L / H+L+L+L: c = 2b、b = Σ ≥ 2（各 f ≥ 1）→ Σ ≤ 10。
- H+L+L+R: c = 2b+8(e+g)、b = Σ−e−g → c = 2Σ+6(e+g) ≤ 20 →
  Σ+3(e+g) ≤ 10。Σ ≥ 2 から e+g ≤ 2、e+g ≥ 1 から Σ ≤ 7。∎

**補題4**: 有効性条件を個別に m 非依存性について検査する
（|param| ≤ 10、m ≥ 26）:

1. 除去石の非重複: a_i ≠ a_j・f_i ≠ f_j はパラメータのみ。
   a_i ≠ m−b ⟺ m ≠ a_i+b（|a_i+b| ≤ 20 < 26 ≤ m）。
   m−b ≠ 4m−e ⟺ 3m ≠ b−e（|b−e| ≤ 13 < 78 ≤ 3m）。
   a_i ≠ 4m−e（m ≥ 26 > 10 ≥ a_i）。
2. 除去石 ∈ W: a_i ∈ [0..m−1]（a_i ≤ 9 < m）。m−b ∈ W ⟺
   b ≠ 0 かつ −3m ≤ b ≤ m（|b| ≤ 10）。4m−e ∈ W ⟺
   0 ≤ e ≤ 3m−1（e ≤ 2）。
3. 添加石 ∉ W: −f < 0、m はホール、4m+g > 4m（g ≥ 1）。
   添加石の非重複: −f_i ≠ −f_j、−f ≠ m・4m+g（自明）。
4. 和保存は補題1の関係式と同値（証明の向きも同じ展開）。

全条件が m ≥ 26 の下でパラメータのみで決まる。∎

## 3. 帰結とエピステミック状態

- **補題1〜4は proved（全称・cap 20m・3列フレーム）**。証明は
  上記の初等代数のみで、機械検証に依存しない。
- K2288 §3e の全7クラスcensus「S20 = {inc形式 ≤ 20m の有効3列証人
  の全体}」について、**箱の完全性（列挙が取りこぼしません）は
  本補題により proved**。残る computed 成分は (a) 206パターンの
  ラベリング（K2288 §3c・パターンごとの全割当列挙+5点アフィン
  照合）と (b) 箱内有限列挙とラベルとの照合そのもの。
- q20_census.py / q20_beyond.py の列挙箱は本補題のtight箱を
  含む（包含は inspection で明らか。スクリプトは c ≤ 20
  フィルタと m=1000 での妥当性検証で枝刈り）。
- c の偶数性（K2289）と補題3は整合（c ≤ 20 かつ偶数）。なお
  H+L+L+R クラスは c = 2Σ+6(e+g) ≥ 10 も強制する。
