---
id: K3548
title: "D3-SLICE LAW (行σ-3の超過位置: 欠陥位置の偶奇はD1と同じk≡σ・値はD2と同じ(σ+1)%2・1-free閾値はμ-2で終端値2なし・has-1 r=1はk≢σで値2・[2,2,1]/[2,2,2]例外) + OFF0-D4補題 (d=4境界点) + D3-REDUCTION (証明済み) + D2含意定理 (証明済み: {D1, D3, OFF0(d3)}⟹K3547主張1・K3547 D1含意と合わせタワー崩壊 {D3, OFF0(d2), OFF0(d3)}⟹{D1, D2}) + [m,1]階段 (全スライスdの一般構造)・d<=3タワーの残障害がd=4スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D3-SLICE LAW + OFF0-D4 + D3-REDUCTION + D2-IMPLICATION + [m,1] STAIRCASE (2026-12-27 1500z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X), r=#1s. D3-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..24, 38,304 pts bad 0): row rho=sigma-3 beyond-sum positions H(sigma+k;X;sigma-3) = base sigma%2, EXCEPT (i) sigma<=3 (row<=0, no C move): constant sigma%2; (ii) all-ones: sigma odd >=5 defect k=4 value 2, sigma even >=4 defect k=2 value 1; (iii) has-1 r=1 (X=Y union {1}): defects value 2 at k NOT congruent sigma (mod 2) up to mu(Y)-1, EXCEPT Y=[2,2] (sigma=5) defect at k=2; (iv) has-1 r>=2: only [2,1^(sigma-2)] with sigma even, defect k=1 value 2, else clean; (v) 1-free: defects value (sigma+1)%2 at k congruent sigma (mod 2) up to T (T=sigma-4 single token, else mu-2), mu=2 clean, EXCEPT [2,2,2]@6 defect k=3 value 2; NO terminal value-2 (unlike D2). Defect parity matches D1 (k=sigma mod 2), defect values match D2, threshold shrinks mu-1 -> mu-2. OFF0-D4 LEMMA (conjecture, 6,384 pts bad 0, d=1..3 republished K3547): H(sigma;X;sigma-4) = all-ones: 1 (sigma=1) / sigma%2 (sigma<=3) / 2(sigma%2) (sigma>=4); 1-free: sigma%2 (sigma<=3) / [sigma odd & mu=2 & |X|>=2 -> 2, else 0]; has-1: sigma%2 (sigma<=3) / [(r=1 or Y=[2]) -> 1, else 2(sigma%2)]. D3-REDUCTION (THEOREM, coordinate classification, V2 8,112 pts): H(sigma+k;X;sigma-3) = mex{ D2_Y(k) (A-children = D2 points of child families), D1_{X\\1}(k) (B-child), 1 XOR (D4_X(k-1) (C-child k>=2) / off0_d4 (k=1)) }. D2-IMPLICATION (THEOREM, proved by hand 8-class mex analysis incl single-token and sigma<=2 boundaries; V3 step-rewrite 8,112 steps 0 holes 0 mismatches + independent Python Y3 3,794 steps): IF {D1 law (K3546), D3 law, OFF0(d=3)} hold universally THEN the D2-SLICE LAW (K3547 claim 1) holds universally. TOWER COLLAPSE (with K3547's D1-IMPLICATION): {D3 law, OFF0(d=2), OFF0(d=3)} => {D1 law, D2 law}. OBSTRUCTION (V4: 8,112 steps 0 mismatches): D3 claim exactly rebuilt from {D2 claims, D1 claims, OFF0(d=4)} + ENGINE d4 values, so the single remaining rung for the d<=3 tower is the d=4 slice. [m,1] STAIRCASE (conjecture, V5 1,664 pts + Python 1,232): X=[m,1] has staircase structure in EVERY slice d: clean if d<=2 or d>m; else defects at k not congruent sigma (d odd) / k congruent sigma (d even), k<=m-d+1, value 2 (d=3) / (sigma+1)%2 (d>=4); holds across negative-row and row-0 boundaries; the d>=4 part is a first fragment of the d=4 slice law. MACHINE (verify_d3.js, deterministic, fail-closed): X0 1,248 / V0 38,304 / V1 6,384 / V2 8,112 / V3 8,112 steps / V4 8,112 steps / V5 1,664 / TAMPER 6 variants all detected (1/122/27/1/838/8); total 55,718 checks bad 0; audit byte-identical sha256 3a69f20d...; independent Python xcheck_d3.py (raw recursion, separate code path, independent claim re-implementations): 13,428 checks bad 0 (Y1 3,794 / Y2 542 / Y3 3,794 / Y4 3,794 / Y5 1,232 / Y6 272); first run detected a Python-side and/or pitfall in the d2_claim terminal expression (JS was correct) and an empty-family crash, both fail-closed. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3547
    note: D2-SLICE の次ラング (行σ-3)。D2含意定理により K3547 D1含意定理と接続し、{D3, OFF0(d2), OFF0(d3)} ⟹ {D1, D2} のタワー崩壊を確定。K3547 の障害「d=3 スライス」を法則化し、残障害は d=4 に前進
  - type: related
    target: K3546
    note: D1 主張・列帰約 (proved)・colHead が D2含意定理の供給源。K3546 item の has-1/all-ones 部分の無条件証明化を本次の統合で item に反映
  - type: related
    target: K3545
    note: empty-fiber lemma・farField・列頭など proved 領域が還元と含意証明の部品
  - type: related
    target: K3509
    note: all-ones 族の D3・OFF0(d=4) 全値は CF (proved・全称) のインスタンス
  - type: related
    target: K3522
    note: Theorem SZ: has-1 の遠方基本値の供給源 (D2 では proved 適用済み。行 σ-3 への直接適用は未確認・次課題)
  - type: related
    target: K3523
    note: Theorem J: 同上 (has-1 基本値)
  - type: related
    target: K3513
    note: [m,1] 階段の d>=4 欠陥と ZSTAR 帯端構造の接続が次課題 (min-part 起源)
