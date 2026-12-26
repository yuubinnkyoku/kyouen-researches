successfully downloaded text file (SHA: e3ec06cbb43f029fee9c9ae25d7bf3f6c5cfe254)---
id: K3343
title: "K63-CLOSE-PAIR-GOOD（全称・t=b 例外つき）: fam1 形式 M=(t²+9)(b²+9)（t,b 偶・3∤tb・INERT-FREE）で t≠b なら close pair の両ペア {w1,w̄1},{w2,w̄2} は good（S₁=3(ε₃b+ε'₃t), S₂=3(ε₃b−ε'₃t) は 6 の倍数・A₁,A₂ ≡ 3−tb (mod 6) が kx ≡ 3−tb のクラスの合同条件を満たす）で、同クラスに生 A-gap 18 の点対が存在し k≥2。t=b では S=0 側が実数（±G）になり bad（随伴元の S 座標 ∈ {0,±A} で A ≡ kx は奇ゆえ 6|S 不成立）、g² 側のみ good。fam1 k=3 センサス ≤10⁹（独立Python第3経路・14870/14870 の t≠b が A-gap 18 点対を持ち k≥2・k=1 23件と無対36件はすべて t=b・config⟺Dx 完全全単射 adj⟺Dx=3 417/417・Dx=3 ⟹ G I 型 417/417・I4|R1 と I5|I1 は全て Dx=3・I1|I1|R2 と R2|I1 は皆無）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- kernel-shape
aliases:
- K63-CLOSE-PAIR-GOOD (proved, universal, with t=b exception): fam1 M=(t^2+9)(b^2+9), t,b even >=2, 3!|tb, INERT-FREE. Close pair w1=g*alpha=(9e3e3'-tb)+3(e3b+e3't)i, w2=-g*conj(alpha)=(-9e3e3'-tb)+3(e3b-e3't)i (Family I; Family R symmetric), |A1-A2|=18. (P1) 6|S1,S2 (b,t even). (P2) A1=A=9e3e3'-tb = 3-tb, A2=-9e3e3'-tb = 3-tb (mod 6), and 3!|tb makes kx=3-tb odd, so both A-coords satisfy the class congruence A=kx (mod 6) of the kx=3-tb class: both points land in ONE class. (P3) S!=0 => pair {w,wbar} yields a class point (good) by the K3332 goodness<->point correspondence. (P4) S=0 (w real) => associates have S-coord in {0,+-A}, A=kx odd mod 6, no point (bad). (P5) S1=0 iff e3b=-e3't iff t=b; S2=0 iff e3b=e3't iff t=b. So t!=b => both pairs good, same-class point pair at raw A-gap 18, k>=2. (P6) w1/w2=-alpha/conj(alpha) is a unit iff b=0 or b^2=9, impossible => distinct pairs. (P7) t=b => exactly one of S1,S2 vanishes per sign choice; the S=0 side is +-G (real, bad), the other (g^2 side, |S|=6t) good. Machine (fam1 full scan, independent 3rd path, deterministic, <=1e9): all 14,870 t!=b candidates have the A-gap-18 pair in the w0x=1 class with k>=2; all 23 k=1 classes and all 36 k>=2 no-pair classes are t=b (M=G^2); 0 of 118 t=b classes (both w0x) have any A-gap-18 pair; k=3 has no t=b. k=3 census 1084 classes @1e9 (368 @1e8, matching the 0541z family-free census): config<->Dx bijection adj<->Dx=3 (417/417 both ways), far<->Dx=0 (244, all G=13 i.e. t=2), w3w3<->Dx=X (368), cc<->Dx=X (55), nocp=w3mid=cppair=0; Dx=3 => G I-type (417/417), R-type G k=3 (277) never adj, mixed-G k=3 = 0; pattern table [non,Dx3]: I4|R1 [0,52], I5|I1 [0,12] all Dx=3, I2|I1|I1 [390,353] mixed, I1|I1|R2 [157,0], R2|I1 [120,0] none (K3335-consistent); squared prime r | G in I2|I1|I1 743/743.
relations:
- type: depends_on
  target: K3339
  note: fam1 形式（M=(t²+9)(b²+9)・close pair の閉形式・A-gap 18）の構造を継承。本補題はその close pair の goodness を t≠b で自動化し、逆方向（fam1+k=3+第3点条件⟹Dx=3）の評価を (pi,qi) 配置のみに帰着させる
- type: depends_on
  target: K3332
  note: goodness ⟺ クラス点対応（k = #good ペア・K3336/K3354 で恒等式検証済み）とクラス点の合同条件（6|S・A≡kx mod 6・S>0）が証明の土台
- type: related
  target: K3354
  note: k=3 分類・パターン表の fam1 側からの再確認。config⟺Dx 全単射（adj⟺Dx=3）は fam1 では完全な形で成立
- type: related
  target: K3335
  note: R2|I1 パターンの皆無（120/120 @1e9）は K3335 の R 型 D_x=3 全称死と整合。Dx=3 ⟹ G I 型（417/417）の理論化は次課題
- type: related
  target: K3338
  note: @10⁸ の Dx=3 センサス（148 件・G 分布・12 反例）と完全一致（独立第3経路による相互検証）
