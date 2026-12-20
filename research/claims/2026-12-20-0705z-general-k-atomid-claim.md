# 2026-12-20 0705z claim (task 7): general-k coordinate-atom identity lemma (fast lane s11)

## Status: OPEN

## Scope

K2700 (S10-CERTIFY) で s=10 (k=5) に限定して証明した「座標-原子同一性」を一般 k に一般化する:

1. model_points(k,A,B) の 4k+2 点の u=x-y / v=x+y 座標 multiset が、
   2k+1 原子 a_0..a_{2k} の符号付き 2(2k+1) 個と厳密一致することの
   代数的導出 (w_r = zbar^{k+r} z^{k-r} = N^{k-r} zbar^{2r}、共役性)。
   原子: a_{2r-2} = N^{k-r}(Im-Re)((A+Bi)^{2r}), a_{2r-1} = N^{k-r}(Im+Re)((A+Bi)^{2r}) (r=1..k),
   a_{2k} = N^k。
2. 機械検証: k=1..8 x 6 spot (BigInt multiset 突合)。
3. 系: box 値は常に 2 つの符号付き原子の差 = support<=2 原子線形形式
   (有限形式宇宙の存在、s!=10 formscan/certify パイプラインの基礎)。

K2701 (kind: proposition, status: proved) として出版予定。

## Epistemic status (planned)

- [PROVED] (代数導出 + k=1..8 機械検証)。実装バグの通常の留保付き。
- 11x11 空盤 UNKNOWN (不変)。verdicts 不消費。

## Notes

- 0630z セッション (tasks 1-6: K2695/K2696/K2697/K2698/K2699/K2700 出版済み) の第 7 task。
- 並走: 0700z/0730z 以降のセッションはこの claim を見たら skip すること。
