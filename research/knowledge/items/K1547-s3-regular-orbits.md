---
id: K1547
title: "S₃-regular 6点集合軌道の直接計数と2定理（nH 閉形式 T = q+1−f₃ / q−5−f₃、自由対合作用 nOrb = nExact/2、K1546 センサス 9/9 独立再現・q=43:6・q=47:7 予測）"
kind: proposition
status: computed
topics: [group-theory, combinatorics, verification]
aliases: [w74, s3-regular-orbits, s3-nh-closed-form]
relations:
  - {type: extends, target: K1546, note: "K1546 が未解決として残した S₃-regular 軌道数の per-q 値（11:1, 13:0, 17:1, 19:2, 23:3, 29:3, 31:4, 37:4, 41:5）を、部分集合全列挙とコードパスを共有しない N_G(H) 軌道直接計数で 9/9 再現。q=43 → 6、q=47 → 7 はセンサス範囲外の検証可能予測。"}
  - {type: related, target: K1546, note: "吸収構造: nExact = nH − absorbed。D₁₂（6|q−1）の内部 S₃ はフレーバーごとに 6-orbit を吸収する側と 3+3 に割る側があり、K1546 定理4（C₃→S₃ normalizer lifting、3+3 は反転対合を含む）と整合。A₄（q²≡1 mod 16）・S₄（q≡1 mod 8）も吸収源。吸収の閉形式が残課題。"}
artifacts:
  - {path: research/experiments/w74-s3-regular-orbit-formula-20261202/proof.md, role: proof, note: "補題1（regular ⇔ exact size-6 H-orbit: Stab ⊇ H かつ位数等 → Stab = H、忠実可移動で regular、C₆ は S₃ が部分群になり得ないため出現しない）、補題2（不動点事実: 位数3元の f₃、対合 split/nonsplit、H 全体の不動点 f₆ = 0〔τ が Fix(σ) を点別固定なら対角化で σ と可換、τστ⁻¹ = σ² と矛盾〕、H の相異なる対合は不動点を共有しない）、定理A（Möbius 反転で T = (q+1) − 3f₂ − f₃、nonsplit: nH = (q+1−f₃)/6、split: nH = (q−5−f₃)/6、整数性は q mod 6）、定理B（n ∈ N_G(H)∖H が exact orbit を固定すると ⟨H,n⟩ ≤ Stab で位数 ≥12 > 6 と矛盾 → nOrb = nExact/2）、定理C（cross-verification）。"}
  - {path: research/experiments/w74-s3-regular-orbit-formula-20261202/w74.js, role: verifier, note: "PGL(2,q) をスカラーmod 正規化行列で全列挙、σ = x↦1/(1−x) を反転する全対合を split/nonsplit フレーバーに分類、H = ⟨σ,τ⟩ の P¹ 上軌道で size-6 を抽出、全 G 掃引で exact stab（位数ちょうど6）を濾過、N_G(H)（11 q すべて位数12）軌道で割って nOrb。q = 11..47。"}
  - {path: research/experiments/w74-s3-regular-orbit-formula-20261202/outputs/theory_check.txt, role: output, note: "11/11 q で okT・okFree とも true、nH 予測 = 観測、nOrb = nExact/2。"}
  - {path: research/experiments/w74-s3-regular-orbit-formula-20261202/outputs/s3_verify.txt, role: output, note: "初期探索版（flavor 別 nSub/nH/nExact/nOrb/nNorm/same、q=11..41）。"}
  - {path: research/experiments/w74-s3-regular-orbit-formula-20261202/README.md, role: output, note: "結果表（q 別 nH/nExact/nOrb/total と K1546 センサス一致列）、メソッド、開示。"}
---

## 命題・範囲

q を奇素数（q ≠ 3）、G = PGL(2,q)、H ≅ S₃ ≤ G。

1. **定理A（nH 閉形式、全称）**: f₃ = 2 (q ≡ 1 mod 3) / 0 (q ≡ 2 mod 3) とおくと、
   P¹ の H-自明安定化群点数は nonsplit 対合フレーバーで T = q + 1 − f₃、
   split フレーバーで T = q − 5 − f₃。したがって size-6 H-orbit の個数は
   nH = T/6（q mod 6 ごとに整数）。証明: S₃ 部分群格の Möbius 反転
   T = (q+1) − 3f₂ − f₃ + 3f₆、f₆ = 0（H 全体で固定する点は存在しない:
   τ が Fix(σ) を点別固定すれば σ の固有基底で対角、ゆえに σ と可換、
   τστ⁻¹ = σ² に矛盾）、相異なる対合は不動点を共有しない
   （共有点は τ₁τ₂ ∈ ⟨σ⟩ の不動点 → Fix(σ) に帰着し、対合は Fix(σ) を
   固定しない）。q = 11..47 の 11 体で数値検証 11/11。
2. **定理B（自由対合作用、全称）**: exact（Stab 位数ちょうど 6）な
   size-6 H-orbit は N_G(H) ∖ H の元によって必ず別の H-orbit に写る。
   ゆえに N_G(H) の exact orbit 集合への作用はすべて大きさ 2 で
   nOrb = nExact/2。証明: n(O) = O なら ⟨H,n⟩ ≤ Stab_G(O) で位数 ≥ 12 > 6。
   11/11 で検証。N_G(H) = 12 も 11 体すべてで計算的に確認。
3. **定理C（独立交叉検証、計算的）**: 合計 nOrb(split) + nOrb(nonsplit) は
   K1546 センサスの S₃-regular total と q ≤ 41 の 9 体で完全一致
   （1,0,1,2,3,3,4,4,5）。予測: q = 43 → 6、q = 47 → 7
   （w73 センサスの再実行で検証可能）。
4. **補題1（regular = exact size-6 H-orbit、全称）**: Stab_G(S) = H が
   正則 S₃ 作用 ⟺ S は |Stab_G| = 6 を満たす size-6 H-orbit。
   C₆-regular は H-orbit からは生じない（S₃ ≄ ≤ C₆）。

## 残課題（w74 続行）

- 吸収の閉形式: nExact = nH − absorbed。observed absorbed:
  nonsplit 13:2, 17:1, 19:1, 29:3, 31:1, 37:2 / split 23:1, 37:1, 41:2。
  D₁₂（6|q−1）・A₄（q²≡1 mod 16）・S₄（q≡1 mod 8）のオーバーグループ
  勘定が本体。D₁₂ 内部の S₃ は vertex reflection を含む側が 3+3 に割り、
  もう側が hexagon に正則作用（吸収）する。
- q = 43, 47 のセンサス再実行による予測検証。

