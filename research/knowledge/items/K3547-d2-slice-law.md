---
id: K3547
title: "D2-SLICE LAW (行σ-2の超過位置: 基本値σ%2反転・1-free欠陥はk≢σ (mod 2)・閾値μ-1以下・終端k=μ-1で値2) + OFFSET-0補題 (位置=和の境界点 d=1,2,3) + D2-REDUCTION (証明済み) + D1含意定理 (証明済み: {D2, OFF0} ⟹ K3546 D1 law・系としてD1のhas-1/all-ones部分が無条件証明化)・d<=2タワーの残障害がd=3スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D2-SLICE LAW + OFFSET-0 + D1-IMPLICATION THEOREM (2026-12-27 1400z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X). D2-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..24, 38,304 pts bad 0): row rho=sigma-2 beyond-sum positions H(sigma+k;X;sigma-2) = base 1 (sigma odd) / 0 (sigma even), EXCEPT (i) all-ones [1^sigma]: sigma odd sigma>=3 k=1 -> 0, sigma even sigma>=4 k=3 -> 2 (sigma=1/2 boundary rows have no C move); (ii) 1-free families: defects at k NOT congruent sigma (mod 2) up to threshold T (T = sigma-3 for single tokens, else the largest k<=mu-1 with k not congruent sigma mod 2), defect value 0 (sigma odd) / 1 (sigma even), EXCEPT value exactly 2 at k=mu-1 (attained iff mu≡sigma (mod 2), the terminal defect). Defect-position parity is OPPOSITE to D1's (K3546); defect values match D1's; the terminal 2 at k=mu-1 is new in D2. has-1 non-all-ones families are clean (published corollary of K3522 SZ + K3523 J; machine-confirmed 28,632 pts). OFFSET-0 LEMMA (conjecture, 4,788 pts bad 0): H(sigma;X;sigma-1)=1 for ALL families (instance of K3545 region (b), proved); H(sigma;X;sigma-2) = 0 (1-free, NEW) / 2(sigma%2) (has-1: K3529 Theorem B instance, proved; all-ones: K3509 CF instance, proved); H(sigma;X;sigma-3) = 1 (1-free, sigma>=3, NEW; [2]@2 row -1 -> 0) / 2(sigma%2) (has-1, NEW) / 0 (all-ones sigma>=2). D2-REDUCTION (THEOREM, proved by coordinate classification, machine-checked 8,112 pts): H(sigma+k;X;sigma-2) = mex{ D1_Y(k) (A-children = D1 points of child families Y), Col_{X\\1}(k) (B-child = column point of X minus its 1), 1 XOR D3_X(k-1) } (C-child; off0_d3 point at k=1). D1-IMPLICATION (THEOREM, proved by hand class analysis over 8 classes incl single-token subcases; machine step-rewrite V3 8,112 steps 0 holes 0 mismatches + independent Python Y3 2,328 steps): IF the D2 law and OFFSET-0(d=2) hold universally THEN the D1-SLICE LAW (K3546 claim 1) holds universally. Proof: strong induction on sigma+k; every option of a D1 point is (a) a column point of a child family, reduced by the K3546 proved column reduction to the child's D1 claim at sigma+k-2, (b) a K3545 (c) FAR-FIELD value (proved), or (c) 1 XOR (D2 claim at sigma+k-1, or off0_d2 at k=1); per-class mex computations close in all 8 classes. COROLLARY (status upgrade of K3546): the has-1 and all-ones classes of the D1 law consume only ALREADY-PROVED inputs (K3523 J(iv), K3522 SZ, K3529 Theorem B/S, K3509 CF, K3545, K3546 column reduction), hence the has-1/all-ones part of K3546's D1-SLICE LAW is UNCONDITIONALLY PROVED; the 1-free part is conditional on the 1-free D2 law. OBSTRUCTION SHARPENED (V4: 8,112 steps 0 mismatches): the D2 claim is exactly rebuilt from {D1 claims, OFFSET-0, proved regions} + ENGINE d3 values, so the single remaining rung for the whole d<=2 tower is the d=3 slice (one rung past K3546's d=2 obstruction). d=3 observations (not claims): has-1 families show alternating patterns ([8,1]@9 121212..., [9,1]@10 20202020..., [1^sigma] 11121111...). MACHINE (verify_d2.js, deterministic, fail-closed): X0 H/Hraw 2,592 / V0 38,304 / V1 4,788 / V2 8,112 / V3 8,112 steps 0 holes 0 mismatches / V4 8,112 / V5 published-agreement 28,632 / TAMPER 5 variants all detected (372/122/76/38/828); total 82,430 bad 0; audit byte-identical sha256 d43cd17f...; independent Python xcheck_d2.py (raw recursion, separate code path, independent claim re-implementations): 12,082 checks bad 0 (Y1 3,794 / Y2 813 / Y3 2,328 / Y4 2,328 / Y5 2,548 / Y6 271). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3546
    note: D1-SLICE の次ラング (行σ-2)。D1含意定理により K3546 主張1 は {D2 law, OFF0} に条件付け帰着し、has-1/all-ones 部分は無条件証明化 (系)。K3546 の障害「d=2 スライス」は本項目で法則化され、残障害は d=3 に前進
  - type: related
    target: K3545
    note: 領域 (b) W (off0 d=1 の供給源)・(c) FAR-FIELD (B子)・(d) 列頭 (A子 k=1)・empty-fiber が還元と含意証明の部品
  - type: related
    target: K3529
    note: Theorem B (row s-2 の R=s 値) が off0_d2 の has-1 値 2(σ%2) を、Theorem S が σ奇側を供給 (proved)。D2 has-1 基本値の遠方部分は Theorem B/J と整合
  - type: related
    target: K3522
    note: Theorem SZ (σ偶 has-1 の D2 基本値 0) の供給源 (proved)
  - type: related
    target: K3523
    note: Theorem J (iv) (σ奇 has-1 の D2 基本値 1) の供給源 (proved)
  - type: related
    target: K3509
    note: all-ones 族の D2・OFF0 全値は CF (proved・全称) のインスタンス
  - type: related
    target: K3513
    note: 1-free min=2 の世界 (ZSTAR 帯) の行 s-2 far 領域。μ-1 終端欠陥は ZSTAR 帯端構造と同じ min-part 起源の可能性 (未接続)
  - type: related
    target: K3548
    note: D2含意定理 (K3548) により本項の主張1は {D1 law, D3 law, OFF0(d=3)} に帰着。K3547+K3548 で d<=2 タワーが {D3, OFF0(d2), OFF0(d3)} に崩壊