artifacts:
  - path: research/experiments/d3-slice-1500z-20261227/verify_d3.js
    role: verifier
    note: 主検証器 (X0/V0..V6・TAMPER 6種・fail-closed・決定的)。55,718チェック bad 0・V3/V4 step-rewrite 8,112ステップ mismatch 0
  - path: research/experiments/d3-slice-1500z-20261227/xcheck_d3.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y6全PASS 13,428チェック・and/or落とし穴と空族クラッシュを検出したfail-closed記録込み)
  - path: research/experiments/d3-slice-1500z-20261227/report.md
    role: proof
    note: 正本記録 (法則・補題・還元証明・D2含意の8クラスmex計算・階段・発見経緯・電池・限界)
  - path: research/experiments/d3-slice-1500z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 3a69f20d...)
  - path: research/experiments/d3-slice-1500z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical)
  - path: research/experiments/d3-slice-1500z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D3-SLICE LAW + OFF0-D4 + D3還元 + D2含意定理

K3547 が残した次ラング「d=3 スライスの法則化」に答え、さらに D2 を
D1+D3 から導く含意定理で d<=2 タワーを崩壊させた。主な内容:

1. **D3-SLICE LAW (予想・s=1..18/k=1..24 完全検証)**: 行 ρ=σ-3 の超過位置は
   - σ<=3: 定数 σ%2 (C手なし)。
   - all-ones: σ奇(>=5) は k=4 のみ 2、σ偶(>=4) は k=2 のみ 1。
   - has-1 r=1: k≢σ かつ k<=μ(Y)-1 で 2 (例外: [2,2,1]@5 は k=2)。
   - has-1 r>=2: [2,1^(σ-2)] (σ偶) のみ k=1 で 2。
   - 1-free: k≡σ かつ k<=T (単一なら σ-4、他は μ-2) で (σ+1)%2。
     μ=2 は清浄 (例外: [2,2,2]@6 は k=3)。終端値2なし。
   欠陥の偶奇は D1 と同じ、値は D2 と同じ、閾値は μ-2 に縮む。
2. **OFF0-D4 補題 (予想)**: H(σ;X;σ-4) の全族値 (d=1..3 は K3547 再検証)。
3. **D3-REDUCTION (定理)**: d3 = mex{子族の D2 点, B子の D1 点, 1⊕d4(k-1)}
   (座標分類・V2 で 8,112 点照合)。
4. **D2含意定理 (定理・手証明)**: {D1 law, D3 law, OFF0(d=3)} ⟹ D2 law。
   8クラスの手mex計算が閉じ、K3547 D1含意定理と合わせて
   **{D3, OFF0(d=2), OFF0(d=3)} ⟹ {D1, D2}** (タワー崩壊)。
5. **残障害の精密化 (V4)**: D3 は {D2, D1, OFF0(d=4)} + engine d4 値から
   正確に再構成される。d<=3 タワーの残る唯一のラングは **d=4 スライス**。
6. **[m,1] 階段 (予想)**: X=[m,1] は全スライス d で階段構造
   (d<=2 か d>m は清浄、d>=3 は k<=m-d+1 の偶奇欠陥)。
   d>=4 部分は d=4 スライス法則の先取りフラグメント。

## 検証

verify_d3.js: 55,718チェック bad 0 (X0 1,248 / V0 38,304 / V1 6,384 /
V2 8,112 / V3・V4 各8,112ステップ mismatch 0 / V5 1,664 / TAMPER 6種全検知)。
audit byte-identical (sha256 3a69f20d...)。
xcheck_d3.py: 13,428チェック bad 0 (独立実装・生再帰・2回 byte-identical)。
Python 初回実行が d2_claim 終端式の and/or 落とし穴を検出 (JS側は正しく
fail-closed が機能した記録)。詳細は report.md。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行 (PC 到達不可)。repo へは github_app connector 経由。
