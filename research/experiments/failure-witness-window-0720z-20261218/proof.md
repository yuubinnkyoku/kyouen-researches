# witness-window 定理 — 手証明

高速レーン 0720z（2026-12-18）。対象は strict-two off-by-one ライン（K2572/K2573）の
failure 構造。本文書は **witness-window 定理**（failure の完全特徴付け・全称・初等）
とその系の証明を記す。機械検証は `scripts/witness_window.js`（全数直接照合）と
`python_crosscheck.py`（独立実装）による。

## 0. 記号と設定

有限点集合 X ⊂ ℝ²、|X| ≥ 5 を任意にとる（円上であることは本節では不要。
系でだけ使う）。5点部分集合 Q ⊂ X に対し:

- range_x(Q) = max x − min x、range_y(Q) 同様
- span(Q) = max(range_x(Q), range_y(Q))
- u = x − y、v = x + y として span_rot(Q) = max(range_u(Q), range_v(Q))
- **W(X) = min_{|Q|=5} span(Q)**、**D(X) = min_{|Q|=5} span_rot(Q)**
- **failure**: W(X) = D(X)（ncut5 = W+1 と ndiagMin = D を使った published 定式化
  では ncut5 = ndiagMin + 1 と同値）

## 1. 補題 1（点ごと不等式）

任意の Q に対し range_x(Q) ≤ (range_u(Q) + range_v(Q))/2、
range_y(Q) ≤ (range_u(Q) + range_v(Q))/2。

証明: x = (u+v)/2 なので max x ≤ (max u + max v)/2、min x ≥ (min u + min v)/2。
差をとって range_x ≤ (range_u + range_v)/2。y = (v−u)/2 も同様。∎

系: span(Q) ≤ span_rot(Q)（span_rot = max(range_u, range_v) ≥ (range_u+range_v)/2 ≥ span）。
全ての Q で成り立つので **W(X) ≤ D(X)**。

## 2. Prop 1（balanced-box 同値）

**W(X) = D(X) ⟺ span-最適な5点集合 Q（span(Q) = W(X)）で
range_u(Q) = range_v(Q) = W(X) を満たすものが存在する。**

証明。
(⟹) D(X) を達成する Q* をとる。span(Q*) ≤ span_rot(Q*) = D = W ≤ span(Q*)
（最後は W の定義）ので span(Q*) = W、すなわち Q* は span-最適。
補題 1 より range_u(Q*) + range_v(Q*) ≥ 2·span(Q*) = 2W。
一方 max(range_u, range_v) = span_rot(Q*) = W なので
range_u = range_v = W（和 ≥ 2W で各々 ≤ W なら両方 = W）。
(⟸) span-最適な Q が range_u = range_v = W を満たすなら
span_rot(Q) = W より D ≤ W、補題 1 の系より D ≥ W、∴ D = W。∎

## 3. Prop 2（witness 弦と窓）

**span(Q) = range_u(Q) = range_v(Q) = s を満たす5点集合 Q は
（x↔y 転置してよいとして）y 座標が等しい2点 A, C ∈ Q を含み、
x(C) − x(A) = s であり、Q の全点が弦 AC の中点まわり半径 s/2 の
閉 L1 球（witness window）に入る。**

証明。WLOG range_x(Q) = s（span = max(range_x, range_y) なので
どちらかは s；range_y = s の場合は全体を転置する。転置は
u ↦ −u, v ↦ v なので range_u, range_v は不変）。

x = (u+v)/2 より
max x(Q) ≤ (max u + max v)/2、min x(Q) ≥ (min u + min v)/2。ゆえに
range_x(Q) ≤ [(max u + max v) − (min u + min v)]/2 = (range_u + range_v)/2 = s。
range_x(Q) = s なので両辺の不等式は等号:
**C := (max u, max v) をもつ点、A := (min u, min v) をもつ点が Q に存在する**。
このとき

- y(C) − y(A) = [(max v − max u) − (min v − min u)]/2 = (range_v − range_u)/2 = 0
  ⟹ **y(A) = y(C)**
- x(C) − x(A) = [(max u − min u) + (max v − min v)]/2 = (range_u + range_v)/2 = s

