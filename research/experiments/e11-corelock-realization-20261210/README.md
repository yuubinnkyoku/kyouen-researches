# e11: コアロック (DEAD3) による neither-orbit 上界の精密化と 507 点レベル検証

date: 2026-12-10
lane: 高速レーン (s11)
status: 完了 (2 回実行・byte-identical, E11_TOTAL_BAD=0)

## 概要

e10 の類モデル (K2028) を入力として、**コアロック補題 (DEAD3)** を導入・適用し、
neither-orbit 上界を 37,932 → **25,052** に精密化した。さらに e3 の 412 window 点と
e2 census 代表点 95 点、計 507 点を類モデルで完全分類し、点レベルで
ロック・DEAD2 補題・neither ⟹ hardFpp を検証した。すべての検査が緑 (BAD=0)。

## 新規成果

### 1. コアロック補題 (DEAD3, 一般補題・紙証明)

分岐 (sign,p,q)、C=p∓q、P=pq、aL=9P±2C²、cL=∓2C²、N′=aL·cL、Δ′=aL·pq。
実現点は (E): aL·w²−pq·r²=cL、X=aL·w、g=gcd(X,r)、M=|N′|/g²、z≡X₁r₁⁻¹ (mod M)、z²≡Δ′ (mod M)。

**補題 (コアロック)**: 素数 p が v_p(aL)>v_p(cL)≥v_p(pq) かつ
(v_p(cL)−v_p(pq)) が偶のとき、実現点の p 成分は常に
j_p=(v_p(cL)−v_p(pq))/2 かつ v_p(z)≥v_p(aL)−j_p。

証明: (E) の p 付値解析。v_p(aL·w²)>v_p(cL) より v_p(pq·r²)=v_p(cL) ちょうど、
ゆえに v_p(r)=(v_p(cL)−v_p(pq))/2 (=j_p)。j_p=min(v_p(X),v_p(r))=v_p(r)、
z=X₁r₁⁻¹ mod M で v_p(X₁)≥v_p(aL)−j_p より v_p(z)≥v_p(aL)−j_p。∎

適用類型 (95 候補分岐で完全特徴づけ):
- **奇コア**: p^V‖aL (V≥2), p∤pq, p∤C ⟹ v_p(cL)=0=v_p(pq) ⟹ j_p=0 ∧ z_p≡0 (mod p^V)。
  生存解 1 個 / S_p=Σ_{i≤V/2}p^i 個、違反類 S_p−1 個が DEAD3。
- **core-2**: C 奇・pq 偶・v₂(pq)=1・A=v₂(aL)≥2 ⟹ v₂(cL)=1=v₂(pq) ⟹ j₂=0 ∧ z₂≡0 (mod 2^A)。
  生存 2 個 (z₂∈{0,2^A} mod 2^{A+1}) / S₂=Σ_{i≤(A+1)/2}2^i。
  (v₂(pq)=2 なら常に A=1 となり適用外であることも確認済み)
- V=1 (奇コア)・A=1 (core-2) は自明 (S_p=1 または生存=全解)。
- 3 単位・2 単位は v_p(aL)≦v_p(cL) のため対象外。

**積構造** (証明済み・kit 検証 60/60): heavy コア成分は σ を持たず type/hard 分類と
独立であるため、ロック違反は type 一様に分布し、分岐ごとに
Δ₃ = hardFpp × (1 − ∏_p s_p/S_p) (s_p=生存数)。

### 2. 上界の精密化

- heavy コア保有分岐: **20/95** (奇コア V≥2: 5²×9, 17², 41² など; core-2 A≥2: 2²×11)
- Δ₃ 総計 (hardFpp ∩ ロック違反): **13,190** クラス
- 上界の内訳: neither ≤ hardFpp − DEAD2 − DEAD3 (DEAD2∩DEAD3 の重複 310 は
  per-branch で排除し、正確な和は **25,052**。単純差 37,932−13,190=24,742 は
  二重引きとなるため不可)
- live クラス (非DEAD・j₂≠t・ロック適合): 73,142 → **45,692**

主要分岐 (hardFpp → boundD3):
neg(17305348,12046613) 4788→114 (41²), pos(301729,60817) 5604→896 (5², D2込み),
pos(577,145) 1296→72 (17²), pos(5473,1) 1716→280 (5²), neg(252601,127513) 360→48 (5²),
pos(1109,857) 564→88 (5²), neg(244,197) 216→36 (5²), pos(53954,5017) 36→4 (2²+5²) など。

### 3. 507 点レベル検証 (412 e3 window 点 + 95 census 代表点)

すべての点で (g,z) を再構成し類モデルの成分に照合:
- z²≡Δ′ (mod M): 412/412。成分 (j_p,z_p) は全て列挙解に一致。
- **コアロック違反: 0/507** (20 heavy 分岐の実現点はすべて j=0 ∧ z≡0 (mod p^vAL))
- **DEAD2 補題 (j₂=t ⟹ 非実現, K2028) 違反: 0/503** (実現点側)
- **neither ⟹ MIXED ∧ hardFpp: 4/4** (e10 上界の理論的前提の点検証)
- realizedHardFpp 列 (e10 S8) を 95/95 再現 (neither window 点の到達 hardFpp 類の
  数え上げで一致: pos(89,17) の 2 類)
- **新規・経験則 (window 内): 実現点 (main/flip/both/census) は hardF も hardFprime も
  hardFpp も持たない (0/503)**。both ⟹ PURE (48/48)。main/flip は MIXED になり得る
  (96 点) が cap-hard 両側にはならない。実現 ↔ hardFpp は window 内で完全分離
  (確証 realized hardFpp 類 = 0、DEAD4 の追加差引きは今のところ無し)。
  これは**全称定理ではなく window 観察**として区別して記録する。

### 4. e10 センサス完全再現 (独立実装による)

bound/DEAD/MIXED/hardF/hardFprime/hardFpp 95/95 分岐一致、総類数 117,170、
hardFpp 39,390、DEAD2 (j₂=t 全 type) 6,054・hardFpp 内 1,458、S14 の 44 分岐
Δ 値・bound 値も全一致。S_p 閉形式 (2単位 4t+1, 奇単位 2k+1, 3単位 6k+4,
コア Σp^i) も全分岐で検証。

## 入力 (sha256 ピン・S0 で照合)

| ファイル | repo 内パス | sha256 |
|---|---|---|
| branches_110.txt | research/experiments/e3-neither-patterns-20261209/scripts/branches_110.txt | e9935149…08dcbc6 |
| e10.log | research/experiments/e10-census-closedform-20261210/output/run1/e10.log | b464a9b9…cc2ea2f8 |
| e3_analysis.log | research/experiments/e3-neither-patterns-20261209/output/run1/e3_analysis.log | 92a3d66c…a3b430 |
| e3_search-1..5.log | 同 output/run1/ | run1 の MANIFEST 参照 |

実行: `node scripts/e11_corelock.js [input_dir]` (input_dir 省略時 ../input)。
出力は決定論的 (2 回実行で byte-identical、run1/run2 参照)。

## 検証の限界・免責

- 本 kit は repo checkout 上ではなくサンドボックスで実行したため、
  check.py / build.py は未実行 (慣例開示)。
- 「実現 ⟹ hardFprime なし」は window 507 点の観察であり証明ではない。
  逆に neither ⟹ hardFpp は K2028 の上界妥当性の前提であり、点検証 4/4 で確認。
- Δ₃ の全称性は補題の紙証明 (上記) + 全 20 heavy 分岐での積構造一致に基づく。
