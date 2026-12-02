---
id: K1548
title: "k=6 P¹ 部分集合安定化群センサスの素数幂拡張（q=8,9,16,25,27,32,49）と S₃ 共役類会計（class-sum 公式、K1547 の素数幂一般化・吸収の q≤49 解決）"
kind: proposition
status: computed
topics: [group-theory, combinatorics, verification]
aliases: [w75, k6-primepower-census, s3-class-sum]
relations:
  - {type: extends, target: K1546, note: "K1546（素数 q=5..41 の k=6 分類）を素数幂 q ∈ {8,9,16,25,27,32,49} に拡張。素数 11 体の独立再現と軌道数・分裂数・型多重集合の完全一致（w73_cross 11/11）。D₁₂/S₄ 分裂則は素数幂でも成立、ただし subfield swallow: 安定化群が部分体で肥大化し S₅ subline（q=25）や D₁₂ subline-minus-pair（q=49）が現れる。"}
  - {type: extends, target: K1547, note: "K1547 の S₃-regular 軌道数閉形式（nH = T/6、nOrb = nExact/2）を素数幂へ一般化。公式は類ごとの会計 total = Σ_c |class_c|·nExact(rep_c)/(|G|/6) に置き換わる（定理 S₃・A'/B'/C'）。K1547 の flavor は τ の分裂性であり素数体では類と一致（q=13 で 364 個の S₃ が 2 類 = 2 フレーバー、各 182、全吸収で寄与 0）。K1547「Absorption (open)」を q ≤ 49 で解決: 吸収軌道の安定化群は S₅ subline（q=25、stab 120）・S₄ 八面体（q=9/13/49、stab 24）・D₁₂（q=13/49、stab 12）と正確に対応。素数幂の S₃-regular 総数 1,0,2,3,4,5,6（q=8,9,16,25,27,32,49）を 8/8 で完全再現。"}
artifacts:
  - {path: research/experiments/w75-k6-primepower-census-20261202/README.md, role: output, note: "結果表（q 別 N_PGL/N_PSL/型分解）・メソッド・開示。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/proof.md, role: proof, note: "全称補題 L1–L4（char 2 の元位数は奇数か 2・対合 unipotent 不動点 1・C₂ 型は 2+2+2 で接点を含まない・C₄/S₄/D₁₂ は char 2 で不成立・subline の集合ごとの安定化群は PGL(2,q0)・char 3 では f₆ = 1 が強制）、有限確定事実 F1–F8、定理 S₃（class-sum）・A'（類ごとの T 閉形式）・B'（自由対合作用）・C'（吸収の特定）、予想 C1（char 2 で C₃ 型不出現）・C2（6-cycle 族の一般形）。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/w74.js, role: verifier, note: "GF(p^n) 多項式剰余環構築、PGL(2,q) 全要素の P¹ 置換列挙（closure = |PGL| 検査つき）、6 点部分集合の colex rank 全数 BFS、軌道ごとの stab 位数・位数プロファイル・part・PSL 帰属、Burnside 独立照合・軌道サイズ総和照合・index-2 分裂補題照合。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/w75_s3classes.js, role: verifier, note: "S₃ 部分群の完全列挙（σ 位数 3 × τ 反転対合の対から生成、closure 検査つき）・共役類分け（G 軌道）・類ごとの size-6 H-軌道と exact（stab 6）/吸収（stab > 6、安定化群位数を記録）・class-sum 寄与。8 体（素数幂 7 + q=13）。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/outputs/w75_s3classes.json, role: output, note: "S₃ 共役類会計 8 体の機械読み取り値（類サイズ・f₃/f₂・nH/nExact/吸収 stab・寄与・census 一致）。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/outputs/w74_census.json, role: output, note: "18 体統合センサス（q 別軌道の stab/part/PSL/代表元/subline 判定）。"}
  - {path: research/experiments/w75-k6-primepower-census-20261202/outputs/w73_cross.txt, role: output, note: "素数 11 体での K1546 出版値との型多重集合照合（11/11 OK）。"}
---

## 命題・範囲

G = PGL(2,q)、P = P¹(F_q)、k = 6。

1. **有限確定事実（全数センサス）**: q ∈ {8, 9, 16, 25, 27, 32, 49} で
   k = 6 の全 6 点部分集合の軌道分解（Burnside 独立照合・
   closure 検査つき）。主要結果: q=8 は 6-homogeneous（全 84 集合が
   S₃-regular 単一軌道）、q=16 は generic（T1）軌道なし、
   q=25 は S₅ subline 軌道（stab 120、PSL 分裂）を持ち
   位数 6 元の 6-cycle はちょうど F₅-subline と一致
   （650×4 = 130×20 = 2600）、q=49 の D₁₂ 軌道は
   F₇-subline∖無順点対（350×28 = 9800）で 6-cycle 族と一致。
2. **全称補題（char 2・証明つき）**: PGL(2,2^n) の元の位数は奇数か 2、
   対合は unipotent で不動点 1、C₂ 型 6 点集合は 2+2+2 で接点を含まない、
   C₄/S₄/D₁₂ 型は出現しない、非分裂 C₅ は 6 点集合を固定しない。
3. **定理 S₃（class-sum、実験的 8/8 検証）**: S₃-regular G-軌道総数は
   Σ_c |class_c|·nExact(rep_c)/(|G|/6)。類は τ の分裂性（f₂ = 2/0）で
   区分され（σ は 3 | q−1 で split、3 | q+1 で nonsplit、char 3 で unipotent、
   char 2 で nonsplit）、|N_G(H)| = 12 より寄与 = nExact/2 で K1547 定理 B
   表記に帰着。char 3 では f₆ = 1 が強制され T = q − 3、
   char 2 nonsplit σ + unipotent τ では T = q − 2。
4. **吸収の特定（K1547 の open gap、q ≤ 49 で解決）**: 吸収 size-6 H-軌道の
   安定化群は S₅（q=25 subline）・S₄（q=9/13/49）・D₁₂（q=13/49）と
   census の過剰安定化軌道と正確に対応。

## 検証体系

closure = |PGL| 毎回検査、Burnside 18/18、軌道サイズ総和 18/18、
index-2 分裂補題 18/18、K1546 外部照合 11/11（独立実装）、
K1541 出版値照合（q=13, 25, 27）、subline test（q=25/49）、
6-cycle 計数恒等式、S₃ class-sum vs census 8/8。