Q の各点は定義より u ∈ [min u, min u + s]、v ∈ [min v, min v + s] の
（u,v）ボックスに入る。このボックスを (x,y) に写すと、4つの側は
±(x − m_x) ± (y − t) ≤ s/2（m_x = (x_A+x_C)/2、t = y_A）すなわち
**|x − m_x| + |y − t| ≤ s/2**: A, C の中点 (m_x, t) まわり半径 s/2 の閉 L1 球
（頂点 A, (m_x, t±s/2), C の45°回転正方形）でちょうどある。∎

## 4. witness-window 定理（主結果・Prop 2′）

**任意の有限 X ⊂ ℝ²（|X| ≥ 5）に対し、
X が failure（W = D）⟺ 次を満たす「witness 弦」が存在する:
X の2点 A, C で y(A) = y(C)（水平弦）または x(A) = x(C)（垂直弦）かつ

1. |x(A) − x(C)| = W(X)（垂直弦なら |y(A) − y(C)| = W(X)）、
2. X の点で弦中点まわり半径 W(X)/2 の閉 L1 球に入るものが **5点以上**。**

証明。
(⟹) X が failure なら Prop 1 より span-最適な Q で range_u = range_v = W のものが
存在。Prop 2（必要なら転置; 転置は W, D, failure をすべて保つ）により
Q は等 y の2点 A, C（x距離 = W）を含み、Q ⊂ window。よって
|X ∩ window| ≥ |Q| = 5。
(⟸) 条件を満たす弦を A, C（水平としておく; 垂直は転置対称）、
2b := x(C) − x(A) = W(X) とおく。window 内の X の点から A, C 以外の3点を
任意に選び Q = {A, C, シングル3点} とする。window ⟺ (u,v) ボックス
（Prop 2 と同じ書き換え、s = 2b）より、Q の全点の u は幅 2b、v は幅 2b に収まり、
u, v の最小・最大はそれぞれ A と C で達成される。ゆえに
range_u(Q) = range_v(Q) = 2b。また range_x(Q) = 2b（A, C が x の最小・最大）、
range_y(Q) ≤ 2b（全点の y が [t − b, t + b] 内）なので span(Q) = 2b = W(X)、
Q は span-最適。Prop 1 の逆向きより X は failure。∎

**注意（一般性）**: 証明のどこにも「X が円上にある」ことを使っていない。
定理は任意の有限点集合に成立する。円の構造を使うのは次節の系だけである。
また本定理は K2573 のサイズ5ボックス条件の全サイズ・全タイプへの
一般化になっている: サイズ5 type c 類 X = {(0,y0), (±a,y1), (±b,y2)} では
候補弦は (±b, y2) のみ（(±a, y1) は幅 2a ≠ 2b = W、単点は弦になれない）で、
窓条件 |x| + |y − y2| ≤ b は3不等式
|y0 − y2| ≤ b、a + |y1 − y2| ≤ b（⟺ |y1−y2| ≤ b−a）、y範囲 ≤ 2b
と同値（窓の y 範囲は [y2 − b, y2 + b]）。

## 5. 系 C1（円上の窓の形）

X が共通の円（中心 O、半径 R）上にあるとする。witness 弦を水平とし
中心の x 座標を 0 に取って A = (−b, t2)、C = (b, t2)、b > 0、b² + t2² = R² とする。
窓は |x| + |y − t2| ≤ b。

**(a) t2 = 0（直径弦）は witness になれない。**
円上で |x| + |y| ≥ √(x² + y²) = R = b、等号は |xy| = 0 のときのみ。
よって窓 ∩ 円 ⊆ {(±b, 0), (0, ±b)} の4点で、5点取れない。

**(b) t2 > 0 なら下側弧に窓内の点はない（シングルはすべて上側弧）。**
y ≤ t2 の円上の点は y = −√(R² − x²)。窓条件は
√(R² − x²) ≤ b − t2 − |x|（RHS ≥ 0 が必要）。2乗して整理すると
(|x| − b)(|x| + t2) ≥ 0 ⟺ |x| ≥ b（t2 > 0）。|x| ≤ b と合わせて |x| = b、
すなわち y = −t2、窓条件 b + 2t2 ≤ b は t2 > 0 で不成立。t2 < 0 は y 反転
（W, D 不変）に帰着。

