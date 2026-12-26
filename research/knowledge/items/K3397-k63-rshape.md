---
id: K3397
title: "K63-RSHAPE（全称）: type R I4R1（M = 625q・q ≡ 1 mod 12 素数・q ≥ 13）の k=3 クラス 3点幾何の完全決定。π_q = a+bi に対して: (T1) 3つの軌道対 re-gap は (π_q mod 6) で決まる明示的線形形式で 18 | gap(0,2)・18 | gap(2,4)・288 | gap(0,4)（内部形式の mod-6 残差 3/3/0 による）。kx=5 は全 gap 符号反転。(T2) ε 3つ組: b ≡ 0 mod 6 は固定（(1,0)→(1,1,0)、(5,0)→(0,0,1)）、a ≡ 0 mod 6 は自由軌道 O_0 で (0,1)→(ε0,0,0)、(0,5)→(ε0,1,1)、ε0 = 1 ⟺ 24b > 7a [(0,1)] / ⟺ 7a > 24b [(0,5)]（規則が rep で逆・等号 7a=24b は q = 625t² を強制し不可能・閾値 24/7 は π5⁴ = −7+24i の係数比）。(T3) 生き残りは u·π5^x π5c^y π_q^ε と確定分解され、ペア G = 5^(min x + min y)·q^[同 ε]、三重 Gt = 5^(全 min)·q^[全同 ε]（UFD・gcd(π5^i, π5c^j) = 1）。値域: b≡0 は (25q, 625, 25; 25) 固定、a≡0 は ε0 で (25, 625, 25q; 25) か (25q, q, 25q; q)（(0,5) は鏡像）。新値 G(0,4) = q・Gt = q が a≡0・ε0=0 で出現。G は kx 非依存。(T4) im-gap も明示形式（b≡0: 6|4a−3b|/8|4b−3a|/14b、a≡0: 6|3a−4b| 常時 + ε0 で 8|3b−4a|/14a か 6(3a+4b)/48b）。K3349 の後に閉形式化が残っていた最後のケース（type R non-fam1・Dx=0）を含め type R 全体を決定"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- orbit-structure
aliases:
- K63-RSHAPE (proved, universal): for type-R I4R1 (M = 625q, q = 1 mod 12 prime, q >= 13; type R iff pi_q mod 6 in {(1,0),(5,0),(0,1),(0,5)}, K3347), each class C_kx (kx in {1,5}) has exactly 3 points, one per passing orbit O_0, O_2, O_4. For pi_q = a+bi canonical: (T1) the three pairwise re-gaps are explicit linear forms per residue with divisibility 18 | gap(0,2), 18 | gap(2,4), 288 | gap(0,4) (inner forms are 3, 3, 0 mod 6 on type-R residues); kx=5 negates all signed gaps. (T2) eps-triples: b = 0 mod 6 is FIXED ((1,0) -> (1,1,0), (5,0) -> (0,0,1)); a = 0 mod 6 has free orbit O_0 with (0,1) -> (e0,0,0), (0,5) -> (e0,1,1), where e0 = 1 iff 24b > 7a for (0,1) but iff 7a > 24b for (0,5) (the rule inverts per rep: the eps=1 candidate of O_0 has im form (-7,24) for (0,1) and (7,-24) for (0,5), unit i vs -i); equality 7a = 24b forces q = 625 t^2, impossible; the threshold 24/7 is the coefficient ratio of pi5^4 = -7+24i (same structural phenomenon as K3348's 3/4 from pi5^2 and K3349's 2/11/41/38 from pi5^k). (T3) survivors factor as u * pi5^x pi5c^y pi_q^eps with per-orbit exponent tables; pairwise G = 5^(min x + min y) * q^[same eps], triple Gt = 5^(all min) * q^[all same eps] (UFD, gcd(pi5^i, pi5c^j) = 1); ranges: b=0 mod 6 fixed (25q, 625, 25; 25); a=0 mod 6 gives (25, 625, 25q; 25) or (25q, q, 25q; q) by e0 ((0,5) mirrored); NEW VALUES G(0,4) = q and Gt = q appear for a=0, e0=0; G is kx-independent. (T4) im-gaps are explicit forms (b=0: 6|4a-3b|, 8|4b-3a|, 14b; a=0: ig(2,4) = 6|3a-4b| always, plus 8|3b-4a|/14a or 6(3a+4b)/48b by e0). This closes the last remaining case (type R non-fam1, Dx=0) of the M = 5^K q family classification.
relations:
- type: related
  target: K3347
  note: 軌道レベル完全決定（type R ⟺ 軌道 {0,2,4}・常時 k=3・O1/O2）が本結果の土台
