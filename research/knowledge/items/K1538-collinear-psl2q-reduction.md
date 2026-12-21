---
id: K1538
title: "共線 k 点族の PSL(2,q) 帰着（定理 R）と P¹ 4 点集合軌道の完全決定（定理 P4）: Λ_k = p0 避け直線上の k 点・k 方向族 ⟷ {(c,D) ∈ F_q²×C(P¹,k)}、Γ-軌道 ⟺ PSL(2,q) k-点軌道・|軌道| = q²·|PSL軌道|・|Stab_Γ| = 2×/1×|Stab_PSL|。PGL 軌道 ⟺ アンハーモニック類、|Stab_PGL| = 24/|類|（補題 C）、分裂判定 Stab ⊆ PSL（指数2補題）、harmonic 分裂 ⟺ q≡1 mod 8〔char 3 の S4 安定化群も込みで全標数統一〕・equianharmonic は存在すれば常に分裂・generic は χ(−λ)=χ((1−λ)/λ)=+1、軌道数閉形式 N_PGL = G+1+e / (q+3)/6 / (q−2+4e)/6・N_PSL = N_PGL+S。K1536 part1111-all-F6 残差分裂の完全解決、K1531 F6 の独立再証明"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w66, collinear-psl-reduction, psl-4set-classification]
relations:
  - {type: resolves, target: K1536, note: "K1536 次候補 (b) を解決。part1111-all-F6（= 本項の Λ_4）の Γ-軌道が PSL(2,q) の P¹ 4 点軌道に完全帰着し、q=7 の残差分裂 2058/686/686 = q²·(42+2×14)、q=8・q=9 の w64 census とも完全一致。類別安定化群は GF(9) の stab 48 = 2·24 の正体も補題 C で説明（char 3 では harmonic 類が 1 元に潰れ S4 が必然）。"}
  - {type: extends, target: K1531, note: "k=3 の帰着は F6 の完全一般化で、『q ≡ 1 mod 4 でちょうど 2 軌道』を S3 ⊆ PSL 判定から独立に再証明（Stab_PGL({0,1,∞}) = S3 の det 類 {1,1,−1,−1,−1,−1} を全 q で機械照合）。"}
  - {type: extends, target: K1530, note: "定理 B・族辞書の延長線上で、共線族の安定化群が古典群 PSL(2,q) に落ちる構造をランク k に上げて全称化。"}
  - {type: related, target: K1527, note: "像位数 q³(q²−1)・kernel = Z(G0)（補題 Z）を Γ の行列模型 {[[A,0],[a,1]]: A∈SL(2,q)} の忠実性検証で再使用。"}
  - {type: extended_by, target: K1541, note: "PGL(2,q) の k-部分集合軌道数 N_k^PGL(q) が全称 Burnside 閉形式化され、定理 R の帰着を通じて p0 避け直線上 k 点族の軌道数が全 k で確定。k=4 は本項の出版閉形式に specialize（14 値機械一致）、k≥5 の PSL 分裂実測値も蓄積。"}
  - {type: related, target: K1537, note: "K1537（part22 完全分類）と本項（part1111-all-F6 完全分類）で K1536 の H 内 residual splits の主要 2 族が全称決定された。残るは part4（q=8,9 特別軌道）・part211（q=9）。"}
artifacts:
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/proof.md, role: proof, note: "定理 R・補題 C・定理 P4・K3 の全称証明（全標数・全素数冪）。harmonic char 3 S4 の説明、equianharmonic 常分裂の巡回論法、指数 2 分裂補題を含む"}
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/w66.js, role: verifier, note: "Λ_k 構成・Γ 全数 BFS（SS sift）・PSL 3/4 点全数軌道分解・類別予測照合・familyScan。q∈{2..13} 全数 ALL OK、q∈{16..41} PSL 専用 ALL OK"}
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/README.md, role: manifest, note: "主張と根拠の区別・数値表（18 q 値）・発見と教訓・慣例的開示・再現方法"}
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/outputs/w66_q7.txt, role: output, note: "q=7: k=4 Γ-軌道 2058/686/686 が w64 census と完全一致。harmonic 不分裂（7≢1 mod 8）+ equianharmonic 分裂"}
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/outputs/w66_q9.txt, role: output, note: "q=9 (char 3): harmonic 類の stab = S4(24)・分裂（9≡1 mod 8）。k=5 軌道 4 個の bijection は outputs/w66_q9_k5.txt"}
  - {path: research/experiments/w66-collinear-psl-reduction-20261202/outputs/w66_q27.txt, role: output, note: "q=27 (char 3, 27≡3 mod 8): harmonic stab S4 ⊄ PSL で不分裂、generic 1 類分裂。N_PGL = (27+3)/6 = 5 の検証"}
---

## 内容

