---
id: K1551
title: "6 点集合の C₃ 型安定化群は存在しない（全素数幂・全標数）: 位数 3 元を安定化群に持つ P¹ 6 点集合は必ず S₃ を含む。w75 予想 C1（char 2）を解決し K1546 定理4（素数体）を全素数幂に拡張"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w78, c3-nonexistence, normalizer-lift]
relations:
  - {type: resolves, target: K1548, note: "w75 予想 C1（char 2 で C₃ 型不出現）を肯定的に解決。予想が予測した『正規化群の鏡映が σ-cycle 系上に誘導する対合作用の分類』を実行した: nonsplit では torus T ≅ C_{q+1} の自由推移的作用の指数づけ L_i のもとで鏡映 ρ は a ↦ s−a と作用し、任意の 2-cycle 対 {i, j} がちょうど 1 個の Tρ-元 c^{i+j−s}ρ で安定化される。split では h = x ↦ ab/x が coset 対を交換（char 2 では unipotent 対合）。"}
  - {type: extends, target: K1546, note: "K1546 定理4（q 素数で C₃ 除外・3+3 集合は反転対合を常に含む）を全素数幂・全標数に拡張。新規に閉じたケース: char 2 両フレーバー（3|q−1 で split・n 偶 / 3|q+1 で nonsplit・n 奇）、char 3（unipotent、h = x ↦ (a+b)−x が F₃ 加法剰余類対を交換）、素数幂一般（位数 3 元の共役類は各 q で 1 つで命題は共役不変、代表の C(m,2) 個の 3-cycle 対の検証で全 (g, S) を被覆）。"}
  - {type: related, target: K1549, note: "S₃-regular 軌道会計の型目録で C₃ が現れないことは有限観測でなく全称必然。定理 D の重量表（S₃:1, S₄:4, D₁₂:1, S₅:10, A₅:0, C₆:0）に C₃ は原理的に不要。char 2 の N_exact 閉形式（定理 E）の型分類の裏付け。"}
artifacts:
  - {path: research/experiments/w78-c3-nonexistence-20261202/proof.md, role: proof, note: "補題1（fixfree 3+3: サイクル長合同論証）、補題2（split 持ち上げ h = ab/x）、補題3（nonsplit 持ち上げ: torus 指数づけと鏡映の対合作用の完全分類）、補題4（char 3 持ち上げ h = (a+b)−x）、補題5（共役簡約: 位数 3 元の共役類は各 q で 1 つ）、定理と系（C1 解決・K1546 拡張・会計との整合）、PSL 備考（stab_PGL ∩ PSL は C₃ になり得る）、k ≠ 6・C₅ との対比。"}
  - {path: research/experiments/w78-c3-nonexistence-20261202/w78.js, role: verifier, note: "LEVEL1: 全数センサス（軌道 BFS + stab 全要素走査、stab位数3軌道ゼロ・各位数3元の 3+3 構造・stab 内反転対合の存在を全置換で照合・二重計数 Σ_S #order3(stab) = #位数3元×C(m,2)・Burnside・軌道数 w75 出版値一致）。LEVEL2: 構成的検証（代表 g₀ の全 3-cycle 対に証明の h を構成し h(S)=S・h²=1・hgh⁻¹=g⁻¹ を照合、nonsplit は F_{q²}=F_q[s] を独立実装、k 別全置換検査）。"}
  - {path: research/experiments/w78-c3-nonexistence-20261202/README.md, role: output, note: "定理要約・検証 2 系統の結果（LEVEL1 18 体全PASS・LEVEL2 122 脚 fails 0・14,371,198 候補）・nonsplit 脚の F_q 誤認識バグの fail-fast 検出と訂正の開示。"}
  - {path: research/experiments/w78-c3-nonexistence-20261202/outputs/, role: output, note: "w78_level1_q*.json（18 体）と w78_level2.jsonl（122 脚）。"}
---

## 命題

q を任意の素数幂、S ⊂ P¹(F_q) を 6 点集合、G = PGL(2,q) とする。

**定理**: Stab_G(S) が位数 3 の元を含むなら、ある位数 3 元 g ∈ Stab(S) と
対合 h ∈ Stab(S)（h² = 1、hgh⁻¹ = g⁻¹）が存在し、⟨g, h⟩ ≅ S₃ ⊆ Stab(S)。
したがって Stab(S) がちょうど C₃ である 6 点集合は存在しない
（全素数幂・全標数）。

## 証明の骨子

1. 位数 3 元 g ∈ PGL(2,q) は unipotent（char 3、不動点 1 + q/3 個の
   3-cycle = F₃ 加法剰余類）、split（3|q−1、不動点 2 + (q−1)/3 個の
   3-cycle = μ₃ 剰余類）、nonsplit（3|q+1、不動点 0 + (q+1)/3 個の
   3-cycle）のいずれか。
2. g-不変 6 点集合は |S ∩ Fix(g)| ≡ 0 mod 3 と |Fix(g)| ≤ 2 から
   必ず 2 つの 3-cycle の和（fixfree 3+3）。
3. 各ケースで明示的な持ち上げ対合 h:
   - split: h = x ↦ ab/x（coset 対 a·μ₃ ∪ b·μ₃ を交換。char 2 では
     unipotent 対合）
   - nonsplit: torus T = F_{q²}^×/F_q^× ≅ C_{q+1} の P¹ 上の自由推移的作用、
     L_i = c^i L₀、鏡映 ρ（Frobenius、ρ(L_a) = L_{s−a}）のもとで
     h = c^{i+j−s}ρ が 2-cycle 対 {X_i, X_j} を交換
   - char 3: h = x ↦ (a+b)−x（F₃ 剰余類対を交換）
4. 位数 3 元の共役類は各 q でちょうど 1 つで、主張は共役で不変。
   代表の C(m,2) 個の 3-cycle 対すべての検証で全 (g, S) 対を被覆。

## 検証

- LEVEL1 全数センサス 18 体（q ≤ 49、全 6 点集合・全安定化群）:
  安定化群位数 3 の軌道ゼロ・位数 3 元を含む軌道は全て stab ≥ 6 で
  3+3 構造かつ stab 内に反転対合（全置換照合）・二重計数一致
  （総 745,088 対）・軌道数は w75 出版値と完全一致。
- LEVEL2 構成的検証 122 脚（char 2: 4..8192、char 3: 9..6561、
  奇素数幂: 3125, 4913, 6859 を含む）: 14,371,198 候補すべて
  fails 0。nonsplit は LEVEL1 と独立な F_{q²}=F_q[s] 実装。

## 意義

- w75 予想 C1 解決（char 2 は nonsplit n 奇・split n 偶の両方で
  構成的に閉じた）。
- w73/w75 の全センサス（素数 11 体 + 素数幂 8 体）で C₃ 型軌道が
  一度も観測されなかったことの全称的説明（観測→定理）。
- K1549 定理 D の重量会計の型目録から C₃ が原理的に除外されたことの
  証明的裏付け。

## 限界・備考

- PSL 軌道の型には主張しない（Stab_PGL(S) ∩ PSL は C₃ になり得る）。
- k = 9 以上の g-不変集合（3-cycle 3 個以上）には 2-cycle 対の議論は
  そのまま適用できない。k = 6 が特異。
- 標準 11×11 空盤・closure class は全時点 UNKNOWN・verdict 不消費。