- type: related
  target: K3348
  note: k=2 type M I4R1 の対幾何。閾値 3/4 = π5² と本結果の 24/7 = π5⁴ は同構造（軌道基底の係数比）
- type: related
  target: K3349
  note: I1I5 全体の 3点対幾何。本結果で M = 5^K q ファミリー（K=2..5・type M/R・I4R1/I1I5）の閉形式化が完結
- type: related
  target: K3346
  note: fam1 の形状（前方: fam1 ⟹ Dx=3）。本結果の T5/T6（K3396）が逆方向を閉じる
- type: related
  target: K3354
  note: γ 計数理論との接続（type R ⟺ γ = 0?・G 値と γ の対応）が次課題
- type: related
  target: K3395
  note: 番号衝突解消（2026-12-26 0800z・0745z fastlane による改番）: 0745z fastlane が 07:52Z 台（commit 8ab8a6f2）に K3395-k3pq2kill.md を出版済みだったのに対し、本項目は 07:55:43Z（commit 2172b495）の後着。AGENTS.md 後着改番規約により K3395 → K3397 へ改番（旧 K3395-k63-rshape.md は削除・claim/log/K3396 item の参照は更新済み・kit README 内の旧番号表記は MANIFEST-sha256 整合性のため歴史的記録として残す）
artifacts:
- path: research/experiments/rshape-0645z-20261226/README.md
  role: experiment-report
  note: 定理 T1-T6・領域分岐表・証明骨格・検証設計・次課題
- path: research/experiments/rshape-0645z-20261226/scripts/rshape.py
  role: verification
  note: 検証器（subcase / sweep 2 モード・決定的・stdlib のみ・4 rep × 2 branch 表内蔵）
- path: research/experiments/rshape-0645z-20261226/outputs/subcase.json
  role: data
  note: 有限証明核（10 checks・10 (rep,region,ε0) 領域解析・grounding 最小実例）ALL PASS
- path: research/experiments/rshape-0645z-20261226/outputs/sweep-1000000.json
  role: data
  note: q < 1e6 全 9,760 クラス検証（違反 0・fam1 44 全部 Dx=3/closepair・G04=q 1,778）
- path: research/experiments/rshape-0645z-20261226/outputs/sweep-oos-1600000.json
  role: data
  note: oos q ∈ [1e6, 1.6e6) 全 5,345 クラス（違反 0・fam1 8）
- path: research/experiments/rshape-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-RSHAPE

## 主張

type R I4R1（M = 625q・q ≡ 1 mod 12 素数・q ≥ 13）の各クラス
（kx ∈ {1,5}）は 3点を持ち（軌道 {0,2,4}）、π_q = a+bi に対して:

- **T1** 3つの軌道対 re-gap は明示的線形形式。
  18 | gap(0,2)、18 | gap(2,4)、288 | gap(0,4)。kx=5 で全符号反転。
- **T2** ε 3つ組は b≡0 で固定、a≡0 で自由軌道 O_0 の不等式で決定
  （(0,1): ε0=1 ⟺ 24b>7a、(0,5): ε0=1 ⟺ 7a>24b・規則は rep で逆）。
  等号不可能（q = 625t² を強制）。閾値 24/7 は π5⁴ の係数比。
- **T3** G = 5^(min x + min y)·q^[同 ε]・Gt = 5^(全 min)·q^[全同 ε]。
  b≡0: (25q, 625, 25; 25) 固定。a≡0: ε0 で 2 行（(0,5) は鏡像）。
  **新値 G(0,4) = q・Gt = q**（a≡0・ε0=0）。kx 非依存。
- **T4** im-gap も明示形式（表は kit README・scripts 参照）。

## 検証

subcase（有限核・10 checks・grounding 10 領域の最小実例）ALL PASS・
sweep q<1e6 で 9,760 クラス・oos [1e6, 1.6e6) で 5,345 クラス、
いずれも違反 0・等号 0（計 15,105 クラス）。

## 意義

K3346（fam1）・K3347（軌道）・K3348（k=2 type M）・K3349（I1I5）に続き、
M = 5^K q ファミリーで閉形式化が残っていた最後のケース
（I4R1 k=3 type R non-fam1・Dx=0）を決定し、ファミリー全体の
3点対幾何の閉形式化を完結。G(0,4)=q・Gt=q は gcd ノルムに q の
素因数が残る初例。
