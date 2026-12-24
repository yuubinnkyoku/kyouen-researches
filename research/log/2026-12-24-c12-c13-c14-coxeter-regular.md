# C12,C13,C14 の幾何的意味 — Coxeter 要素・その平方・order9 regular 要素 (新ゴール round 43 / 丸 406–408, 2026-12-24)

round 43 は K3120 の「不可視な3類」C12,C13,C14 を true reflection V=χ6(row3) の
characteristic polynomial で同定した (K3122)。

## K3122: C12/C13/C14 charpoly (c12_c13_c14_coxeter_regular.py)

- **C13** (order12, trace0): charpoly = **(t²+t+1)(t⁴−t²+1)=Φ3Φ12**
  = [1,1,0,−1,0,1,1] → Coxeter exponents {1,4,5,7,8,11}; **Coxeter class**。
  C13^d (d=1,5,7,11) は C13 のまま。
- **C12** (order6, trace2): charpoly = **(t²−t+1)²(t²+t+1)=Φ3Φ6²**
  = [1,−1,2,−1,2,−1,1]; **C13²=C12** → **Coxeter²**。
  C12²=C11 (order3), C12³=C3 (order2)。
- **C14** (order9, trace1): charpoly = **t⁶+t³+1 = Φ9**
  = [1,0,0,1,0,0,1] → 全固有値 primitive 9th root; **regular element of order9**。
  C14³=C11 (order3), C14⁹=1; C14^d (d=1,2,4,5,7,8) は C14 のまま。
- よって K3118–K3120 の support 3類 = **Coxeter, Coxeter², order9 regular**。
- 検証: 3 charpoly, factorizations, C13²=C12, C14³=C11 & C14⁹=1,
  C13 powers pattern, orders/traces — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3112/K3118 と整合)。

## 検証・数値

- **938 ゲート 0 失敗** (前回 935 + COXREG 3)、**615 テスト OK** (前回 612 + 3)。
- K3122 validation エラー 0 (relation type `explains`→`extends` 修正)。
- 新規 K: **K3122**。
- 新規 script: `c12_c13_c14_coxeter_regular.py`;
  出力: `output/c12_c13_c14_coxeter_regular.{json,log}`,
  `output/run_round43_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. C14 regular element の幾何 (order9 regular class) と C12/C13 の Coxeter 解釈の
   幾何への含意。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `c12_c13_c14_coxeter_regular.py`
- `output/c12_c13_c14_coxeter_regular.{json,log}`, `output/run_round43_checks.log`
- K: `research/knowledge/items/K3122-c12-c13-c14-coxeter-regular-element.md`
