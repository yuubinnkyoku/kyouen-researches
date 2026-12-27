---
id: K3557
title: "D5-SLICE LAW (行σ-5の超過位置: all-onesはk=2→0・k=6→2/k=4→1、1-freeはk≡σでflip（単一σ-6・μ-3、[3^(2i+1)]はk=2→2）、μ=2はk≢σ値2（ν2-2）、has-1 r=1はk≢σ flip+終端μ(Y)-2値2、r=2はk≡σ flip（μ(Y)-1）、r>=3は[2,1^r]のみσ奇k=1/σ偶k=3）+ OFF0-D6補題 (d=6境界点・μ=2は「2の個数」と[3,2^j]で決まる) + D5-REDUCTION (証明済み) + D4含意電池 (有限step-rewrite: {D3,D2,D5,OFF0(d5)}⟹D4・d<=4タワー崩壊確定)・d<=5タワーの残障害がd=6スライスに精密化"
kind: theorem
status: machine-verified
topics: [grundy, residual-games]
aliases:
  - "D5-SLICE LAW + OFF0-D6 + D5-REDUCTION + D4-IMPLICATION (2026-12-27 1525z fast lane): kappa=1 residual game H(pi;X;rho), sigma=sum(X), mu=min(X), r=#1s. D5-SLICE LAW (conjecture, machine-verified s=1..18 all 1596 families k=1..30 = 47,880 pts bad 0, PLUS OUT-OF-SAMPLE s=19..24 = 131,484 pts bad 0): row rho=sigma-5 beyond-sum positions H(sigma+k;X;sigma-5) = base sigma%2, EXCEPT (i) sigma<=4: constant base; (ii) all-ones: sigma=5 k=2->0, sigma odd >=7 k=2->0 and k=6->2, sigma even >=6 k=4->1 (K3509 CF proved instance); (iii) 1-free single [m]: m<=6 clean, m>=7 flip at k congruent sigma up to sigma-6; (iv) 1-free mu>=3: flip at k congruent sigma up to mu-3, EXCEPT all-3s odd count [3^(2i+1)]: k=2->2 (plus [3^3]@9 k=4->2), [3^even] clean — the odd-power generalization was DISCOVERED out-of-sample ([3^7]@21 k=2->2) and retrofits [3^3]/[3^5]; (v) 1-free mu=2 (not all-2s): value 2 at k not congruent sigma up to nu2-2 (nu2=second-smallest part), exceptions [3,2,2]@7 k=2->2, [3,3,2]@8 k=1,3->2; (vi) all-2s: [2^3]@6 k=1->1, [2^4]@8 k=4->1, [2^5]@10 k=7->2, j>=6 clean; (vii) has-1 r=1 single Y [m,1]: flip at k not congruent sigma up to m-4 ([5,1]@6 first; = [m,1] staircase d=5 fragment); (viii) has-1 r=1 mu(Y)=2 clean except [3,2,1]@6 k=1->2, [2,2,2,1]@7 k=3->0, [2,2,2,2,1]@9 k=6->2; (ix) has-1 r=1 mu(Y)>=3: flip at k not congruent sigma up to mu(Y)-2 with TERMINAL VALUE 2 at k=mu(Y)-2, exception [3,3,1]@7 k=2->2 beyond bound; (x) has-1 r=2 single [m,1,1]: flip at k congruent sigma up to m-4; (xi) has-1 r=2 multiY: flip at k congruent sigma up to mu(Y)-1, CLEAN exceptions [3,2,1,1]@7 and [3,3,1,1]@8 (also clean in D4 — family-level singularities missed in the first law draft, caught by direct engine re-evaluation), value exceptions [2,2,1,1]@6 k=2->1, [2,2,2,1,1]@8 k=5->2; (xii) has-1 r>=3 single [2,1^r]: sigma odd k=1->flip, sigma even k=3->2, [m,1^r] m>=3 clean; (xiii) has-1 r>=3 multiY clean except [2,2,1,1,1]@7 k=4->2. OFF0-D6 LEMMA (conjecture, s=1..18 bad 0 + out-of-sample s=19..24 bad 0): H(sigma;X;sigma-6) = all-ones: sigma%2 (<=6), 2 (odd >=7), 0 (even); 1-free single: sigma%2 (<=6) else 0; 1-free mu>=3: 2 iff sigma odd & mu=3 else 0; 1-free mu=2: sigma even 1 iff exactly one 2 else 0 (exception [2^3]@6->1), sigma odd 1 iff (exactly one 2 or [3,2^j]) else 2 — the #2s/[3,2^j] structure comes from the OFF0 tower recursing into off0_d7 via the C-child; r=1 single [m,1]: sigma%2 (<=5) else 1; r=1 muY=2: 1 (<=6), 2 iff sigma odd (>=7) else 0; r=1 muY>=3: 1; r=2 single [m,1,1]: 2 (=5) else 0; r=2 multiY: 0 except [3,2,1,1]@7->2; r>=3 single: 2 iff sigma odd & m>=3 else 0; r>=3 multiY: 2 iff sigma odd else 0. D5-REDUCTION (THEOREM, coordinate classification, V2 8,112 pts bad 0): H(sigma+k;X;sigma-5) = mex{ D4_Y(k) (A-children), D3_{X\\1}(k) (B-child), 1 XOR (D6_X(k-1) / off0_d6 (k=1)) }. D4-IMPLICATION (finite step-rewrite battery, NOT yet a hand proof: V3 s=1..14 k=1..16, 8,112 steps, D4 claim = mex{D3 claims, D2 claims, 1 XOR (D5 claim | off0 d5 claim)} with 0 mismatches vs claim AND engine): IF {D3 law (K3548), D2 law (K3547), D5 law, OFF0(d=5)} hold THEN D4 law (K3549) holds; combined with K3547/K3548/K3549 implications this yields {D5 law, OFF0(d=2..5)} => {D1, D2, D3, D4} (d<=4 tower collapse; the D4-implication link is machine-verified over the battery range, the other links as published). OBSTRUCTION (V4: 8,112 steps 0 mismatches): D5 claim exactly rebuilt from {D4 claims, D3 claims, OFF0(d6) claim} + ENGINE d6 values, so the single remaining rung for the d<=5 tower is the d=6 slice (OFF0(d6) now lawed here; missing piece = D6-SLICE LAW at k>=1). Staircase extended: K3548 [m,1] conjecture verified through d=9 (m=2..14, k=1..16, bad 0), d=5 fragment = D5 r=1 single-Y rule. Exception chains: D5 value exceptions [2,2,1,1]@6 k=2->1 and [2,2,2,1,1]@8 k=5->2 sit in the same families as D4 exceptions [2,2,1,1]@6 k=3->2 and [3,3,1,1]@8 k=1->2 (C-child connection); [3,2,1,1]@7 and [3,3,1,1]@8 are clean in BOTH D4 and D5. MACHINE (verify_d5.js, deterministic, fail-closed, per-phase child processes to bound the engine memo heap): X0 1,248 / V0 47,880 / V0x 131,484 (out-of-sample) / V1 9,576 / V1x 5,741 / V2 8,112 / V3+V4 8,112 steps each x2 checks / V5 2,080 / TAMPER 6 variants all detected (3117/11/6/23/4/8); total 238,575 checks bad 0; audit byte-identical sha256 94f8470d...; independent Python xcheck_d5.py (raw recursion from the game definition, claims re-implemented from the report statement): 16,648 checks bad 0 (Y1 8,112 / Y2 1,596 / Y3 3,252 / Y4 3,252 / Y5 208 x2 / Y6 20), byte-identical sha256 d7d72d5a...; the independent implementation CAUGHT two transcription bugs before passing (B-child must remove ONE 1 not all; D2 law T = mu-1 when mu congruent sigma else mu-2 — parity inverted in the first draft), a real exercise of the independent-verification design. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
  - type: extends
    target: K3549
    note: K3549 が残した d<=4 タワーの唯一の残ラング「d=5 スライス（超過 k>=1）」を法則化し、D4含意電池で K3549 の D4 主張を {D3,D2,D5,OFF0(d5)} から再構成。残障害は d=6 に前進
  - type: related
    target: K3548
    note: D3 主張が D4含意の供給源。[m,1] 階段予想を d=9 まで拡張検証し、d=5 断片が D5 r=1 単一Y 則と一致
  - type: related
    target: K3547
    note: D2 主張が D4含意の供給源 (B子の評価)
  - type: related
    target: K3509
    note: all-ones 族の D5 全値は CF (proved・全称) のインスタンスとして証明済み
  - type: related
    target: K3513
    note: [m,1] 階段の d=5 断片が D5 r=1 単一 Y 則と一致 (V5 整合検証済み・d=9 まで拡張)
  - type: related
    target: K3545
    note: empty-fiber lemma が還元の部品