H = p0^⊥ の p0 避け直線上に乗り互いに異なる k 方向を持つ k 点集合族
Λ_k（|Λ_k| = q²·C(q+1,k)）に対する G0 誘導像 Γ（位数 q³(q²−1)）の
軌道分解を、PSL(2,q) の P¹(F_q) への k 元部分集合作用へ帰着させた。

**定理 R（全称）**: Λ_k ⟷ {(c, D): c ∈ F_q², D ∈ C(P¹(F_q), k)}
（p0 避け直線 ℓ_c = {[(v, c·v)]}）、Γ 作用は
(c,D) ↦ ((c+a)A⁻¹, [A]D) で、方向射影の像はちょうど PSL(2,q)。
- Γ-軌道 ⟺ PSL k-点軌道（bijection）
- |Γ-軌道| = q²·|PSL-軌道|
- |Stab_Γ| = 2|Stab_PSL|（奇 q）/ |Stab_PSL|（偶 q）
- k=3 は K1531 F6、k=4 は K1536 part1111-all-F6

**補題 C（全称）**: |Stab_PGL(4点集合)| = 24/|A(λ)|
（A(λ) = 交比のアンハーモニック類の値の集合）。
generic → V4、harmonic → D4（char≠3）/ S4（char 3、
−1 = 2 = 1/2 で類が 1 元に潰れるため 24 が必然。
GF(9)/GF(27) で機械確認、F_5/7/13 では 8）、
equianharmonic → A4、char 2 では harmonic 類は存在しない。

**定理 P4（全称）**:
- PGL 4-点軌道 ⟺ アンハーモニック類。軌道数閉形式:
  奇 q char≠3: N_PGL = (q−5−2e)/6 + 1 + e、char 3: (q+3)/6、
  偶 q: (q−2+4e)/6（e = [3|(q−1)]）。
- 分裂判定: PGL 軌道は PSL 軌道に 1 or 2 個に分裂し、
  2 個 ⟺ Stab_PGL ⊆ PSL（指数 2 補題、全称）。
- harmonic: 分裂 ⟺ q ≡ 1 (mod 8)（全標数で統一。
  char 3 では S4 の生成元の det が ±1 類のみで χ(−1) 判定に帰着）。
- equianharmonic: 奇 q で存在すれば常に分裂（λ が位数 6 →
  −λ が偶数乗で平方; 3-サイクル z↦λ²z+1 の det = λ² も平方）。
- generic: 分裂 ⟺ χ(−λ) = χ((1−λ)/λ) = +1（V4 の二重交換の
  det 類 −λ, −(λ−1)/λ, λ−1 と同値）。この分裂 generic 類の個数
  G_split の閉形式は open。
- N_PSL = N_PGL + [q≡1 mod 8] + e·[odd] + G_split。

**K3**: 三点は PGL 鋭い 3-推移で単一軌道、Stab = S3
（det 類 {1,1,−1,−1,−1,−1}）、分裂 ⟺ q ≡ 1 (mod 4)。
K1531 F6 の 2-軌道則の独立再証明。

## 検証（w66.js、全出力 ALL OK=true）

- q ∈ {2,3,4,5,7,8,9,11,13}: Γ SS 位数一致、Λ_k（k=2..4）
  全数 Γ-軌道分解（bijection・和・サイズ・方向 purity・stab 2×/1×）、
  PSL 3/4 点全数分解と予測照合。q ∈ {3,5} は H 全 4 点走査との
  族一致（familyScan miss=0 extra=0）。k=5 は q ∈ {4,5,7,8,9,11}。
- q ∈ {16,19,23,25,27,29,31,37,41}: PSL 専用モードで P4 照合。
- クロス検証: q=7 Γ k=4 軌道 2058/686/686、q=8 8064、
  q=9 14580 + 2×1215 は w64（K1536）の独立 census と完全一致。
- 補助: harmonic 集合の 24 順序全列挙（dbg6.js）で
  GF(9)/GF(27) stab = 24・F_5/7/13 で 8 を直接確認。

## 限界・開示

- G_split の閉形式なし（各 q は有限計算で決定、18 q 値で照合済み）。
- k ≥ 5 の PSL k-点軌道の類理論は未展開。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・本項は
  k-chain 測定なし・WIN 行裁定は chain owner 待ち。
- check.py / build.py は sandbox に repo 全体が無く未実行
  （K1525/K1527/K1528/K1530/K1531/K1535/K1536 と同じ慣例的開示）。

## 次候補

- (a) k=5 の PSL 5-点軌道分類（bijection は全称成立済み。
  q ∈ {4,...,11} の census は outputs/*_k5.txt。位数論的類理論）。
- (b) K1536 residual splits の残り: part4（q=8,9 特別軌道）・
  part211（q=9）の全称決定。
- (c) H 外点を含む 4 点族（nExt ≥ 1）への拡張。
