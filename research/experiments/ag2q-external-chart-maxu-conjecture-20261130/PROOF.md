# PROOF.md — K1441: external chart (hinf=0) の max_u(t) — 予想・平行四辺形補題・完全列挙

設定は K1437/K1439/K1440 と同一。external chart: ℓ∞ ∩ H = ∅、
hinf = 0、アフィン点集合 = H 全体 (n = q+2)。u(S) は K1439 と同じ定義。
max_u(t) = max{u(S) : S ⊆ H, |S| = t}。

## L1 (t=4 補題・全称 [PROVEN])

**主張.** |S| = 4 のとき、S の決定方向数が 3 ⟺ S はチャート平行四辺形
(3組の対辺がチャート平行: dir(a,b)=dir(c,d), dir(a,c)=dir(b,d),
dir(a,d)=dir(b,c))。このとき max_u(4) = q−2 を与える。

**証明.** 4 点 a,b,c,d の 6 ペアの方向が 3 値をとるとき、同一方向の
2 ペアは点を共有できない (共有点を通る 2 直線は平行になれない) ので、
方向の分割は K₄ の辺を 3 つの完全マッチングに分ける分割であり、
K₄ の完全マッチングは {ab|cd, ac|bd, ad|bc} の 3 つしかなく、これらは
6 辺をちょうど分割する — 分割は一意。よって決定方向数 3 ⟺ 平行四辺形。
3 値は互いに異なる (ab と ac は点 a を共有するため同方向不可) ので
決定方向数 = 3。逆に平行四辺形なら 3 マッチングがそれぞれ同方向で
決定方向数 ≤ 3、また ≥ 3 (上の一意性で 3 値)。∎

(機械検証: 全 6 パートの全 4 部分集合で determined==3 ⟺ parallelogram
の不一致 0。q=32 は t ≤ 6 全列挙分。)

## 予想 B (parallelogram-free・[CONJECTURED])

**主張.** regular hyperoval (conic ∪ nucleus) の external chart で
H がチャート平行四辺形を含まないとき

  max_u(t) = max(0, min(q+1, q+4 − 2t))   (= 決定方向数最小値 2t−3)。

**証拠 [EXHAUSTIVE]**: 平行四辺形を含まない構成は q=4 (6,500…全部で
2⁶ sweep)、q=16 regular (2¹⁸)、q=16 monomial σ=8 (2¹⁸, regular と
projective 同値) の 3 つで、全 t セル一致 (偏差 0)。

**背景となる普遍下界 [PROVEN・自明]**: 決定方向数 ≥ ⌈C(t,2)/⌊t/2⌋⌉
(各方向の secant はマッチング)。t 偶で t−1、t 奇で t。予想 B の 2t−3 は
これより強く、hyperoval 構造を使う必要がある (未証明)。

## 予想 B′ (例外の記述・[CONJECTURED、データは EXHAUSTIVE])

平行四辺形を含む構成では max_u(4) = q−2 (L1 により機械証明済みの値)。
- q=8 regular: 3 個の平行四辺形、max_u(4) = 6、他の t は 2t−3 則に一致
  (t=5: 7 決定 = 2t−3 ✓)。
- q=32 regular: 11 個の平行四辺形、max_u(4) = 30。**さらに t=7, 8 でも
  追加の詰め込みが存在** (決定方向数 9, 11 < 2t−3 = 11, 13)
  [EXHAUSTIVE: C(34,7), C(34,8) 全列挙]。min determined(t) =
  0,1,3,3,7,9,9,11 (t ≤ 8)。2t−3 則は regular でも普遍ではない。
- q=16 Lunelli-Sce (probe チャート): 8 個の平行四辺形、max_u(4) = 14、
  t ≥ 5 は 2t−3 則に一致。

## 予想 D (平行四辺形の存在・[CONJECTURED])

regular external chart がチャート平行四辺形を含むのは h = log₂q が奇数の
とき、という観察: h=1 (自明に AG(2,2) 全体), h=3: 3 個, h=5: 11 個;
h=2: 0 個, h=4: 0 個。未証明。

## 新規観察 (有限・機械)

1. **LS の external line は (少なくとも) 2 つの軌道があり、max_u 表が
   異なる**: 独立検証器が別の external line を選んだとき LS の
   平行四辺形数は 8 → 14 に変化し max_u 表も変化した (regular は
   どの external line でも同一表 — conic の external line が単一軌道
   であることと整合)。max_u 表は external line の軌道分類に使える。
2. monomial σ=8 は regular と external チャートでも全表一致
   (K1440 secant に加え external も、projective 同値の追加確認)。
3. q=32 regular external の t=7 witness は {(0,0,1), (1,0,0), (0,1,0)}
   (原点・nucleus・conic 無限点) を含む。

## 限界・開放事項

- 予想 B/B′/D はすべて未証明 (データ: q=4,8,16 全数、q=32 t ≤ 8)。
- 2t−3 則の一般証明、および q=32 の t=7,8 追加詰め込みの構造
  (アフィン部分空間類似構造?) は未解決。
- q ≥ 64 external は未実施 (C(q+2,t) の規模)。
- t=7,8 の q=32 全列挙は probe のみ (独立検証器は t ≤ 6 全列挙 +
  witness 再検証、開示済み)。
- 標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費。

## 開発バグ開示

1. probe 初版 (per-t 掃引): n = 34 > 32 で bitmask (1 << i) が 32 ビット
   ラップし q=32 の t ≥ 5 の値が破損 (平行四辺形 census の total 11 と
   determined3 1 の不一致で発覚)。index 配列 + 2 語 direction bitset に
   修正。
2. verifier 初版: 自前の external line 探索が probe と別軌道の LS
   チャートを選び W1 が FAIL — LS の external line 軌道が複数あること
   の発見につながった (観察 1)。probe の chartLine を出力して固定する
   方式に修正。
