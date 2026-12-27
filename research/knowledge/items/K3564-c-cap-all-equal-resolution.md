---
id: K3564
title: "C-CAP ALL-EQUAL RESOLUTION (r0 |R|>=3 n2=2 のC-cap確定: [3^j,2,2]の「C振動」は振動ではなくσ偶奇（j>=5はj奇→C=2・j偶→C=3、j=11まで確認）、all-equal別式 C=max(j-3,2q-5) は s<=40・j>=4 の25族中17族で反証され廃止、統一式 C=min(σ-13,L(mR)) は40族全測定で単族例外 [3^4,2,2]@16（C=1）のみ外れ他全点一致、cap構造は40族すべて清浄)"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "C-CAP ALL-EQUAL RESOLUTION (2026-12-27 1750z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), Y=X∖1, R=Y∖2, n2=#2s in Y, mR=min(R), base=sigma%2. Class: r0 (1-free) |R|>=3 n2=2, D6 slice points H(sigma+k;X;sigma-6), KMAX=14. REFUTATION (rigorous, exact values from the game definition by raw recursion ported verbatim from xcheck_d6.py): the all-equal special formula C=max(j-3, 2q-5) (claims_d6.js v4, applied to [q^j] j>=4) is FALSE - 17 of the 25 all-equal families with j>=4, q>=3, s<=40 violate it: [3^7]@25 C=2 vs 4, [3^8]@28 C=3 vs 5, [3^9]@31 C=2 vs 6, [3^10]@34 C=3 vs 7, [3^11]@37 C=2 vs 8, [4^7]@32 C=3 vs 4, [4^8]@36 C=3 vs 5, [4^9]@40 C=3 vs 6, [5^5]@29 C=4 vs 5, [5^7]@39 C=4 vs 5, [6^4]@28 C=5 vs 7, [6^5]@34 C=5 vs 7, [6^6]@40 C=5 vs 7, [7^4]@32 C=7 vs 9, [7^5]@39 C=6 vs 9, [8^4]@36 C=7 vs 11, [9^4]@40 C=9 vs 13; it coincided with the unified formula only inside the verified range s<=24 (6 families) - a coincidental fit. RESOLUTION of the K3563 open anomaly: the apparent [3^j,2,2] 'C oscillation' 1,2,3,2,3 (j=4..8) is not an oscillation: mR=3 forces L=3 (sigma even) / 2 (sigma odd), sigma=3j+4, so for j>=5 C is pure sigma-parity (j odd -> 2, j even -> 3), confirmed through j=11; the j=4 value C=1 is the single-family exception. REVISED LAW (conjecture, machine-verified 40 families, exact measurement, NOT a universal proof): r0 |R|>=3 n2=2 value 2 exactly at k not congruent sigma with k <= C = min(sigma-13, L(mR)) (L = largest k <= mR with k not congruent sigma), for ALL families (all-equal or not), with the single exception [3^4,2,2]@16 (C=1); reproduces every previously verified value and all 40 new measurements; cap structure clean in all 40 families (k congruent sigma -> base, contiguous 2s at k not congruent sigma up to C, base beyond); j=3 all-equal families [q^3,2,2] q=3..11 (C=0,3,4,5,6,7,8,9,10) and non-all-equal spot checks ([7,6,6]@23 C=6, [8,7,7]@26 C=7, [9,5,5]@23 C=4, [9,8,8]@29 C=8, [7,7,5]@23 C=4, [10,6,6]@26 C=5) all follow the unified formula. STATUS: the refutation is rigorous (finite exact counterexamples); the revised unified formula remains a finite-verification conjecture (s<=40, k<=14; observed C<=10 and mR<=11 so every cap is fully determined within the window). K3563 verification totals (246,120 + 8,076 checks) unaffected: claims_d6.js v4 all-equal branch correct within s<=24, wrong beyond. ADDENDUM (mr3 probe + provable inequality): sigma = sum(R)+4 >= 3mR+4, so sigma-13 >= L(mR) whenever mR>=4 (the sigma-13 term never binds there; pure inequality, no game theory); it is needed only at [3^3,2,2]@13 (C=0) and [4,3,3,2,2]@14 (C=1, measured in the mr3 probe); the sigma=16 mR=3 families [6,3,3,2,2] and [5,4,3,2,2] follow the unified formula (C=3), isolating the C=1 exception to the all-3s family [3^4,2,2]@16. 11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3563
    note: K3563 が記録した未解決異常「[3^j,2,2] all-equal C 式の破綻・j>=9 未測定のC振動」を解決。all-eq 別式を反証して統一式+単族例外に収束させ、K3563 の n2=2 統一C-cap則を全クラス（all-equal 含む）へ拡張確定
  - type: related
    target: K3557
    note: d5-slice（D6含意電池の供給元）。本項は D6 law の1クラスの精密化