- type: related
  target: K3340
  note: t=b レジーム（M=G²）は 25|M 観察の反例群とは独立な退化構造。k=1・無対クラスのすべてがここに特徴づけられる
artifacts:
- path: research/experiments/famscan-0535z-20261226/README.md
  role: experiment-report
  note: 補題証明全文（P1〜P7）と観察1〜5・検証設計・慣例開示
- path: research/experiments/famscan-0535z-20261226/scripts/famscan.py
  role: computation
  note: fam1 (t,b) 全列挙スキャナ（Cornacchia/Tonelli-Shanks・classPointsRaw 相当・config 分類つき v2）
- path: research/experiments/famscan-0535z-20261226/outputs/famscan-100000000.json
  role: data
  note: @10⁸ 全出力（kdist・k=3 368 クラスの形状+config・t=b 例外リスト）
- path: research/experiments/famscan-0535z-20261226/outputs/famscan-1000000000.json
  role: data
  note: @10⁹ 全出力（k=3 1084 クラス・Dx=3 417・t=b 例外 23+36 件）
- path: research/experiments/famscan-0535z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---

# K63-CLOSE-PAIR-GOOD（K3343・旧仮番号 K3341 から再採番）

## 命題（全称・手証明・t=b 例外つき）

t, b を正の偶数・3∤tb とし、M = (t²+9)(b²+9) を INERT-FREE
（すべての素因数 ≡ 1 mod 4）とする。g = 3ε₃+ti・α = 3ε'₃+bi
（ε₃, ε'₃ ∈ {±1}）とすると K3339 の close pair は

- w1 = gα = (9ε₃ε'₃ − tb) + 3(ε₃b + ε'₃t)i
- w2 = −g·conj(α) = (−9ε₃ε'₃ − tb) + 3(ε₃b − ε'₃t)i

（Family I・|A₁ − A₂| = 18・Family R は対称）。このとき:

1. **t ≠ b**: 両ペア {w1, w̄1}・{w2, w̄2} は good。kx ≡ 3−tb
   (mod 6) のクラスに生 A-gap 18（x-gap 3）の点対が存在し
   **k ≥ 2**。
2. **t = b**: S = 0 側は実数（±G）で bad（点を生まない）。
   g² 側（|S| = 6t）は good。近接構造から A-gap 18 の点対は
   生じない。

## 証明（骨格・全文は kit README）

1. 6 | S₁, S₂（b, t 偶）。
2. A₁ ≡ A₂ ≡ 3−tb (mod 6)（9 ≡ 3・−9 ≡ 3）。3∤tb ⟹ kx 奇
   ⟹ 両 A 座標が kx ≡ 3−tb のクラスの合同条件を満たし
   両点は同一クラスに落ちる。
3. goodness ⟺ 点対応（K3332）より S ≠ 0 ⟹ ペアは点を生む
   （good）。
4. S = 0（実数）なら随伴元の S 座標 ∈ {0, ±A} で A ≡ kx は
   奇ゆえ 6 | S' 不成立 ⟹ 点なし（bad）。
5. S₁ = 0 ⟺ S₂ = 0 ⟺ t = b。よって t ≠ b ⟹ 両ペア good・
   同クラス A-gap 18 の点対。
6. w1/w2 = −α/conj(α) は非単元（b 偶 ≥ 2）⟹ ペア相異 ⟹
   k ≥ 2。
7. t = b では恰一方が S = 0（±G・bad）で他方が good。∎

## 機械観察（有限・決定的・≤ 10⁹・独立第3経路）

- t ≠ b 14,870 件すべて w0x=1 クラスに A-gap 18 の点対
  （k ≥ 2）。k=1 23 件・無対 36 件はすべて t = b（M = G²）。
  t = b 118 クラス（両 w0x）で対を持つもの 0。補題と完全一致。
- k=3 センサス: **config ⟺ Dx 完全全単射**（adj ⟺ Dx=3:
  417/417 両方向・far ⟺ Dx=0: 244・w3w3/cc ⟺ Dx=X・
  nocp/w3mid/cppair 0）。
- **Dx=3 ⟹ G I 型**（417/417）。R 型 G の k=3 は 277 クラス
  すべて Dx≠3（far 244 = G=13 全件 + w3w3 33）。mixed G の
  k=3 は 0 件。
- パターン表: I4|R1 [0,52]・I5|I1 [0,12] は全て Dx=3・
  I2|I1|I1 [390,353] 混在・I1|I1|R2 [157,0]・R2|I1 [120,0]
  は皆無（K3335 整合）。I2|I1|I1 の指数2素数は 743/743 で
  G を割る。

## 限界・次課題

- 観察（有限）を全称に昇格するルート: 「Dx=3 ⟹ G I 型」の
  証明（K3335 の R 型全称死の fam1 側からの再特徴づけ）。
- config⟺Dx 全単射の一般 M への拡張は未調査（本観察は fam1
  のみ）。w3mid=0（w3 は決して x-中間にならない）の証明も
  次課題。
- t = b レジーム（M = G²）の k の理論（kdist {1:46, 2:38,
  4:12, 5:2, 7:18, 13:2} @10⁹・両 w0x）は未特徴づけ。

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施（慣例開示）。
