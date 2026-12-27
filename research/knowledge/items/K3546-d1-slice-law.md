---
id: K3546
title: "D1-SLICE LAW: 行 ρ=σ-1 (和の1つ下の行) の超過位置 H(σ+k;X;σ-1) が min-part 閾値で完全記述される — σ奇は基本1で 1-free 族のみ k奇・k<=μ-1 で 0、σ偶は基本0で {1,2}-free 族のみ k偶・k<=μ-1 で 1、all-ones [1^σ] (σ>=3) のみ k=2 で 2 (s<=14・k<=16 完全検証・予想)。さらに列 (e) の厳密帰約 H(σ+k;X;σ)=mex{(σ+1)%2, 1⊕H(σ+k-1;X;σ-1)} は K3545 から無条件に証明され、D1 law 条件付きで列 (e) の正確な値則 (欠陥=2 は X 1-free/{1,2}-free かつ k≡σ+1 (mod 2) かつ k<=μ) が得られ、K3545 B5 の欠陥数 41/30 を正確に再現"
kind: conjecture
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D1-SLICE LAW + COLUMN-(e) EXACT LAW (2026-12-27 1330z fast lane, machine-verified finite-complete s<=14 k<=16, NOT yet a universal proof; reduction IS proved): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X). D1-SLICE LAW (conjecture): for every family X and k>=1, H(sigma+k;X;sigma-1) = 1 (sigma odd) / 0 (sigma even), EXCEPT (i) sigma odd & X 1-free (mu>=2): value 0 exactly at odd k<=mu-1; (ii) sigma odd & X=[1^sigma], sigma>=3: value 2 at k=2 only (sigma=1 has no C move at row -1, all values 1); (iii) sigma even & X {1,2}-free (mu>=3): value 1 exactly at even k<=mu-1. Unified defect form: k≡sigma (mod 2) and k<=mu-1. Verified 8,112 points s=1..14 all families k=1..16, 0 bad; TAMPER: cutoff removal 220 violations, parity flip 144, threshold mu-1->mu 23. REDUCTION (THEOREM, proved from K3545 only): for k>=2, H(sigma+k;X;sigma) = mex{(sigma+1)%2, 1 XOR H(sigma+k-1;X;sigma-1)} — A/B children of a column-(e) point are FAR-FIELD points of the child sum sigma-1, C child is the d=1 slice. COLUMN-(e) EXACT LAW (conditional on D1): H(sigma+k;X;sigma)=2 iff X 1-free & k even & k<=mu (sigma odd) / X {1,2}-free & k odd & k<=mu (sigma even), else 1/0; this reproduces K3545's B5 defect counts 41 (sigma odd) / 30 (sigma even) EXACTLY (JS count + independent Python engine-side count). Obstruction to proving D1: its C child references the d=2 slice H(sigma+k-1;X;sigma-2), whose structure is richer (e.g. [4,4]@8 has k=1:1, k=3:2); d=2 law is the next target and connects to the window/band program (K3511-K3533) row-(s-2) windows."
relations:
  - type: extends
    target: K3545
    note: 列 (e) の弱主張 (≠0/≠1) を正確な値則へ精密化する土台として K3545 の領域 (c) を使用。帰納 (主張2) は K3545 のみから証明済み
  - type: related
    target: K3540
    note: MASTER/W の骨格と同じ A/B/C 子構造。D1 スライスは K3540 の次課題 (対角法則の外延) の行方向拡張
  - type: related
    target: K3511
    note: d=2 スライス (D1 証明の障害) は行 s-2 の窓構造であり、far-2個数規則・帯プログラムの直接の対象
  - type: related
    target: K3547
    note: D1含意定理 (K3547) により主張1は {D2 law, OFF0(d=2)} に条件付き帰着し、has-1/all-ones 部分は入力が全て既証明のため無条件証明化 (K3547 の系)。K3548 の D2含意定理でさらに {D3 law, OFF0(d=2), OFF0(d=3)} に帰着
