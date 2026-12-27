---
id: K3549
title: "D4-SLICE LAW (行σ-4の超過位置: 1-freeはk≢σで値flip+終端μ-2値2・has-1 r=1はk≡σ値flip・r=2はk≢σ値2・r>=3はk=1σ偶値2・[2,1^r]はk≢σ最小k・[3,1^r]/[2,2,1^r]清浄) + OFF0-D5補題 (d=5境界点) + D4-REDUCTION (証明済み) + D3含意定理 (証明済み: {D1, D2, D4, OFF0(d4)}⟹K3548主張・K3547/48含意と合わせタワー崩壊 {D4, OFF0(d2,d3,d4)}⟹{D1, D2, D3})・d<=4タワーの残障害がd=5スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D4-SLICE LAW + OFF0-D5 + D4-REDUCTION + D3-IMPLICATION (2026-12-27 1415z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X), r=#1s. D4-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..24, 38,304 pts bad 0): row rho=sigma-4 beyond-sum positions H(sigma+k;X;sigma-4) = base sigma%2, EXCEPT (i) sigma<=4 (row<=0, no C move): constant sigma%2; (ii) all-ones: sigma=4 k=1->1, sigma odd >=5 defect k=3 value 0, sigma even >=6 defects k=1 value 1 and k=5 value 2 (K3509 CF instances, proved); (iii) 1-free: single [m] defects flip at k not congruent sigma up to sigma-5, multi mu>=3 defects flip at k not congruent sigma up to mu-2 with TERMINAL VALUE 2 at k=mu-2 (terminal-2 returns, absent in D3), mu=2 clean except [2,2,2]@6 k=2->1 and [2,2,2,2]@8 k=5->2; (iv) has-1 r=1: defects flip at k CONGRUENT sigma (D3 parity flipped) up to m-3 (single Y, = [m,1] staircase d=4 fragment) / mu(Y)-2 (multi Y), mu(Y)=2 clean except [2,2,1]@5 k=1->0 and [2,2,2,1]@7 k=4->2; (v) has-1 r=2: defects value 2 at k not congruent sigma up to m-3 (single) / T=largest k<=mu(Y) not congruent sigma (multi), except [2,2,1,1]@6 k=3, [3,3,1,1]@8 k=1, [3,2,1,1]@7 clean; (vi) has-1 r>=3: [2,1^r] single defect value 2 at smallest k with k not congruent sigma (k=1 if sigma even, k=2 if sigma odd), [3,1^r] and [2,2,1^r] ALWAYS CLEAN, generic defect value 2 at k=1 iff sigma even. OFF0-D5 LEMMA (conjecture, 1,596 families bad 0; d=1..4 republished): H(sigma;X;sigma-5) = all-ones: 1/0/1 (sigma=1/2/>=3); 1-free: sigma%2 (<=4), sigma odd mu=2->2 mu>=3->1, sigma even mu>=3->1 mu=2->0 (>=5); has-1 r=1: sigma%2 (<=4), 0 (=5), 2 iff sigma odd & mu(Y)=2 else 0 (>=6); r=2: 0 (=4), 2 (=5), 1 (>=6, except [2,2,1,1]@6:0); r>=3: 1 except [3,1^r]->2(sigma%2) and [2,2,1^r]->2(sigma%2). D4-REDUCTION (THEOREM, coordinate classification, V2 8,112 pts): H(sigma+k;X;sigma-4) = mex{ D3_Y(k) (A-children), D2_{X\\1}(k) (B-child), 1 XOR (D5_X(k-1) / off0_d5 (k=1)) }. D3-IMPLICATION (THEOREM, proved by hand 8-class mex analysis; V3 step-rewrite 8,112 steps 0 mismatches vs claim AND engine + independent Python Y4): IF {D1 law (K3546), D2 law (K3547), D4 law, OFF0(d=4)} hold universally THEN the D3-SLICE LAW (K3548) holds universally. TOWER COLLAPSE (with K3547 D1-implication and K3548 D2-implication): {D4 law, OFF0(d=2), OFF0(d=3), OFF0(d=4)} => {D1 law, D2 law, D3 law}. OBSTRUCTION (V4: 8,112 steps 0 mismatches): D4 claim exactly rebuilt from {D3 claims, D2 claims, OFF0(d=5)} + ENGINE d5 values, so the single remaining rung for the d<=4 tower is the d=5 slice (OFF0(d=5) now lawed; missing piece = D5-SLICE LAW at k>=1). Exception chains: D4 exceptions [2,2,1]@5 k1->0 and [2,2,2]@6 k2->1 feed D3 exceptions [2,2,1]@5 k2->2 and [2,2,2]@6 k3->2 through the C-child. MACHINE (verify_d4.js, deterministic, fail-closed): X0 1,248 / V0 38,304 / V1 7,980 / V2 8,112 / V3 8,112 steps / V4 8,112 steps / V5 1,872 / TAMPER 6 variants all detected (45/4/12/2969/4/8); total 57,522 checks bad 0; audit byte-identical sha256 cf09213c...; independent Python xcheck_d4.py (raw recursion, separate code path, independent claim re-implementations): 25,351 checks bad 0 (Y1 3,794 / Y2 1,355 / Y3 3,794 / Y4+Y5 3,794 steps x2 checks each / Y6 1,232); first draft's fake [3,1^r] k=1 defect (sigma even) was caught by direct engine child evaluation ([3,1^13]@16 k=1 is clean 0), fixed to always-clean. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3548
    note: D3-SLICE の次ラング (行σ-4)。D3含意定理により K3547/K3548 の含意と接続し、{D4, OFF0(d2,d3,d4)} ⟹ {D1, D2, D3} のタワー崩壊を確定。K3548 の障害「d=4 スライス」を法則化し、残障害は d=5 に前進
  - type: related
    target: K3547
    note: D2 主張が D3含意定理の供給源。D4 has-1 r=2 の T 則は K3547 D2 の T 則の次ラング版
  - type: related
    target: K3546
    note: D1 主張が D3含意定理の供給源 (B子の評価)
  - type: related
    target: K3509
    note: all-ones 族の D4 全値は CF (proved・全称) のインスタンスとして証明済み
  - type: related
    target: K3513
    note: [m,1] 階段の d=4 断片が D4 r=1 単一 Y 則と一致 (V5 整合検証済み)。ZSTAR 帯端構造との接続は次課題
  - type: related
    target: K3545
    note: empty-fiber lemma が還元と含意証明の部品
  - type: related
    target: K3522
    note: Theorem SZ: has-1 の遠方基本値。行 σ-4 への直接適用は次課題
  - type: related
    target: K3523
    note: Theorem J: 同上 (has-1 基本値の証明昇格)
