---
id: K3256-emxen46-supergrid
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, grid, reed-muller, automorphism-group, complete-enumeration, element-order, affine-group, translation-subgroup, supergroup, gcd, classification
aliases: [E_4 x E_n j-dependent translation subgroup, G_n subgroup of Aut E_4 x E_n, Aut E_4 x E_6 exceeds S_4 x S_6, Aut E_4 x E_6 at least 4423680, sum g equals zero membership criterion, E_4 RM(1,2) leak to product side, no 24-cycle in G_6, max order 20 in G_6, supergrid automorphism, E_4xE_6 not cyclic full Aut]
relations:
  - type: resolves-open
    target: K3253
    note: "K3253 の次課題「E_4×E_6 の cyclic 判定（Aut が S_m×S_n を超える候補・最小語 = 列ペアのみで行構造復元不能）」の前半を解決: Aut(E_4×E_6) ⊋ S_4×S_6 を supergroup G_6（位数 4,423,680 ≫ 34,560）の構成的発見で確定。行構造復元不能の正体は E_4 = RM(1,2) のアフィン性が j 依存平行移動 g(j) を吸収すること。cyclic 判定自体は open のまま（G_6 に 24-cycle なしは確定）。"
  - type: related
    target: K3254
    note: "K3254 の open『E_4×E_6・E_6×E_6 の cyclic 判定』の (4,6) 側に G_n 下界を提供。K3254 の n=4 特異性（E_4 = RM(1,2)・偶重量 = アフィン）の積への波及が supergroup の機構。G_4 = 9216 ⊂ AGL(4,2) = 322560 の包含を全 9216 元列挙で回帰確認（n=4 では AG(2,2) ≅ S_4 で τ も含め G_4 が AGL(4,2) に埋まるため目立たない）。"
  - type: related
    target: K3255
    note: "同時刻出版の正方側。K3255 で Aut(E_m×E_m) = (S_m×S_m)⋊C_2（m≠4）が確定したのと対照的に、m=4 を片側に含む非正方 (4,n) では n ≥ 6 で Aut が S_4×S_n を超える。『m=4 例外』が正方では RM 同型に、非正方では supergroup に現れる二面性を記録。"
  - type: related
    target: K3221
    note: "基本設定の (4,6): dim 7・128 語・ヒストグラム {0:1,8:15,12:96,16:15,24:1}・最小類 = 列ペア語 15 個（重量 8）を行側復元不能性込みで確定値として記録。"
  - type: related
    target: K3263
    note: "本項目の open「E_4×E_6 の cyclic 判定（full Aut 未知）」を K3263 CYC-OBS が解決: E_4×E_6 は非 cyclic（Aut-free・重量枚挙子妨害）。G-NO24（G_6 に 24-cycle なし）は full Aut に強化された。|Aut(E_4×E_6)| の完全同定は引き続き open。"
  - type: related
    target: K3273
    note: "本項目の主 open「Aut(E_4×E_6) の完全同定」を K3273 AUT4N-COMPLETE が解決: n ≥ 6 偶で Aut(E_4×E_n) = G_n そのもの（下界 = 上界・差 0）・|Aut(E_4×E_6)| = |G_6| = 4,423,680・n ≥ 8 側の差も 0（|Aut(E_4×E_8)| = |G_8|）。G-NO24 は K3273 COR-NO4N で full Aut・全偶数 n ≥ 6 に拡張（full 4n-cycle なし ⟹ 全偶数 n ≥ 6 で cyclic 不可能）。アフィン性が Aut 超過の必要条件か、にも (4,·) 族で YES（Aut 超過 = アフィン leak 群 G_n のみ）。"
artifacts:
  - research/experiments/emxen46-supergrid-1035z-20261225/README.md
  - research/experiments/emxen46-supergrid-1035z-20261225/scripts/emxen46_supergrid_verify.py
  - research/experiments/emxen46-supergrid-1035z-20261225/outputs/emxen46_supergrid_verify.json
  - research/experiments/emxen46-supergrid-1035z-20261225/outputs/emxen46_supergrid_verify.log
  - research/experiments/emxen-cycobs-1300z-20261225/README.md
  - research/experiments/emxen-cycobs-1300z-20261225/scripts/emxen_cycobs_verify.py
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.json
  - research/experiments/emxen-cycobs-1300z-20261225/outputs/emxen_cycobs_verify.log
open_questions: "[2026-12-25 1825z 更新: 主 open「Aut(E_4×E_6) の完全同定」は K3273 AUT4N-COMPLETE で解決（n ≥ 6 偶で Aut = G_n そのもの・|Aut(E_4×E_6)| = |G_6| = 4,423,680・n ≥ 8 側の full Aut との差も 0・|Aut(E_4×E_8)| = |G_8|）。G-NO24 は K3273 COR-NO4N で全偶数 n ≥ 6 に拡張。「アフィン性が Aut 超過の必要条件か」も (4,·) 族で YES（Aut 超過 = G_n のみ）。残るのは n 奇側 H_n の構造（Σg 自由・|Aut| = 6·4^n·n!・K3273 THM-AUT4N-ODD）と n=4 正方（K3254/K3255 領域）。] [2026-12-25 1300z 更新: E_4×E_6 の cyclic 判定は K3263 で解決（非 cyclic・Aut-free・full Aut に 24-cycle なし）。『m,n ≥ 3 かつ gcd > 1 ⟹ 非 cyclic』予想の (4,6) での判定も K3263 で YES（非 cyclic）。]"
date: 2026-12-25
session: 2026-12-25 1035z fastlane (1300z/1825z update)
---