**(c) シングルの高さ。** 上側弧 y = +√(R² − x²) の窓条件は
√(R² − x²) ≤ t2 + b − |x| ⟺ (|x| − b)(|x| − t2) ≥ 0。
|x| ≤ b と合わせて **|x| ≤ min(b, t2)**。高さは
t = √(b² + t2² − x²) ∈ [max(b, t2), R]（|x| = min(b,t2) のとき max(b,t2)、
x = 0 のとき R）。R ≤ b + t2（(b+t2)² = b² + t2² + 2bt2 ≥ R²）なので
**t ∈ [max(b, t2), t2 + b]**。t2 > b なら全シングル |x| ≤ b、
t2 < b なら全シングル |x| ≤ t2。

**(d) 弦は中心の鏡映対。** 等高2点は円上では中心を通る垂直直径に関する
鏡映対（x² = R² − t2² の2根 ±b）。type c 類（中心 x = 0）では
等 y ペア = 鏡映対そのもの。

機械検証: 全 witness レコード 948 件（ユニーク 404 failure — どのリストの
failure も軸類 m² ≤ 4e7 の 404 に含まれる。内訳: 軸類 1e7/4e7 544 +
全タイプ (0,1e6] 20 + (1e6,2e6] 20 + (2e6,4e7] 364）の
witness 弦すべて（複数弦を含む）で
t2 ≠ 0・シングル全てが弦の t2 側・|t′| ≥ max(b, |t2′|)
（t′ は中心からの高さ）が 0 違反（`window_structure_check.py`）。

## 6. 系 C2（偶数サイズの制約）

type c 類（x 鏡映対称・中心 x = 0）では窓は y 軸対称なので、
窓内の点は弦 {A, C}（鏡映対）+ 鏡映対のシングル（0個以上のペア）+
軸上の点（0 or 1 個）と書ける: |X ∩ 窓| = 2 + 2k + ε、ε ∈ {0,1}。

**偶数サイズの type c 類は軸点を持たない（ε = 0）ので、
witness には窓内 6 点以上（弦 + 2ペア以上）が必要。**
奇数サイズは弦 + 1ペア + 軸点の5点で足りる。type d は転置対称。
これが「偶数サイズ failure が観測されない」ことの構造的説明の第一段階である
（不可能性証明ではない: 2ペアが短い弧区間 [max(b,t2), R]（長さ ≤ b）に
乗ることを C1 がさらに要求する）。

## 7. エピステミック状態

- **全称・初等証明（手証明）**: 補題 1、Prop 1、Prop 2、witness-window 定理
  （任意有限 X ⊂ ℝ²）、系 C1(a)(b)(c)(d)、C2。依存は補題 1 のみ（K2573 の
  Lemma 2 には依存しない。failure ⟹ type c/d は機械観測のまま）。
- **有限機械検証（全称ではない）**: 判定の実装 `witness_window.js` が
  ncut5/ndiagMin と全クラスで一致:
  全タイプ (0,1e6] 225,024 類・(1e6,2e6] 280,840 類・(2e6,4e7] 14,825,956 類
  （10チャンク）・軸類 m² ≤ 1e7 3,608 類・m² ≤ 4e7 8,700 類（不一致 0・
  計 16,414,732 類）。
  Python 独立実装: サブレンジ 1,356 類を C(n,5) 総当たりで直接計算して一致、
  出版済み・拡張の全 failure レコード 564 件（hunt 20 + sqhunt 1e7 140 +
  4e7 404・ユニーク 404 類・重複レコードも再検証）を独立再構成・全検証。
  系 C1: 948 witness レコード（ユニーク 404 failure・全コーパス）で 0 違反。
- **open**: 偶数サイズ failure の不在の全称化（C2 の制約下で m² ≤ 4e7 軸類・
  M ≤ 4e7 全タイプで 0 件）、failure ルートの完全パラメータ化。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
