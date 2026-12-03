---
id: K1587
title: "一般 f の素数分類 (f 乗像の分類定理・全称): f ≥ 2 に対し (i) **ブロック素数** (unpinned p で f 乗像 mod p = {1}、σ=+1 ∧ e=1 の unpinned ブロックを許す) = {p 奇: (p−1) | f} — f=2: {3}、f=3: {}、f=4: {3,5}、f=6: {3,7}、(ii) **衝突素数** (f 乗像 = {±1}、両符号の同時喪失 = 衝突を許す) = {p 奇: (p−1)/gcd(f,p−1) = 2} — f=2: {5}、f=3: {3,7}、f=4: {}、f=6: {5,13}、(iii) **−1 非 f 乗** (強制死の存在条件) ⟺ v₂(p−1) ≤ v₂(f) (奇 p・a に依存しない) — 強制死は f 偶数のみ (f=3 の NF₃ の一般化)、(iv) **2-primary**: f = 2^t·u の f 乗像は (Z/2^a)* 上 {1} (a ≤ t+2) / 1+2^{t+2}Z (a ≥ t+3)、slack 深さ t+2 (f=2: 3、f=4: 4、f=6: 3)、(v) **奇 slack 素数**: p | f (奇) で j_p ≤ v_p(f) のブロック深さは v_p(f)+1 に伸びる (f=3/f=6 の 3-slack 深さ 2)。**f=6 予言 (未検証)**: sixth ⊆ QR ∩ cubes により dead₂ ∪ dead₃ ⊆ dead₆ (単調貼り合わせ)、機構は flag₆ (p ≡ 3 (mod 4))・2-slack 深さ 3・3-slack 深さ 2・7-block (A₇ off 単独・7|k 不要 — f=3 の 7 衝突との差)・5/13 衝突 (tw5 = A₅∧B₅ off ∧ 5|k は f=2 と同一、tw13 = A₁₃∧B₁₃ off ∧ 13|k が新規)"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, number-theory, combinatorial-patterns]
aliases: [general-f-prime-classification, block-primes, conflict-primes, f6-prediction]
relations:
  - type: extends
    target: K1586
    note: "w106 (定理 D₄) §7 で f=4 に特化して確立した素数分類 (ブロック {3,5}・衝突なし・−1 可解 ⟺ p ≡ 1 (mod 8)・2-primary 深さ 4) を任意の f ≥ 2 に一般化。f=4 の全ケースが本分類のインスタンス。"
  - type: extends
    target: K1584
    note: "K1584 §7 の対応表 (f=2: 5 衝突・f=3: 7 衝突・キラー slack は f の素因子・強制死は f 偶数のみ) を素数レベルの分類定理として全称化。f=3 の NF₃ (強制死なし) は (iii) の f 奇の場合として帰着。"
  - type: extends
    target: K1581
    note: "f=2 の unpinned ブロック 3 (QR(3)={1})・5 衝突 (QR(5)={±1})・強制死 (p ≡ 3 (mod 4) で −1 非平方)・2-slack 深さ 3 (QR(8)={1}) がそれぞれ (i)(ii)(iii)(iv) の f=2 インスタンス。"
  - type: related
    target: K1574
    note: "−1 の f 乗可解性 (iii) は K1574 定理 S (f=4: p ≡ 1 (mod 8)) と w102 命題 R (f=2: p ≡ 1 (mod 4)) の一般版: x^f ≡ −1 (mod p^a) 可解 ⟺ v₂(p−1) > v₂(f)。"
artifacts:
  - path: research/experiments/w106-f4-death-structure-20261203/proof.md
    role: proof
    note: "§7 (f=2/f=3/f=4 対応表と一般 f の素数分類) に分類定理の証明と f=6 予言を記述。§0 帰結 0.1–0.3 が f=4 インスタンスの証明。"
  - path: research/log/2026-12-03-w106-f4-death-structure.md
    role: log
