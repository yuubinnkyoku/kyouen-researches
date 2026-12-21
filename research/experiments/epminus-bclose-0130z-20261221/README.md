# epminus-bclose — ep− (b) 全称クローズ（ARM-DOMINANCE + LIFE-REDUCTION）

Session: 0130z 2026-12-21 (fast lane s11・0110z セッションの第 2 成果)。
**K2749 未解決 (b)「死後の内部根不在の全称化」を全称クローズ**。

## 成果

1. **ARM-DOMINANCE** [PROVED・全称・新恒等式]:
   h_lo(k−j−3) − h_lo(j+2) = 2 sin(u/4) sin(π/4−(2j+17/4)u) > 0 (k ≥ 2j+6)。
   MIRROR（K2750・θ_hi 側）の θ_lo 側対応物。右腕は linger より
   長生きできないことの代数的正体（機械残差 3.0e-16・違反 0）。
2. **LIFE-REDUCTION** [PROVED・全称]: k > k_off(j,2) で
   F_j の生存 ⟺ linger r=j+2 の h_lo < 0。GATE（LEFT-GATE+MIRROR）+
   FULL-INTERVAL（単峰性）+ H-LO-STRUCTURE（T_lo > √2/2・両端区間）+
   ARM-DOMINANCE のみで導出。**「家族の最後は常に linger」が全称定理に昇格**
   （K2753 census は [COMPUTED] だった）。
3. **(b)-CLOSE** [PROVED・全称]: 全 j ≥ 0・全 k > k_death(j) で
   ep− 条件付きメンバー不存在。F_j の ep− 生涯は有限区間
   [2j+5, k_death(j)] に含まれ死は永久。追補⑪の有限検証
   （j=0..12・k ≤ 1000）は全称に昇格。
4. **補足**: G_j 因数分解（T_hi − cos((j+2)w−π/4) の完全分解・
   G_j″ ≥ 27/20 の有理数評価・凸性による h_hi 単一交叉の独立再導出）と
   k_off(j,2) ≈ π(2j+3)²/8+1 の経験閉形式（j=1..20 表一致 20/20）。
5. **PAIR-DOMINANCE** [PROVED・全称・s 一般化]: h_lo(k−j−s−1)−h_lo(j+s) =
   2sin(u/4)sin((k−2j−2s−1)u) > 0（s ≥ 2・k ≥ 2j+2s+2）・
   h_hi(k−j−s−1) = h_hi(j+s)（MIRROR 対）⟹ 右メンバー (c=j+s+1) の
   条件付きは左メンバー (s) に従属（59,955 ペア・違反 0）。

## 証明

PROOF.md（補題 A: GATE → B: FULL-INTERVAL → C: H-LO-STRUCTURE →
D: ARM-DOMINANCE → E: LIFE-REDUCTION → F: (b)-CLOSE）。
使用部品はすべて repo 内 PROVED（PHASE-EXACT・edge-sign 全称・LEFT-GATE・
MIRROR・K2749 追補⑥両端単一交叉・K2750 (a) 順序）。

## ファイル

- bclose.js: 検証スクリプト（mode [0]〜[8]・決定的・2 回実行 byte 一致）
- PROOF.md: 手証明とエピステミック状態
- outputs/bclose-results.txt: 最終実行の出力（全 20 チェック OK・違反 0）
- MANIFEST-sha256.txt: ファイルハッシュ

実行: `node bclose.js`（stdout 空・結果は outputs/ へ・約 1 秒）。

## エピステミック状態

PROVED: ARM-DOMINANCE・LIFE-REDUCTION・(b)-CLOSE（全称・初等変形のみ。
j=0 の linger 交叉のみ機械検証 k ≤ 10⁵ + R1 凹性評価の j=0 適用）。
ASYMPTOTIC: k_off/k_death 閉形式（floor(k*) は 20/20）。
11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