# E_4×E_n の j 依存平行移動 supergroup: Aut(E_4×E_6) ⊋ S_4×S_6 の確定（K3253/K3254 open の前半解決）

## 主張（proved・全称 + 有限完全アンカー）

1. **G-EMBED（全称・構成的証明）**: 任意の n ≥ 2 に対し
   π(x,j) = (A(x) ⊕ g(j), τ(j))
   （x ∈ Z_4 ≅ F₂²・A ∈ GL(2,2)・g: Z_n → F₂² で Σ_j g(j) = 0
   （F₂² の XOR 総和）・τ ∈ S_n）は Aut(E_4×E_n) に入る。
   **|G_n| = 6·4^(n−1)·n!**（n=4: 9216・n=6: 4,423,680）。
   機構: w = u⊗1 + 1⊗v（u ∈ E_4 = RM(1,2) アフィン u = ℓ⊕b）に対し
   πw の u' 側は ℓ∘A⁻¹⊕b（アフィン保存）、v' 側は
   v'_j = ℓ(A⁻¹g(j)) ⊕ v_{τ⁻¹(j)} で、パリティ Σ_j v'_j =
   ℓ(A⁻¹Σg) ⊕ 0 = 0（Σg = 0）⟹ v' ∈ E_n。**アフィン性が u 側の
   g(j) 依存を分離吸収する**（K3254 の E_4 = RM(1,2) 特異性の
   積側へのリーク）。
2. **G-NEC（全称・n 偶）**: 同形式で Σg ≠ 0 なら π ∉ Aut。
   証明: w = ℓ⊗1（線形 u・v=0）の像の v' 側は奇重量になり、
   n 偶では表現2価性 (u',v') / (u'⊕1_4, v'⊕1_n) の両方が
   v 側奇重量（|v'⊕1_n| = n−|v'| も奇）で E_n 外 ⟹ 像 ∉ C。
   ⟹ (A,g,τ) 族の中では Σg = 0 がちょうど所属条件。
3. **Aut(E_4×E_6) ⊋ S_4×S_6（帰結）**: |G_6| = 6·4⁵·720 =
   4,423,680 ≫ 2·4!·6! = 34,560。**K3253 が予告した
   「Aut が S_m×S_n を超える」の最初の確定例**。
4. **G-NO24（全称）**: G_6 の最大位数は 20・位数 24 の元なし
   ⟹ **G_6 に 24-cycle なし**（G_6 の要素では E_4×E_6 を
   cyclic 化できない）。証明は共役削減: (I,0,σ)π(I,0,σ)⁻¹ =
   (A, g∘σ⁻¹, στσ⁻¹) で位数不変・g は全 Σg=0 写像の上を走るので、
   S_6 共役類代表 11 × A 全 6 × g 全 1024 = 67,584 元の完全位数
   計算が G_6 全体を尽くす。位数 hist {1:1,2:1791,3:2960,4:16640,
   5:256,6:19056,8:6144,10:2304,12:14848,15:2048,20:1536}。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlibのみ・約2.0秒・再実行 byte-identical 2回・
meta.elapsed_sec 以外）が 9 checks ALL PASS:

- (4,4): G_4 全 9216 元 Aut 内・distinct・位数 hist {1:1,2:447,
  3:512,4:3072,6:3072,8:576,12:1536}・16-cycle 0
  （AGL(4,2) = 322560（K3254）との包含整合回帰）。
- (4,6): τ=id 全 6144 元 Aut 内・distinct・最大位数 4。
- (4,6) 必要条件: Σg≠0 の全 18432 組 Aut 外（0/18432）。
- τ≠id サンプル: 36,864/36,864 Aut 内（最大位数 20）・
  必要条件 24,576 組 Aut 外。
- 類代表完全位数解析: 67,584 元・最大 20・位数 24 は 0 個。
- |G_n| 公式 n=2..8: 48, 576, 9216, 184320, 4423680, 123863040,
  3963617280。
- E_4×E_6 文脈データ: dim 7・128 語・{0:1,8:15,12:96,16:15,24:1}・
  最小類 = 重量 8 列ペア 15 個。

## エピステミック状態

G-EMBED・G-NEC は全称証明（構成的計算・アフィン分解）。
G-NO24 は数学的共役削減 + 有限完全列挙の合成で全称。
**[2026-12-25 1300z 更新]** E_4×E_6 の cyclic 判定は K3263
CYC-OBS で解決済み（**非 cyclic**・full Aut に 24-cycle なし・
Aut-free 証明）。Aut(E_4×E_6) の完全同定は open（G_6 は下界のみ）。
**[2026-12-25 1825z 更新]** 完全同定も K3273 で解決
（Aut(E_4×E_n) = G_n・下界 = 上界・差 0）。
n 奇の (4,n) は gcd=1 で CRT-cyclic
（K3225）のため G_n の情報は埋没する（K3221 整合）。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