artifacts:
  - path: research/experiments/c-cap-alleq-1750z-20261227/measure_c_cap.py
    role: code
    note: 正準測定器 (xcheck_d6.py の生再帰 _g を verbatim 移植・40族 s<=40 KMAX=14・ALL-CLEAN ゲート・sha256 2ef16348...)
  - path: research/experiments/c-cap-alleq-1750z-20261227/output/c-cap-measurements.txt
    role: data
    note: 測定値正本 (40族 vals(k=1..14)・obsC・gen/all-eq 判定・SUMMARY・ALL-CLEAN・sha256 ec1f8d7a...)
  - path: research/experiments/c-cap-alleq-1750z-20261227/report.md
    role: proof
    note: 正本記録 (手法・全40族データ表・反証17族・修正則・限界)
  - path: research/experiments/c-cap-alleq-1750z-20261227/mr3_probe.py
    role: code
    note: 追加プローブ (σ−13項の役割・[3^4]例外の孤立・18族・sha256 c979cae9...)
  - path: research/experiments/c-cap-alleq-1750z-20261227/output/mr3-probe.txt
    role: data
    note: 追加プローブ測定値正本 (18族・struct_ok 18/18・gen_HIT 17/18・sha256 dec5eda2...)
  - path: research/experiments/c-cap-alleq-1750z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# C-CAP ALL-EQUAL RESOLUTION

K3563 が記録したセンサス外異常「[3^j,2,2] の all-equal C 式の破綻
（C: 1,2,3,2,3 と振動か。j>=9 未測定）」を解決した。

1. **振動の正体は σ 偶奇**: [3^j,2,2] は mR=3 なので
   L=mRを超えない最大のk≢σ は σ偶→3・σ奇→2。σ=3j+4 より
   j>=5 では j奇→C=2・j偶→C=3 の純偶奇（j=11 まで確認）。
   j=4 の C=1 は [3^4,2,2]@16 の単族例外。
2. **all-equal別式の反証（厳密）**: C=max(j-3, 2q-5) は j>=4・s<=40 の
   25族中17族で反例（ゲーム定義からの厳密計算値）。
   検証済み範囲 s<=24 の6族では全て一致していたのは偶然の一致。
3. **修正則（予想・40族で機械検証）**: r0 |R|>=3 n2=2 の値2は
   k≢σ・k<=C、C=min(σ-13, L(mR))、all-equal を含む全族で統一、
   単族例外 [3^4,2,2]@16（C=1）のみ。j=3 の [q^3,2,2]（q=3..11）も
   全て統一式どおり。非 all-equal スポットチェック6族も全て一致。
4. **cap構造は40族すべて清浄**: k≡σ→base、k≢σ で k<=C は連続値2、
   k>C は base。

## 追加: σ−13項の役割と [3^4] 例外の孤立 (mr3 probe)

σ=sum(R)+4 >= 3mR+4 より σ−13 >= 3mR−9 であり、mR>=4 では
σ−13 >= L(mR) が純不等式で示ける（σ−13項は発動しない）。
σ−13項が効くのは mR=3・σ∈{13,14} の2族のみ:
[3^3,2,2]@13 C=0・[4,3,3,2,2]@14 C=1（mr3 probe で測定）。
σ=16・mR=3 の [6,3,3,2,2]・[5,4,3,2,2] は C=3（統一式どおり）で、
[3^4,2,2]@16 の C=1 は全3族内で孤立した例外。
mr3 probe: 18族（mR=3中心+mR=4結びつきケース）・KMAX=14・
struct_ok 18/18・gen_HIT 17/18（MISSは既知の[3^4]のみ）。

## 検証

measure_c_cap.py（xcheck_d6.py の生再帰 _g を verbatim 移植）:
40族・s<=40・KMAX=14（観測 C は最大10・mR<=11 なので全 cap は窓内で確定）。
SUMMARY: struct_ok=40/40・gen_HIT=39/40（MISSは[3^4,2,2]@16のみ）・
all-eq_HIT=8/25。ALL-CLEAN（exit 0）。25.9秒・決定的・再実行で出力
byte-identical。

## 限界

- 修正則は有限測定（s<=40・k<=14・40族）に基づく予想であり全称証明ではない。
  反証（all-eq式の17反例）は厳密。
- claims_d6.js v4 の all-eq 分岐は検証範囲 s<=24 では正しく、
  K3563 の検証総量（246,120+8,076チェック）は不変。センサス外では誤り。
- s>=41・k>=15 未測定。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行
（repo checkout なし）・scheduled task 実行（PC 到達不可）・
repo へは github_app connector 経由。
