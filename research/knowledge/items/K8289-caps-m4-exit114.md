---
id: K8289
title: "CAPS クロス除数問題 m=4 行: (1,1,4) 退出境界の閉形式 (定理EXIT114、K8177 定理A の m=4 対応)"
kind: proposition
status: proved
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, below-tier, universal-theorem]
relations:
  - extends K8287
  - extends K8177
  - extends K8086
  - related K8166
  - related K8178
artifacts:
  - research/experiments/caps-m4row-exit114-20261231/README.md
  - research/experiments/caps-m4row-exit114-20261231/scripts/verify_exit114.py
  - research/experiments/caps-m4row-exit114-20261231/output/exit114_verification.json
  - research/experiments/caps-m4row-exit114-20261231/MANIFEST.sha256
scope: |
  全称 (grade: universal, 手証明 + 機械対照): 定理EXIT114 — d=3 クラス (1,1,4) が
  below-Φ(5) ⟺ 4 ≤ t ≤ e(v) (v = w−2 ≥ 2)、
  e(v) = v²+⌊(6v+55)/9⌋−δ(v)、δ(2)=δ(3)=2、δ(4)=δ(5)=δ(6)=1、
  δ(v)=1 for v ∈ {8,11} ∪ {v≡0 (mod 3), 9≤v≤42}、他0。
  剰余類ごとの2次式 (v=3k+1/3k+2/3k、k≥1) と onset 表 e(2)=9..e(11)=109。
  証明部品: 補題P (V(1,1,4)·D = C(N−5,t−1)·Num+15·D の Pascal形)、
  補題R (below ⟺ Num ≥ 0、C(N−5,t−1) > 14D の鎖 t ≥ 10)、
  補題U (Num の単峰性、ΔNum(4,v)>0・Δ²Num(4,v)>0・r₂ ≤ v²)、
  補題E (剰余類3族の次数7端点多項式の全係数負 + neg_bound + 有限評価)、
  左端 Num(4,v) = 12(4v−1)(4v²−2v−1) > 0。
  観察 (grade: observation): 実根漸近 t* = v²+(2/3)v+55/9−127/(27v)+O(v⁻²)
  (v ≤ 2000 数値対照、証明未添付)。
  スコープ外: 行内位置、11×11 判定、ゲーム勝敗、w=3、q ≤ 3、他図形の退出境界。
evidence: |
  検証器 verify_exit114.py (標準ライブラリのみ、fail-closed、1.2秒):
  G1 engine回帰 1,145 / G2 補題P恒等式 3,016 / G3 補題R鎖 4,476 /
  G4 補題U 404 / G5 端点符号・左端 543 / G6 組立 4,069 /
  G7 剰余類2次式・K8287観察整合 637。計 14,290 チェック・0 失敗。
  Num-exit 二分探索と e(v) 閉形式は v=2..400 で全一致、engine end-to-end
  (V_cf・B_of 両側) は v=2..60 境界完全一致。
  半直線符号判定は neg_bound (|lead|·n > Σ|他係数|) + 有限整数評価 (浮動小数点なし)。
  手証明の骨組みは実験 README の証明節に記述。
  check.py / build.py は未実行 (PC 到達不可)。
---

# K8289: CAPS m=4 行 (1,1,4) 退出境界の閉形式

K8287 残課題③ (「(1,1,4) 退出境界の閉形式、K8177 定理A の m=4 対応」) の解決。
K8287 の勝者統計で (1,1,4) は d=3 側主勝者 (73/242) だが退出領域を持ち、
その境界が本項目で閉形式化された。規約は K8069/K8086/K8287 に従う
(q ≥ 4 (t = q−1 ≥ 4)、w ≥ 4、v := w−2、N = t(w−1)、below ⟺ B < Φ(5) ⟺ V ≥ 1)。

## 定理EXIT114 (全称)

```
below(1,1,4)(t,w) ⟺ 4 ≤ t ≤ e(v),  v = w−2 ≥ 2
e(v) = v² + ⌊(6v+55)/9⌋ − δ(v)
δ(2)=δ(3)=2, δ(4)=δ(5)=δ(6)=1, δ(v)=1 for v ∈ {8,11} ∪ {v≡0 (mod 3), 9≤v≤42}, 他 0
```

剰余類ごとの2次式:
```
v=3k+1: e = 9k²+8k+7 − [k=1]                (k ≥ 1)
v=3k+2: e = 9k²+14k+11 − (2[k=0]+[k∈{1,2,3}]) (k ≥ 0)
v=3k  : e = 9k²+2k+6 − (2[k=1]+[2≤k≤14])     (k ≥ 1)
```
onset: e(2)=9, e(3)=15, e(4)=23, e(5)=31, e(6)=41, e(7)=53, e(8)=66,
e(9)=79, e(10)=94, e(11)=109。

## 証明の構造

1. **補題P**: K8287 正規化 V 閉形式を D = (u−3)(u−2)(u−1) (u = t(w−2)) 倍して
   通分すると V·D = C(N−5,t−1)·Num + 15·D、Num は t の4次・v の3次の明示多項式。
2. **補題R**: Num ≥ 0 ⟹ V ≥ 15 (below)。Num < 0 ⟹ t ≥ 10 で
   C(N−5,t−1) > 14D (初等鎖: C(n,k) ≥ (n−k+1)^k/k!、(u−3)/(u−1) ≥ 17/19、
   u ≥ 2t、(2t−3)^(t−4) > 20(t−1)! (t ≥ 10)) ⟹ V < 1 (非below)。
   よって below ⟺ Num ≥ 0。
3. **補題U**: ΔNum は単峰 (+→− の高々1回の符号変化)。ΔNum(4,v) > 0、
   Δ²Num(4,v) > 0、Δ²Num(v²,v) < 0 (v ≥ 3)、Δ²Num の t-頂点 ≤ v² →
   符号転換点 p ≤ r₂ ≤ v² (v=2 は頂点 59/28 < 5 で個別処理)。
4. **補題E**: e(v) ≥ v²+5 > p。3剰余類で Num(e+1) と ΔNum(e) の k-展開
   (次数7) が全係数負 → 全称に即致命的。Num(e) ≥ 0 は正先頭 + neg_bound
   (n* = 21/132/92) + 有限評価。左端 Num(4,v) = 12(4v−1)(4v²−2v−1) > 0。
5. **組立**: Num は [4,e] で min(Num(4),Num(e)) ≥ 0、[e+1,∞) で < 0。

## m=3 (K8177 定理A) との構造差

m=3 の (2,4) 退出は単一多項式 4(w−1)(w−2)+6/+7 の2周期。m=4 は
⌊(6v+55)/9⌋ の周期3格子 + 有限個の δ 補正で、単一2次多項式に書けない
(端点多項式が剰余類で3族に分かれるため)。実根の漸近 (観察grade):
t* = v²+(2/3)v+55/9−127/(27v)+O(v⁻²)。

## K8287 への接続

- K8287 観察の退出領域 (t=16..25 w=5 等) は e(3)=15, e(4)=23, e(5)=31,
  e(6)=41, e(7)=53 として閉形式化・整合確認済み。
- 組立定理M4 (K8287 残課題④) への部品供給: t > e(v) で d=3 側の (1,1,4)
  寄与が消えることが閉形式で確定。残るは①候補集合十分性・②ρ₅ < δ₄。

## 訂正ノート

- K8287 項目の kind は `theorem` だが VOCABULARY.yaml の kinds は
  [definition, proposition, computation, method, verification, question] で
  `theorem` を含まない (潜在 check.py error、repo 全体で 366 項目超)。
  本項目は `kind: proposition, status: proved` を使用。