artifacts:
  - path: research/experiments/d2-slice-1400z-20261227/verify_d2.js
    role: verifier
    note: 主検証器 (X0/V0..V6・TAMPER 5種・fail-closed・決定的)。82,430チェック bad 0・V3 step-rewrite 8,112ステップ hole 0 mismatch 0
  - path: research/experiments/d2-slice-1400z-20261227/xcheck_d2.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y6全PASS 12,082チェック・Y3がremoveOneバグを検出したfail-closed記録込み)
  - path: research/experiments/d2-slice-1400z-20261227/report.md
    role: proof
    note: 正本記録 (法則・補題・還元証明・D1含意定理の8クラス場合分け・系・電池・限界・次課題)
  - path: research/experiments/d2-slice-1400z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 d43cd17f...)
  - path: research/experiments/d2-slice-1400z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本
  - path: research/experiments/d2-slice-1400z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D2-SLICE LAW + OFFSET-0 + D1含意定理

## 法則 (予想)

行 ρ=σ-2 の超過位置 H(σ+k;X;σ-2):

- **σ奇**: 基本 1。all-ones [1^σ] (σ>=3) は k=1 のみ 0。1-free μ>=3 は
  偶数 k <= T で 0、ただし k=μ-1 で 2。μ=2 は清浄。
- **σ偶**: 基本 0。all-ones [1^σ] (σ>=4) は k=3 のみ 2。1-free μ>=2 は
  奇数 k <= T で 1、ただし k=μ-1 で 2。
- 閾値 T: |X|=1 なら σ-3、|X|>=2 なら μ-1 以下で k≢σ (mod 2) の最大数。
  値2の欠陥は正確に終端 k=μ-1 (μ≡σ のとき)。
- 欠陥位置の偶奇は D1 (K3546) と反転。has-1 非全1族は清浄
  (K3522 SZ + K3523 J の系・既出版)。

## OFFSET-0 補題 (予想)

H(σ;X;σ-1)=1 (全族・K3545 (b) インスタンス)。H(σ;X;σ-2): 1-free→0 (新規) /
has-1→2(σ%2) (K3529 Thm B) / all-ones→2(σ%2) (K3509)。H(σ;X;σ-3):
1-free→1 / has-1→2(σ%2) (新規) / all-ones→0。

## 定理 (証明済み)

1. **D2-REDUCTION**: d2 = mex{子族の D1 点, B子の列点, 1⊕d3(k-1)}
   (座標分類・V2 で 8,112点照合)。
2. **D1含意**: {D2 law, OFF0(d=2)} 全称 ⟹ K3546 D1 law 全称。
   σ+k に関する強帰納・8クラスの場合分け (report に全文)・
   V3 step-rewrite 8,112ステップ hole 0 mismatch 0・独立 Python 2,328ステップ。
   **系: D1 law の has-1/all-ones 部分は入力が全て既証明なので無条件証明済み**
   (K3546 の該当部分は 1-free D2 law 条件付きに精密化)。

## 残障害 (V4)

D2 主張は {D1 主張, OFF0, 既証明領域} + engine d3 値で正確に再構成される
(8,112ステップ mismatch 0)。d<=2 タワーの残る唯一のラングは **d=3 スライス**。
has-1 族は交互パターン ([8,1]@9: 121212…・[9,1]@10: 20202020…・
[1^σ]: 11121111…)。次ターゲット。

## 検証

verify_d2.js: 82,430チェック bad 0 (X0 2,592 / V0 38,304 / V1 4,788 /
V2 8,112 / V3 8,112 / V4 8,112 / V5 28,632 / TAMPER 5種全検知)。
audit byte-identical (sha256 d43cd17f...)。
xcheck_d2.py: 12,082チェック bad 0 (独立実装・生再帰)。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
