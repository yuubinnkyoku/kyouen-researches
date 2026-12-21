---
id: K1544
title: "part211（H 内 4 点・方向分割 2+1+1・p0 なし）の G0 軌道の全称完全分類: 厳密不変量 (I1,I2,ν)（K1530 の Θ を ± に潰さず厳密値で使い ν = Θ1Θ2/Δ を追加）の正準類が完全不変量、軌道数閉形式（奇 (q²−1)/4・偶 q(q−1)/2）、対角軌道の安定化群位数 2、w64 の q=9 残差分裂の完全解消"
kind: proposition
status: proved
topics: [geometry, group-theory, verification]
aliases: [w72, part211-classification, refined-triple-invariant]
relations:
  - {type: extends, target: K1536, note: "w64 センサスが open として残した part211 族の完全解決。w64 の sieve key は I = Θ²/Δ を χ 類に潰していたため q=9 で 10 key → 20 軌道の残差分裂（6 グループ）が残っていたが、(I1,I2,ν) 厳密値 + singleton 交換 (I1,I2,ν)→(−I1,−I2,−ν)・pair 点交換 (I1,I2,ν)→(I2,I1,ν) の lex-min 正準化で全 q で完全解消（purity=completeness=true、q∈{2,3,4,5,7,8,9,11,13}・非素体 GF(4)/GF(8)/GF(9) 含む）。w64 出力の part211 行数と全一致。"}
  - {type: related, target: K1530, note: "三点高さ不変量 Θ・I = Θ²/Δ の 4 点文脈への厳密値での再利用。ν = Θ1Θ2/Δ は ν² = I1I2 の『符号付き平方根』で、ラベル対称性の下で well-defined。"}
  - {type: related, target: K1537, note: "part22（ι = ΔhA·ΔhB/D ∈ F_q^×/{±1}）と対になる part211 側の全称分類。part22 が商類で足りたのに対し、part211 は ± で潰すと q=9 で分裂が残り、厳密値 + ν が必要だったという対比。"}
  - {type: related, target: K1531, note: "正準形証明の枠組み（PSL(2,q) 2-推移性 → Heisenberg 核で singleton 高さを 0 → トーラス T ⋊ ⟨w⟩ で残りを分類）は K1531/K1537 と同型の手順。"}
  - {type: related, target: K1539, note: "part4 に続き K1536 residual splits の残る族は part1111 のみ（q≥7 の部分族、K1538 で PSL 帰着）。"}
artifacts:
  - {path: research/experiments/w72-part211-classification-20261202/w72.js, role: verifier, note: "part211 全数 BFS 軌道分解 + refined 不変量 purity/completeness 検証 + w64 key 対応表。全 9 q PASS（q=13 は 14,394,744 集合・42 軌道）"}
  - {path: research/experiments/w72-part211-classification-20261202/proof.md, role: proof, note: "共変補題（Θ・D の λ_因子スケーリング）・ラベル対称性・正準形定理・軌道数・安定化群の全称証明"}
  - {path: research/experiments/w72-part211-classification-20261202/README.md, role: manifest, note: "主張と根拠の区別・数値表（対角/antipodal/非antipodal/退化の内訳）・慣例的開示"}
  - {path: research/experiments/w72-part211-classification-20261202/outputs/out_q9.txt, role: output, note: "q=9: 1,049,760 集合・20 軌道・w64 key 10 groups（6 残差分裂）→ refined key 20 で完全解消・対角 4 軌道の stab=2"}
  - {path: research/experiments/w72-part211-classification-20261202/outputs/out_q13.txt, role: output, note: "最大ケース q=13: 42 軌道（対角 6・antipodal 6・非antipodal 24・退化 6）"}
---

## 内容

H = p0^⊥ 内の part211 4 点集合（同一方向 A に高さ h1 ≠ h2 の
2 点、方向 B, C に singleton 各 1 点、p0 なし、A, B, C 相異なる）
の G0 軌道を、全有限体 F_q に対して完全分類した。

**定理.** Θ_i = h_i·D(BC) + k·D(CA) + m·D(AB)、
Δ = D(AB)D(BC)D(CA) ≠ 0 に対し

  I_i := Θ_i²/Δ,   ν := Θ_1Θ_2/Δ   (ν² = I_1I_2)

とおき、ラベル対称性（singleton 交換 (I1,I2,ν)→(−I1,−I2,−ν)、
pair 点交換 (I1,I2,ν)→(I2,I1,ν)）で lex-min 正準化した triple の
正準類は、part211 集合の G0 軌道の完全不変量である。

**系（軌道数）.**
q 奇数: generic ((q−1)/2)² + 退化 (q−1)/2 = (q²−1)/4。
q 偶数: generic (q−1)(q−2)/2 + 退化 (q−1) = q(q−1)/2。

**系（構造）.**
- 対角 (I1 = I2) は Θ2 = −Θ1 を強制し（Θ の h 係数 D(BC) ≠ 0
  ゆえ Θ1 = Θ2 ⟺ h1 = h2 は禁止）、q 奇数で (q−1)/2 クラス、
  安定化群位数 2（正準形で μ = −1 ∈ T が (a,h,−h) を集合として保存）。
- antipodal multiset {I,−I} は q ≡ 1 (mod 4) にのみ現れ、
  ν の 2 値は neg+swap 関係式 (I,−I,ν) ~ (I,−I,−ν) で同一クラス。
- 非 antipodal multiset は ν の符号で 2 クラスに分裂。
- char 2 では対角・antipodal とも非実現、ν は Frobenius で一意。
- 退化 (Θ_i = 0) は片側のみ可（両側なら 4 点が同一方向の
  相違なる 2 点を含む直線上に載る矛盾）。

**検証.** q ∈ {2,3,4,5,7,8,9,11,13}（GF(4), GF(8), GF(9) 含む）で
part211 全数 BFS（q=13 で 14,394,744 集合・42 軌道）し、
purity・completeness 全 PASS、軌道数・内訳・安定化群が閉形式と
完全一致。K1536 の w64 センサスの part211 行数とも一致。

これにより K1536 の residual splits のうち part211 は解消済みとなり、
K1536 residual splits に残るのは part1111 の部分族（K1538 の
PSL(2,q) 帰着で扱われる範囲）のみ。

## 発見・教訓

- w64 の sieve が I を χ 類に潰した（± を同一視した）ことで q=9 に
  残っていた残差分裂は、χ(Θ) ではなく Θ の厳密値と、その
  「符号付き平方根」ν で解消する。part22（K1537）は F_q^×/{±1} の
  商類 ι で完全だったのと対照的で、4 点の part211 では pair 点の
  2 つの Θ の相対符号が本質的な追加情報になる。
- q=9 の内訳の確認には GF(9) の符号化（a+3b, t² = 2）に沿った
  否定が必要。mod 9 の否定で数えると antipodal の判定がずれる
  （4 ↦ 8 が正しく 4 ↦ 5 は誤り）。