artifacts:
  - path: research/experiments/d5-slice-1525z-20261227/verify_d5.js
    role: verifier
    note: 主検証器 (X0/V0/V0x/V1/V1x/V2..V6・TAMPER 6種・fail-closed・決定的・フェーズ別子プロセス)。238,575チェック bad 0・V3/V4 step-rewrite 8,112ステップ mismatch 0
  - path: research/experiments/d5-slice-1525z-20261227/xcheck_d5.py
    role: verifier
    note: 独立Python生再帰 (主張独立再実装・Y1-Y6全PASS 16,648チェック・2回 byte-identical)。転写バグ2件を検出した実績付き
  - path: research/experiments/d5-slice-1525z-20261227/report.md
    role: proof
    note: 正本記録 (法則・補題・還元・D4含意電池・例外連鎖・アウトオブサンプル一般化の発見経緯・電池・限界)
  - path: research/experiments/d5-slice-1525z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 94f8470d...)
  - path: research/experiments/d5-slice-1525z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本 (2回実行 byte-identical・sha256 d7d72d5a...)
  - path: research/experiments/d5-slice-1525z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# D5-SLICE LAW + OFF0-D6 + D5還元 + D4含意電池

K3549 が残した次ラング「d=5 スライスの法則化」に答え、OFF0(d6) まで
法則化して残障害を d=6 に前進させた。主な内容:

