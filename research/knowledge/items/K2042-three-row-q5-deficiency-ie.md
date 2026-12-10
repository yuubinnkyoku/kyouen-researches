---
id: K2042
title: "3×m・q=5 真の欠損率 δ(m) の第1・第2次 IE 厳密分解（m=4..45 全 42 点）— δ₁ = N₅·C(m−2,2)²·C(m−1,3)/D 閉形式（42/42 直接一致）・原子は常に (2,2,1)・t=3 対は構造的不可能（3 点が円を決定）・t=4 は 15·N₆·C(m−2,2)³ 恒等式・N₅ = N₅c+6N₆c・Bonferroni 厳密検査 m=4..20 違反 0・分離対行ごと単調性 m=4..60・N₅/m² 台地 1.28–1.33 より δ₁=Θ(1/m³) の条件付き予想（K1671 の O(1/m²) 上界より鋭い）"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-deficiency-ie-20261210/
topics: [rectangles, maximal-safe, asymptotics, verification]
aliases: [q5 deficiency IE decomposition, q5 delta1 delta2, q5 欠損率 IE 分解]
relations:
- type: extends
  target: K1671
  note: "K1671 の q=4 IE 枠組み（Lemma A・δ₁/δ₂ の包含排除・δ_q=O(1/m^{q−3}) 上界）を q=5 に移植。δ₁ 閉形式・t=3 構造的ゼロ・t=4 恒等式は紙証明可能な構造補題（本キットで 42 点機械検証）。q=4 では δ=Θ(1/m) を証明済みだが q=5 では Θ(1/m³) は N₅=Θ(m²) 仮定の条件付き予想として区別"
- type: extends
  target: K1679
  note: "K1679 が「δ の第1次 IE 項への分解は未実施」と明記した項を実施。IE 入力の F 表は K1658/K1679 公表値 m=4..19 + 同日 K2041 の F(20)"
- type: depends_on
  target: K1658
  note: "カタログは catalog_exact.py の catalog(3,m,5) を m=45 まで拡張生成。円数 m=4..23 は公表値と全一致、m=24..45 は新規（182..592）"
- type: related
  target: K2041
  note: "Bonferroni 厳密検査（δ₁−δ₂ ≤ δ ≤ δ₁・整数比較）は m=4..20 の 17 点で違反 0。δ/δ₁ は m=12..20 で 0.6997→0.8555 と単調増加"
- type: related
  target: K2043
  note: "本キットで発見した円構造定理（≥5 点円 = 2V²=U²+W²+8 の解テンプレート + 平行移動）により、N₅ = Θ(m²) が解供給 Θ(m)（実測 0.492·m・m≤2000 で線形安定）に還元され、下記の条件付き予想の根拠が強化された"
artifacts:
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/README.md, role: kit-readme}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/ie_q5_m4_45_final_run1.json, role: primary-output}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/ie_q5_m4_45_final_run2.json, role: determinism-run}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/ie_summary_table.json, role: summary-table}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/q5_catalog_atoms_verification_m24_45.json, role: catalog-completeness}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/MANIFEST-sha256.txt, role: manifest}
---

## 内容

K1671 の一般 q 枠組み（Lemma A）を q=5 に移植し、3×m・q=5 の行フル 12 石
配置の真の欠損率 δ(m) = 1 − F(m)/C(m,4)³ を第1次項 δ₁・第2次項 δ₂ まで
BigInt 厳密に分解した（m=4..45 全 42 点・カタログは原子ブルート検証で
完全性を機械保証）。

### 構造補題（紙証明可能・42 点機関検証）

1. **原子の行形状は常に (2,2,1)**: 直線は 3 行盤で q=5 を破らない
   （水平 4 < 5・非水平は各行 ≤1 点）。円と水平線は ≤2 交点なので
   5 点以上の円の行形状は (2,2,1)/(2,2,2) であり、原子（5 点部分集合）は (2,2,1)。
