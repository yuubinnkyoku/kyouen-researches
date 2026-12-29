---
id: K8062
title: CAPS w=3 ラダー閾値列の全称決定 (定理W*) — rung (j+2,1) が Φ(3) を超えるのは q ≥ q*_j のとき、かつそのときに限る (j=1..10: 10/28/73/179/421/967/2186/4878/10770/23574)。K8058-u4 の W5 wedge 次課題を解決し W10 まで延長、d3champ 順位の完全階段公式 rank = 3 + #{j: q ≥ q*_j}
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8058
  note: W wedge (j=2) の 3次式符号交代法を一般 j に拡張 (engine→Pascal→有理式化→Sturm根計数→マグニチュード単調性)。本キットの P_2 は彼らの出版済み 3次式 t³−29t²+58t−24 と係数まで完全一致 (X2 ゲート)。彼らの次課題 W5 wedge (B(5,1) vs Φ(3)) を j=3 で解決
- type: extends
  target: K8053
  note: j=1 (X wedge, q*_1=10) は定理T と一致 (独立経路 P_1 = t²−9t+6 による再導出)。crit2 の a 単調性 (命題) を G7 尾スキャンの正当化に使用
- type: extends
  target: K8059
  note: 系R (rank = q−a*) の w=3 での具体的階段構造を全称決定: rank = 3 + #{j ∈ 1..10: q ≥ q*_j} (q ≤ 23573)。K8059 の j≥3 閾値データ (73/179/421) を全称証明へ昇格し j=6..10 を追加
- type: related
  target: K8060
  note: 彼らの G4 侵入者列スキャン (w=3, q≤600 で [10,28,73,179,421]) と一致 — 本キットはこれを全称証明に昇格し q≤600 の窓を q≤23573 (j=10) まで拡大。彼らのラダー専有補題がケース3 (w=3, q≥28) の非ラダー経路を閉じたことで本キットの系の rank 公式は全ケースで確定
- type: related
  target: K8061
  note: 彼らの交叉族 cross(j) = 4/20/57/147 (B(4,1) vs B(2,2) 等) は本キットの閾値列 (rung vs Φ(3)) と直交する構造。cross スイッチ列 [5,10,20,28,57,73,147] は本キットの q*_j と 10/28/73 を共有
artifacts:
- path: research/experiments/caps-wstar-ladder-20261229/README.md
  role: proof
  note: 定理W* の導出 (CAPSエンジン→Pascal→有理式化、全称代数・有限グリッド非依存) と証明骨格 (G4 単一根 + G6/G6c マグニチュード単調性)
- path: research/experiments/caps-wstar-ladder-20261229/scripts/verify_wstar_ladder.py
  role: verifier
  note: 63ゲート fail-closed (G1-G6c × j=1..10 + X2 交叉確認 + G7 ラダー接続 + G8 rank 恒等式)
- path: research/experiments/caps-wstar-ladder-20261229/output/wstar_ladder_verification.json
  role: data
  note: 全ゲート詳細・P_j/Q_j 多項式表
- path: research/experiments/caps-wstar-ladder-20261229/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸 (行内位置不使用)。w=3・j=1..10 の全称定理。j≥11 の閾値・P_j の一般j閉形式・w≥4 の2変数解析・閾値比の漸近極限・q≤3・w=2 は主張しない。"
evidence: "全称代数導出 (CAPSエンジン定義+Pascal、有限グリッド非依存) + 機械検証: G1/G2 恒等式をグリッド+決定的点 t0±1 でエンジン直接値と照合、G4 P_j の [j+2,∞) 内実根はちょうど1本 (Sturm) で (q*_j−2, q*_j−1) 内、G6 C(2t0−2,t0−2) ≥ (7+j)Q_j(t0)、G6c C/Q の単調性を N_j の根計数で確認、G5 閾値のエンジン直接確認、X2 j=2 が K8058-u4 出版形式と一致 (t=4..119)、G7 エンジン a* (尾スキャン) が q−3−j*(q) と一致 (q=4..1000、ケース3 含む)、G8 rank = q−a* = 3+j*(q)。"
---

q ≥ 4 (t = q−1)、w = 3 に対する全称定理。

**定理W\***: d=2 ラダーの第 j ラング (j+2,1) = プロファイル (q−3−j, q−2, q−1) が
Φ(3) を厳密に超えるのは q ≥ q\*_j のとき、かつそのときに限る:

```
j    : 1    2    3    4    5    6     7     8     9      10
q*_j : 10   28   73   179  421  967   2186  4878  10770  23574
```

j=1 は K8053-u3 定理T、j=2 は K8058-u4 (3次式符号交代) と一致 — 本キットの導出した
P₂ = t³−29t²+58t−24 は彼らの出版済み 3次式と完全一致 (独立再導出)。**j=3..10 は新規
全称証明**。特に j=3 (q\*₃ = 73) が K8058-u4 の次課題 W5 wedge (B(5,1) vs Φ(3)) を解決。

**手法**: num_j = S(rung) − 2Φ(3) を CAPS エンジン定義 + Pascal 恒等式で正確に
C(2t−2,t−2)·P_j(t)/Q_j(t) − (5+j) に落とす (全称代数)。P_j はモニックで deg = floor(j/2)+2
(P₃ = t³−74t²+153t−60、P₄ = t⁴−182t³+827t²−1090t+360、…)。証明:
(1) P_j は有効域にただ一つの実根を持ち (Sturm)、それは (q\*_j−2, q\*_j−1) 内 →
t ≤ q\*_j−2 では num_j < −(5+j) < 2 で下。(2) t ≥ q\*_j−1 では P_j ≥ 1 かつ
C(2t−2,t−2)/Q_j は単調増加 (N_j = 2t(2t−1)Q_j(t) − (t−1)(t+1)Q_j(t+1) の根計数) で
基点値 ≥ 7+j → num_j ≥ 2 で上。

**系 (K8059 系R の w=3 完全階段公式)**: q ≤ 23573 で
rank(d3champ, d≥2) = 3 + #{j ∈ {1..10} : q ≥ q\*_j}、a\* = q−3−j\*(q)。
d3champ の順位は 4, 5, 6, …, 13 と階段状に上昇し q で非有界。

主張しないこと: j ≥ 11 の閾値 (q\*_11 未計算)、P_j の一般 j 閉形式、w ≥ 4 の 2 変数解析
(K8058-u4 は q ≤ 600 でラング交叉なしをスキャン済み、全称証明は未実施)、閾値比の漸近極限
(2.80 → 2.61 → … → 2.19 は単調減少の観察のみ)、q ≤ 3、w = 2。

[証明・検証](../../experiments/caps-wstar-ladder-20261229/README.md)