1. **D5-SLICE LAW (予想・s=1..18/k=1..30 + アウトオブサンプル s=19..24)**:
   行 ρ=σ-5 の超過位置は
   - σ<=4: 定数 σ%2。
   - all-ones: σ=5 は k=2→0。σ奇(>=7) は k=2→0・k=6→2。
     σ偶(>=6) は k=4→1 (K3509 CF により証明済み实例)。
   - 1-free 単一: m<=6 清浄、m>=7 は k≡σ・k<=σ-6 で flip。
   - 1-free μ>=3: k≡σ・k<=μ-3 で flip。**[3^(2i+1)] は k=2→2**
     （[3^3]@9 のみさらに k=4→2、[3^偶] は清浄）。この奇数冪一般化は
     **アウトオブサンプルの [3^7]@21 で発見**し既存例外を遡及統合。
   - 1-free μ=2: k≢σ・k<=ν2-2 で値2（D3/D4 と偶奇が入れ替わり値も2）。
   - has-1 r=1: k≢σ（D4 と偶奇反転）・単一Yは m-4、多重Yは μ(Y)-2 で
     flip、**終端 k=μ(Y)-2 で値2**。
   - has-1 r=2: k≡σ（D4 と偶奇反転）・k<=μ(Y)-1 で flip。
     **[3,2,1,1]@7・[3,3,1,1]@8 は清浄例外**（初稿の見落とし、engine 直撃で検出）。
   - has-1 r>=3: [2,1^r] のみ σ奇 k=1→flip・σ偶 k=3→2。
2. **OFF0-D6 補題 (予想)**: H(σ;X;σ-6) の全族値。1-free μ=2 は
   「2の個数」と [3,2^j] 形で決まる（OFF0 タワーの C子 = 1⊕off0_d7
   再帰構造に由来する複雑さ）。
3. **D5-REDUCTION (定理)**: d5 = mex{子族の D4 点, B子の D3 点,
   1⊕(d6(k-1)|off0_d6)} (V2 で 8,112 点照合)。
4. **D4含意電池 (有限step-rewrite)**: D4 主張 = mex{D3主張, D2主張,
   1⊕(D5主張|OFF0(d5)主張)} が s=1..14・k=1..16 で 0 不一致
   （主張・engine 両方）。K3547/48/49 の含意と接続し
   **{D5, OFF0(d=2..5)} ⟹ {D1, D2, D3, D4}** (d<=4 タワー崩壊)。
   このリンクは機械検証（K3549 の D3含意のような手証明は今後課題）。
5. **残障害の精密化 (V4)**: D5 は {D4主張, D3主張, OFF0(d6)主張} +
   engine d6 値から正確に再構成される。d<=5 タワーの残る唯一のラングは
   **d=6 スライス** (OFF0(d6) は本項で法則化済み、残りは超過 k>=1 の D6 law)。

## 検証

verify_d5.js: 238,575チェック bad 0 (X0 1,248 / V0 47,880 / V0x 131,484
アウトオブサンプル / V1 9,576 / V1x 5,741 / V2 8,112 / V3・V4 各8,112ステップ
mismatch 0 / V5 2,080 / TAMPER 6種全検出)。フェーズ別子プロセス構成で
engine memo のヒープを分離。audit byte-identical (sha256 94f8470d...)。
xcheck_d5.py: 16,648チェック bad 0 (独立実装・生再帰・2回 byte-identical)。
独立実装は初稿の転写バグ2件（B子で1を全削除、D2 の T 式の偶奇反転）を
engine 突き合わせで検出した。詳細は report.md。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。
scheduled task 実行 (PC 到達不可)。repo へは github_app connector 経由。