scope: "奇素数 p と f ≥ 2 に対する f 乗像の分類 (ブロック・衝突・−1 可解性) と 2-primary/奇 slack の深さ公式。素数レベルの分類は全称証明つき。各 f の死の構造への帰着 (D_f のキラー構造・実現性・witness) は f=2/3/4 のみ確定済みで、f=6 は予想。"
evidence: "(1) **ブロック素数 (証明)**: (Z/p)* 巡回 (位数 p−1) の f 乗像の位数は (p−1)/gcd(f,p−1)。単位類のみ (= {1}) ⟺ (p−1) | gcd(f,p−1) ⟺ (p−1) | f。f=2: p−1|2 → {3}、f=3: p−1|3 → なし (p=4 非素数)、f=4: p−1|4 → {3,5}、f=6: p−1|6 → {3,7}。(2) **衝突素数 (証明)**: f 乗像 = 位数 (p−1)/gcd(f,p−1) の唯一部分群。位数 2 ⟺ (p−1)/gcd(f,p−1) = 2、このとき像 = {1,−1} (位数 2 の唯一部分群)。f=4: p≡3 (mod 4) なら gcd=2 で p−1=4 → p=5 は ≡1 (mod 4) で矛盾、p≡1 (mod 4) なら gcd=4 で p−1=8 → p=9 非素数、よって解なし (K1586 帰結 0.2)。f=6: p=5 (4/gcd(6,4)=2)・p=13 (12/gcd(6,12)=2)。(3) **−1 可解性 (証明)**: 巡回 (Z/p^a)* (位数 φ=p^{a−1}(p−1)) で g^{fj} = g^{φ/2} 可解 ⟺ gcd(f,φ) | φ/2。p 部は常に可解 (p^{min(v_p(f),a−1)} | p^{a−1})、2 部が支配的: min(v₂(f),v₂(p−1)) ≤ v₂(p−1)−1 ⟺ v₂(p−1) > v₂(f)。f 奇なら v₂(f)=0 < 1 ≤ v₂(p−1) で常に可解 → 強制死なし (w104 NF₃ の一般化)。(4) **2-primary (証明)**: (Z/2^a)* ≅ C₂×C_{2^{a−2}} (a≥3) の冪指数は 2^{max(1,a−2)}。f = 2^t·u の f 乗像: a ≤ t+2 では冪指数 ≤ 2^t より {1}、a ≥ t+3 では ⟨5^f⟩ = 1+2^{t+2}Z。f=2 (t=1): QR(2^a)={1} (a≤3) ✓、f=4 (t=2): fourth(2^a)={1} (a≤4) ✓ (K1586 §0 と一致)。(5) **奇 slack (証明)**: p | f (奇) のとき (Z/p^a)* の f 乗像 ∩ (1+pZ) = 1+p^{v_p(f)+1}Z、j_p ≤ v_p(f) の pinned ブロック深さは v_p(f)+1 まで伸びる (f=3: cubes(9)={±1}(1+9Z) で 3-slack 深さ 2 = v₃(3)+1、w104 補題 B₃ と一致)。(6) **f=6 予言 (未検証・機構の帰結)**: sixth(M) = (x⁶) = (x²)³ = (x³)² より sixth ⊆ QR ∩ cubes → dead₂ ⟹ dead₆ ∧ dead₃ ⟹ dead₆。分類 (i)–(v) の f=6 値 (blocks {3,7}・conflicts {5,13}・flag 素数 p ≡ 3 (mod 4)・2-slack 深さ 3・3-slack 深さ 2) から D₆ の予想形を導出。"
---

## 定理

f ≥ 2・奇素数 p に対し (Z/p^a)* の f 乗像について:

1. **ブロック素数**: unpinned p で f 乗像 mod p が {1} (単一類) ⟺ **(p−1) | f**。
   このとき σ=+1 ∧ e=1 の unpinned ブロックが可能 (f=2 の 3、f=4 の 3 と 5、f=6 の 3 と 7)。