2. **δ₁ 閉形式**: δ₁ = N₅(m)·C(m−2,2)²·C(m−1,3)/D（D=C(m,4)³）。
   直接 per-原子加算と 42/42 一致。N₅ = 原子総数 = N₅c + 6·N₆c
   （5 点円が 1、6 点円が C(6,5)=6 を寄与。恒等式 42/42）。
3. **t=3 対は構造的不可能**: 3 共有点は円を一意決定 ⟹ 同一円上。
   5 点円なら原子一致（対でない）・6 点円の 5 点部分集合対は常に
   ちょうど 4 共有点。S2[t=3]=0（42/42 ペア数 0）。
4. **t=4 恒等式**: t=4 対 = 同一 6 点円の相異なる 5 点部分集合対
   （C(6,2)=15 個/円・和集合は (2,2,2) 6 点全体）。
   S2[t=4] = 15·N₆(m)·C(m−2,2)³ が厳密成立（42/42）。
   背後: 2 円は ≤2 点で交わる（4 共有点 ⟹ 同一円）。
5. **分離対の行ごと単調性（m=4..60 機関検証・全ケース成立）**:
   C(m−a−b,4−a−b)·C(m,4) ≤ C(m−a,4−a)·C(m−b,4−b)（a,b∈{0,1,2}）。
   3 行で掛け合わせると t=0 対で P[A∪B] ≤ P[A]·P[B] ⟹ δ₂[t=0] ≤ δ₁²/2。
   （有限 m≤60 の計算事実・全称証明は q=4 レーンと同様に別途）

### 計算結果（有限・厳密）

- **Bonferroni 厳密検査 m=4..20（17 点）**: δ₁−δ₂ ≤ δ ≤ δ₁ 整数比較違反 0。
  δ/δ₁ は m=12..20 で 0.6997→0.8555 と単調増加。
- δ₂ に占める t=4 は m=9 で 74.4% → m=45 で 97.5% と単調増加
  （同一 6 点円クラスタが δ₂ を支配）。
- δ₂/δ₁ は m=12 の 0.766 → m=45 の 0.163 と減少
  （近似式 45·N₆/(N₅·m) と整合）。

### 成長の観察（経験的・条件付き。全称主張ではない）

- **N₅(m)/m² は m=27..45 で 1.28–1.33 の台地**（N₅/m³ は単調減少
  0.0475→0.0294）。N₆/N₅ は 0.152–0.173 で安定。
- 閉形式から δ₁ ~ 576·(N₅/m²)/m³。N₅=Θ(m²) なら **δ₁=Θ(1/m³)**
  （δ₁·m³ は m=6..45 で 702–829 の狭い帯）。N₆=Θ(m²) なら
  δ₂[t=4]=Θ(1/m⁴)・δ₂[t=0]≤δ₁²/2=Θ(1/m⁶) より δ₂/δ₁=Θ(1/m)→0、
  Bonferroni から δ/δ₁→1、**δ=Θ(1/m³)**。
  これは K1671 定理3 の δ_q=O(1/m^{q−3})（q=5 で O(1/m²)）上界より
  漸近的に鋭い。**N₅=Θ(m²) の下界は未解決のまま**（過大主張しない）。
  同キットの円構造定理（K2043）により N₅=Θ(m²) は方程式 2V²=U²+W²+8 の
  解供給 Θ(m) に還元され、実測では解数/m ≈ 0.492 が m=2000 まで
  線形安定（N₅=Θ(m²) の経験的証拠が独立に強化）。

## エピステミック状態

- δ₁・δ₂ の厳密値と構造恒等式・有限 Bonferroni 検査が主張（計算は全 42 点）。
- δ の閉形式ではない。N₅=Θ(m²)・δ₁=Θ(1/m³)・δ/δ₁→1 は条件付き予想。
- 単調性は m=4..60 の有限機関検査。
- m≥12 では行フル個数 = 全極大総数（K0071）。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- K2042 は仮番号（main 反映時に空きを確認して付番）。