artifacts:
  - path: research/experiments/d1-slice-1330z-20261227/verify_d1.js
    role: verifier
    note: 主検証器 (V0-V5・TAMPER 3種・fail-closed・決定的)。20,668チェック bad 0
  - path: research/experiments/d1-slice-1330z-20261227/xcheck_d1.py
    role: verifier
    note: 独立Python生再帰 (claim独立再実装・Y1-Y4全PASS・engine-side 41/30再現)
  - path: research/experiments/d1-slice-1330z-20261227/report.md
    role: proof
    note: 正本記録 (D1 law・帰約証明・列則・発見経緯・電池・限界)
  - path: research/experiments/d1-slice-1330z-20261227/output/audit_d1.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 3e867c7f...)
  - path: research/experiments/d1-slice-1330z-20261227/output/xcheck_d1.txt
    role: data
    note: 独立検証結果正本
  - path: research/experiments/d1-slice-1330z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D1-SLICE LAW + COLUMN-(e) EXACT LAW

K3545 が残した次課題「列 (e) の正確な値法則」に、行 σ-1 (d=1 スライス) の
完全記述で答えた。主な内容:

1. **D1-SLICE LAW (予想・s<=14/k<=16 完全検証)**: 行 ρ=σ-1 の超過位置
   π=σ+k は族の min-part μ で決まる:
   - σ奇: H=1 が基本。1-free 族 (μ>=2) のみ k奇・k<=μ-1 で 0。
     all-ones [1^σ] (σ>=3) のみ k=2 で 2 (σ=1 は行 -1 で C手なし、全て 1)。
   - σ偶: H=0 が基本。{1,2}-free 族 (μ>=3) のみ k偶・k<=μ-1 で 1。
   欠陥の統一形: **k ≡ σ (mod 2) かつ k <= μ-1**。
2. **列 (e) 厳密帰約 (定理)**: k>=2 で
   H(σ+k;X;σ) = mex{ (σ+1)%2, 1⊕H(σ+k-1;X;σ-1) }。
   A/B子 は子和 σ-1 の FAR-FIELD 点 (K3545 (c))、C子 が d=1 スライス。
   これは K3545 だけから手証明できる (帰納不要の直接簡約)。
3. **列 (e) 厳密値則 (D1 条件付き)**: 欠陥 (値2) は
   σ奇: X 1-free・k偶・k<=μ、σ偶: X {1,2}-free・k奇・k<=μ。
   **K3545 B5 の欠陥数 41/30 を正確に再現** (JS・Python 両方)。

## 発見の経緯

族別欠陥プロファイルで、σ奇の k=1 欠陥が 1-free 族のみ (s=11 で 14/14)、
σ偶の k=2 欠陥が {1,2}-free 族のみ、深さが μ-1、[5,5]@10 (k=2,4) と
[7,3]@10 (k=2のみ) の差も min-part で説明できることを確認して法則化。

## 証明状況 (重要な区別)

- 帰納 (主張2): **証明済み** (K3545 の領域分類のみを使用)。
- D1 law (主張1): **予想** (有限完全検証 s<=14・k<=16・TAMPER 3種)。
- 列 (e) 厳密値則 (主張3): D1 law **条件付き** 定理。
- 障害: D1 点の C子 は d=2 スライスを参照し、位置単一帰納で閉じない。
  d=2 の構造 ([4,4]@8 の k=1:1・k=3:2 など) が次標的。
- その後の更新 (2026-12-27 1400z/1500z): K3547 の D1含意定理により has-1/all-ones
  部分は無条件証明済みに昇格 (1-free 部分は 1-free D2 law 条件付き)。
  K3548 の D2含意定理により全体はさらに {D3 law, OFF0(d=2), OFF0(d=3)} に帰着
  (タワー崩壊)。

## 検証

verify_d1.js V0-V5 20,668チェック bad 0 (決定的・audit byte-identical)。
xcheck_d1.py 独立Python 7,761チェック bad 0 (Y4 は engine-side で 41/30
を直接再現)。詳細は report.md。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行 (PC 到達不可)。repo へは github_app connector 経由。