artifacts:
  - path: research/experiments/d4-slice-1415z-20261227/verify_d4.js
    role: verifier
    note: 主検証器 (X0/V0..V6・TAMPER 6種・fail-closed・決定的)。57,522チェック bad 0・V3/V4 step-rewrite 8,112ステップ mismatch 0
  - path: research/experiments/d4-slice-1415z-20261227/xcheck_d4.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y6全PASS 25,351チェック・2回 byte-identical)
  - path: research/experiments/d4-slice-1415z-20261227/report.md
    role: proof
    note: 正本記録 (法則・補題・還元証明・D3含意の8クラスmex計算・例外連鎖・発見経緯・電池・限界)
  - path: research/experiments/d4-slice-1415z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 cf09213c...)
  - path: research/experiments/d4-slice-1415z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical・sha256 21bf170f...)
  - path: research/experiments/d4-slice-1415z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D4-SLICE LAW + OFF0-D5 + D4還元 + D3含意定理

K3548 が残した次ラング「d=4 スライスの法則化」に答え、D3 を
D1+D2+D4+OFF0(d4) から導く含意定理で d<=3 タワーを崩壊させた。主な内容:

1. **D4-SLICE LAW (予想・s=1..18/k=1..24 完全検証)**: 行 ρ=σ-4 の超過位置は
   - σ<=4: 定数 σ%2 (C手なし)。
   - all-ones: σ=4 は k=1→1。σ奇(>=5) は k=3 のみ 0、σ偶(>=6) は
     k=1→1 と k=5→2 (K3509 CF により証明済み实例)。
   - 1-free: k≢σ・k<=σ-5 (単一) / k<=μ-2 (多重) で flip。
     多重は**終端 k=μ-2 で値2** (D3 で消えていた終端値2が復活)。
     μ=2 清浄 (例外: [2,2,2]@6 k=2、[2,2,2,2]@8 k=5)。
   - has-1 r=1: k≡σ・k<=m-3 (単一Y) / μ(Y)-2 (多重Y) で flip
     (D3 と偶奇が反転)。μ(Y)=2 清浄
     (例外: [2,2,1]@5 k=1→0、[2,2,2,1]@7 k=4→2)。
   - has-1 r=2: k≢σ・k<=m-3 / T で 2
     (例外: [2,2,1,1]@6 k=3、[3,3,1,1]@8 k=1、[3,2,1,1]@7 清浄)。
   - has-1 r>=3: [2,1^r] は k≢σ 最小k のみ 2、[3,1^r] と [2,2,1^r] は
     常に清浄、それ以外は k=1 かつ σ偶 のみ 2。
2. **OFF0-D5 補題 (予想)**: H(σ;X;σ-5) の全族値 (d=1..4 は再検証)。
3. **D4-REDUCTION (定理)**: d4 = mex{子族の D3 点, B子の D2 点,
   1⊕d5(k-1)} (座標分類・V2 で 8,112 点照合)。
4. **D3含意定理 (定理・手証明)**: {D1 law, D2 law, D4 law, OFF0(d=4)} ⟹
   D3 law。8クラスの手mex計算が閉じ、K3547/K3548 の含意と合わせて
   **{D4, OFF0(d=2), OFF0(d=3), OFF0(d=4)} ⟹ {D1, D2, D3}** (タワー崩壊)。
   D4 の小例外 ([2,2,1]@5 k1→0、[2,2,2]@6 k2→1) は C子経由で D3 の例外
   ([2,2,1]@5 k2→2、[2,2,2]@6 k3→2) を正確に供給する。
5. **残障害の精密化 (V4)**: D4 は {D3, D2, OFF0(d=5)} + engine d5 値から
   正確に再構成される。d<=4 タワーの残る唯一のラングは **d=5 スライス**
   (OFF0(d5) は本項で法則化済み、残りは超過 k>=1 の D5 law)。

## 検証

verify_d4.js: 57,522チェック bad 0 (X0 1,248 / V0 38,304 / V1 7,980 /
V2 8,112 / V3・V4 各8,112ステップ mismatch 0 / V5 1,872 / TAMPER 6種全検知)。
audit byte-identical (sha256 cf09213c...)。
xcheck_d4.py: 25,351チェック bad 0 (独立実装・生再帰・2回 byte-identical)。
初期草稿の偽 [3,1^r] k=1 欠陥 (σ偶) は engine による子の直接評価で
検出・修正 ([3,1^13]@16 k=1 は clean 0)。詳細は report.md。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行 (PC 到達不可)。repo へは github_app connector 経由。
