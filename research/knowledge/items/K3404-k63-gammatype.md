---
id: K3404
title: "K63-GAMMATYPE（全称・M = 5^K q ファミリー）: K3354 の goodness パリティ γ と K3347/K3349 の mod-6 型分類の橋渡し。(B1) R-family（K 偶数・q ≡ 1 mod 12）: γ = [a 偶] ⊕ [3|a] ⊕ ((K/2) mod 2)（π5 は I 型・ℓ=7・Re 偶を代入した直接計算）。type R ⟺ [a 偶]⊕[3|a] = 0（q ≡ 1 mod 12 ⟹ (a²,b²) mod 12 ∈ {(0,1),(1,0),(4,9),(9,4)} の4レジームで完全決定）。(B2) I-family（K 奇数・q ≡ 5 mod 12）: γ = 1 ⊕ [a 偶] ⊕ [ℓ_q ≡ 3 mod 4（K ≡ 1 mod 4）/ ℓ_q ≡ 1 mod 4（K ≡ 3 mod 4）]。8残差で type A/B と γ が完全決定。(B3) 統一形: type R（K 偶）/ type A（K 奇）⟺ γ = ⌊K/2⌋ (mod 2)。(B4) K3354 計数公式の 5^K q 特化（sq=0）: R-family は k(γ=0) = (K+3)/2・k(γ=1) = (K+1)/2（I2R1: type M k=2・type R k=1 シングルトン、I4R1: type R k=3・type M k=2、I6R1: type R k=3・type M k=4、K=8: 5/4）、I-family は γ 非依存で k = (K+1)/2（M=5q: 1、M=125q: 2、I1I5: 3、K=7: 4）。K3354 の表（I4R1:0・I6R1:1・I1I5:0/1・I2R1 は k=3 なし）と完全整合。(B5) K ∈ {1..8}・q < 20000 の全列挙 8,992 クラスで点数予測と一致・両クラス非空・違反 0（独立実装）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- sum-of-two-squares
- gaussian-integers
- goodness
- classification
aliases:
- K63-GAMMATYPE (proved, universal over M = 5^K q): with K3354's goodness parity gamma (gamma = F xor (C/2 mod 2), F = sum e_p [Re(pi_p) even], C = sum_I e_p ell_p + sum_R 2 e_p [ell = 2 mod 4], ell = dlog in GF(9)* base 1+i; faithful port of k63class.js) and the K3347/K3349 mod-6 types of pi_q = a+bi canonical: (B1) R-family (K even, q = 1 mod 12): gamma = [a even] xor [3|a] xor ((K/2) mod 2); type R iff [a even] xor [3|a] = 0 (four-regime proof: q = 1 mod 12 forces (a^2,b^2) mod 12 in {(0,1),(1,0),(4,9),(9,4)} and each regime fixes type and the parity). (B2) I-family (K odd, q = 5 mod 12): gamma = 1 xor [a even] xor ([ell = 3 mod 4] if K = 1 mod 4 else [ell = 1 mod 4]); all 8 residues fix type A/B and gamma. (B3) unified: type R (K even) / type A (K odd) iff gamma = floor(K/2) mod 2 - the K3347/K3349 mod-6 type classification is the shadow of K3354's mod-3/GF(9) parity. (B4) specializing K3354's counting formulas to M = 5^K q (sq = 0 since e_q = 1): R-family k(gamma=0) = (K+3)/2, k(gamma=1) = (K+1)/2 - so I2R1 (M=25q) has type M k=2 and type R k=1 (singleton classes), I4R1 has type R k=3 (K3347) and type M k=2 (K3348), I6R1 has type R k=3 and type M k=4 (prediction, consistent with K3354's I6R1:1), K=8 gives 5/4; I-family k = (K+1)/2 gamma-independent (M=5q: 1, M=125q: 2, I1I5: 3 = K3349, K=7: 4). (B5) brute-force verification: all K in {1..8}, q < 20000, 8992 classes enumerated from scratch, every nonempty class has exactly the predicted point count, both kx in {1,5} classes always nonempty, 0 violations (independent of the K3347/K3349/K3354 code paths).
relations:
- type: depends_on
  target: K3354
  note: γ の定義・計数公式（Case 1/2）を継承し、5^K q ファミリーに特化して型との橋渡しを確立。I4R1:0・I6R1:1・I1I5:0/1 が型構造で説明される
- type: related
  target: K3347
  note: mod-6 型分類（type R/M）・軌道構造が γ の影であることを証明。type R I4R1 k=3 が γ=0 と同値
- type: related
  target: K3348
  note: type M I4R1 k=2 が γ=1 と同値。I2R1 type M（M=25q・k=2）は新しい族構造
- type: related
  target: K3349
  note: I1I5 両型（A/B）k=3 が γ 非依存（Case 1）で説明される
- type: related
  target: K3403
  note: 同一セッション。ETHRESH が軌道ごとの閾値、GAMMATYPE が族レベルの型↔γ 対応。K=6 type R への拡張が次課題
- type: related
  target: K3399
  note: 番号衝突解消（2026-12-26 0815z・0645z fastlane による改番）: w37 round10（commit df177258・08:01:14Z・0745z fastlane commit d6d93aa9 の記録で K3399/K3400 taken by w37 round10）が K3399 を先着使用したのに対し、本項目は 08:07:57Z（commit 258b946f）の後着。AGENTS.md 後着改番規約により K3399 → K3404 へ改番（旧 K3399-k63-gammatype.md は削除・claim/log の参照は更新済み・kit README 内の旧番号表記は MANIFEST-sha256 整合性のため歴史的記録として残す）
artifacts:
- path: research/experiments/gtype-0645z-20261226/README.md
  role: experiment-report
  note: 定理 B1-B5・4レジーム/8残差ケース解析・k 表・検証設計
- path: research/experiments/gtype-0645z-20261226/scripts/gtype.py
  role: verification
  note: 検証器（γ は k63class.js の忠実移植・verify モード・決定的・stdlib のみ）
- path: research/experiments/gtype-0645z-20261226/outputs/gtype-verify.json
  role: data
  note: 7 checks ALL PASS（γ 閉形式 35,904 インスタンス・全列挙 8,992 クラス違反 0）
- path: research/experiments/gtype-0645z-20261226/MANIFEST-sha256
  role: manifest
  note: 上記ファイルの sha256
---
# K63-GAMMATYPE

## 主張

M = 5^K q ファミリーで、K3354 の γ と K3347/K3349 の型は:

- **B1/B2** γ の閉形式（π5 = 2+i・I 型・ℓ=7・Re 偶 を代入）。
- **B3** type R（K 偶）/ type A（K 奇）⟺ γ = ⌊K/2⌋ (mod 2)。
- **B4** k の型別表: I2R1 は type M k=2・type R k=1（シングルトン）、
  I4R1 は type R k=3・type M k=2、I6R1 は type R k=3・type M k=4、
  I-family は k = (K+1)/2（M=5q: 1・M=125q: 2・I1I5: 3・K=7: 4）。
- **B5** 全列挙検証 8,992 クラス違反 0。

## 検証

verify モード 7 checks ALL PASS（γ 閉形式 35,904・ケース解析 4+8・
全列挙 8,992 クラス・両クラス非空・q < 20000・K ∈ {1..8}）。

## 意義

mod-6 型分類（K3347/K3348/K3349）と mod-3 パリティ（K3354）の
統一。I2R1・I6R1・M=5q・M=125q の族構造が新規確定。
K=6 type R（軌道 {0,2,4}・k=3）への K3397 手法拡張が直接的次課題。