2. **衝突素数**: f 乗像 = {±1} ⟺ **(p−1)/gcd(f, p−1) = 2**。このとき両符号円筒の
   同時回避不能 (衝突) が可能 (f=2 の 5、f=3 の 3 と 7、f=6 の 5 と 13)。f=4 は解なし。
3. **−1 の可解性**: x^f ≡ −1 (mod p^a) 可解 ⟺ **v₂(p−1) > v₂(f)** (a に依存しない)。
   f 奇なら常に可解 → 強制死 (flag) は存在しない。**強制死は f 偶数のみ**
   (f=2: p ≡ 1 (mod 4)、f=4: p ≡ 1 (mod 8)、f=6: p ≡ 1 (mod 4))。
4. **2-primary 深さ (f 偶数・t ≥ 1)**: f = 2^t·u (u 奇・t ≥ 1) の f 乗像は (Z/2^a)* 上 **{1} (a ≤ t+2) / 1+2^{t+2}Z (a ≥ t+3)**。キラーの 2-slack 深さは t+2 (f=2: 3、f=4: 4、f=6: 3、f=8: 5)。**f 奇数 (t=0) は別扱い**: gcd(f, 2^{a−1}) = 1 のため x^f は (Z/2^a)* 上の全単射で像は全域 (例: cubes(4) = ninth(4) = {±1}) → 2-slack なし (ブロックは e=1 のみ、深さ 1)。f=3 で w104 が実証済み。
5. **奇 slack 素数**: p | f (奇) のとき f 乗像 ∩ (1+pZ) = 1+p^{v_p(f)+1}Z。
   j_p ≤ v_p(f) の pinned ブロック深さは **v_p(f)+1** に伸びる (f=3/f=6 の 3-slack: 深さ 2)。

**f=6 (w107 で機械検証済み)**: sixth(M) ⊆ QR(M) ∩ cubes(M) より dead₂ ∪ dead₃ ⊆ dead₆。
D₆ の予想形: flag₆ (p ≡ 3 (mod 4)) ∨ 2-slack (深さ 3) ∨ 3-slack (深さ 2) ∨
7-block (A₇ off 単独、7 | k 不要 — f=3 の 7 衝突は 7 | k ∧ B₇ off が必要だったが
f=6 では 7 がブロック素数になるため) ∨ 5 衝突 (A₅∧B₅ off ∧ 5|k、f=2 と同一) ∨
13 衝突 (A₁₃∧B₁₃ off ∧ 13|k、新規)。

## 根拠

分類定理 (1)–(5) は巡回群・準巡回群の初等論法による全称証明 (proof.md §7・evidence 参照)。
f=2/3/4 の各インスタンスは K1581 (w102)・K1584 (w104)・K1586 (w106)・K1588 (w107) の機械検証
(k=4..50..160・両側・全違反 0) で独立確認済み。

## 限界・次の課題

- 分類は素数レベル (f 乗像の構造) まで。各 f の D_f (キラー構造・実現性・衝突の
  実現条件・witness) への帰着は f=2/3/4 のみ確定。帰着の一般形 (特に
  「ブロック素数の unpinned キラーは A_p off 単独で成立するか」の一般証明) は未実施。
- f=6 の機械検証は w107 で実施済み (K1588: k=4..50 両側・全違反 0、転移行列で
  dead₂∪dead₃ ⊆ dead₆ を直接確認)。f=8 の機械検証は w108 で実施済み (K1589: k=4..50 両側・全違反 0、
  単調性は全順序チェーン dead₂ ⊊ dead₄ ⊊ dead₈)。次は f=9 (奇 f・ブロックなし・
  衝突 {3,7,19}・flag なし・3-slack 深さ 3・B型可能)。
- 素数レベル分類の d 次元版・r 人対戦版への影響は未検討。
