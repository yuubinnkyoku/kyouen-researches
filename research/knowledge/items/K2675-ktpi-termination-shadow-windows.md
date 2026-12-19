---
id: K2675
title: "ktpi レイ j·(22,7) の終端確定: failure 集合は j ∈ [1, 40]（j ≤ 266 は無条件証明書・以降は no-resumption 予想）。素朴な無限帯法則の反証と「シャドウ窓」機構の発見（整数 dip s = n+s* で 5 点混合窓 rungs {k−4n, k/2−3n, 2n, k/2+n, k} の xspan = minTT·cos(4nφ) が TT クラスタを必ず下回る・[PROVED] 三角恒等式・j=226 で比率 = cos(4φ) 8 桁一致・j=452 で cos(8φ)）。帯 1 が唯一の理由: n=0 では同公式が TT クラスタ自身に退化し窓は n=1 で誕生、クラスタ < 対角窓 ⟺ s < 0.1768 ⟺ j < 39.95 が厳密端 j=40/41 と一致。リーンパイプラインで j=131..266 の 136 証明書を新規追加（全 CERT-NOFAIL・「帯 2」「帯 3」予測領域を完全覆撃）+ 厳密候補窓スイープ j=41..600 全 560 メンバー NOFAIL + 帯 1 正コントロール 40/40 FAIL-cand + K2674 が未解決とした ktpi 終端問題への回答"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- resonance-rays
- theorem-tt
- eps1
relations:
- type: extends
  target: K2674
  note: K2674 は ktpi j·(22,7) を j=7..12 に拡張したのみで「終端未発見・開問題」と明記していた。本項目がその終端を確定する: j ≤ 266 は無条件証明書で failure ∩ [1,266] = [1,40]、j ≥ 267 はシャドウ窓による no-resumption 予想（[CONJECTURE]・j ≤ 600 は厳密スイープで支持）。K2674 の底窓 BW1（値 |x_{k−2}| = N^k sin(4φ−δ)・タイ勝者必要条件）に対し、ktpi 族は tie {k/2, k} の天側クラスタ構造で窓の候補が異なり、本項目のシャドウ窓がその対応物（天側・整数 dip で xspan = 2m·cos(4nφ)·sin(4s*φ)）
- type: extends
  target: K2673
  note: K2673 が未解決族として挙げていた k/t ≈ π 族（tie {k/2, k}）の判定。証明書機構は K2673 ray_pipeline のリーン移植（rung 座標 + 2 分割ストリーミング・k=5852 で ~190MB）で、361 点グリッド + 9 慣例点 + j=131 全フィールド一致（winW_pts/winD_pts 含む）で元実装と等価検証済み。K2673 の窓競合理論（クラスタ vs 混合窓 vs 対角窓）の ktpi 族への展開がシャドウ窓理論
- type: depends_on
  target: K2669
  note: 定理 TT・タイ構造と rung 座標 H_r + ix_r = (t−i)^{k+r}(t+i)^{k−r}、|·| = m = (t²+1)^k、x_r = −m·sin(2rφ)
artifacts:
- path: research/experiments/ktpi-shadow-1600z-20261219/scripts/ray_pipeline_lean.py
  role: solver
  note: K2673 ray_pipeline のメモリリーン版（rung 座標配列保持 + 2 のべき配列の前後半ストリーミング）。k=5852 で ~190MB（元 ~700MB）。等価検証: k=2..20×t=2..20 の 361 点 nbad=0、ktpi/fam 9 点 (k ≤ 902) nbad=0、j=131 (k=2882) で元 ray_pipeline と全フィールド一致 nbad=0
- path: research/experiments/ktpi-shadow-1600z-20261219/scripts/ktpi_lean_scan.py
  role: solver
  note: resume-safe な ktpi 走査ドライバ（j → k=22j, t=7j）。JSONL 1 行/j
- path: research/experiments/ktpi-shadow-1600z-20261219/scripts/ktpi_sweep.py
  role: solver
  note: 厳密候補窓スイープ。4 軸族（r ≤ 16, |r−k/2| ≤ 16, r ≥ k−32）+ 4 対角族（±3）を種付き局所漸化式（二進累乗種 + O(size) ステップ）で厳密計算し、天側円順序 5 連続窓の厳密最小・対角窓厳密最小・minTT・勝者窓の D 値を算出。j=600 で ~1s
- path: research/experiments/ktpi-shadow-1600z-20261219/scripts/slim_jsonl.py
  role: utility
  note: 大整数フィールドを sha256+桁数に slim 化（生値は決定論的に再現可能）
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/lean-131-266-slim.jsonl
  role: certificate
  note: j=131..266 の 136 証明書・全 CERT-NOFAIL。j=226 (s≈1.000)・j=266 (s≈1.176) の整数 dip worst case を含む
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/sweep-41-600-slim.jsonl
  role: data
  note: j=41..600 の 562 厳密スイープレコード・全 NOFAIL 予測。全 560 メンバーで最小候補窓 < minTT、勝者窓の D > W 違反 0
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/band1-control-slim.jsonl
  role: data
  note: 正コントロール: j=1..40 のスイープで 40/40 FAIL-cand（n=0 ではシャドウ窓不存在・比率 1.0 = 予測通り）
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/spot-147-226-slim.jsonl
  role: data
  note: 決定的 2 スポットの完全診断: j=147 (2/3-dip シャドウ・比率 0.99999486 = cos(2φ+ε))・j=226 (整数 dip シャドウ・比率 0.99999680 = cos(4φ))、両方 CERT-NOFAIL
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/det-slim.jsonl
  role: certificate
  note: 決定性検証: j=41,147,226,452 再実行で全非時間フィールド byte 一致
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/validation-summary.txt
  role: certificate
  note: 検証コマンドと結果のまとめ
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/spot-dips-1_3-family.jsonl
  role: data
  note: 1/3 族 dip 6 スポット (j=76,151,301,377,527,603・n=0,1,2) の診断。勝者窓 rung・一次法則予測値・deficit/φ²・j=76 の cos(2φ) 5 桁一致を含む。j=527/603 は証明書なし（本環境で k=11594 でパイプライン OOM・スイープの厳密窓のみ）
- path: research/experiments/ktpi-shadow-1600z-20261219/outputs/n0-winner-map-41-130.jsonl
  role: data
  note: n=0 の勝者構造全地図 (j=41..130・90 メンバー・厳密スイープ・勝者分類と s/d1/d2/比率)。diag-winner 45・1/2 族 31・1/3 族 (diag も勝つ) 7・cos(2φ) プラトー 5・1/3 族線形 2。1/4-dip (s=0.2510) では対角近傍窓が比率 ≈ 1/√2 で勝つ。初回追記分の「n=0 tie 領域を cos(2φ) が決定」の過大主張を訂正した根拠データ
- path: research/experiments/ktpi-shadow-1600z-20261219/README.md
  role: source
  note: 理論メモ（グリッド理論・シャドウ窓恒等式・帯 1 一意性・s 法則）・成果・エピステミック状態・再現手順
aliases:
- KTPI TERMINATION (computed, unconditional in [1,266]): the failure set of the ktpi ray k=22j, t=7j (tie {k/2, k}) is exactly j in [1,40]: j=1..40 CERT-FAIL (prior kits), j=41..266 all CERT-NOFAIL (90 prior + 136 new certificates this kit, lean pipeline). This answers the open question left by K2674 (which had only j=7..12, "no termination found") and closes the family K2673 listed as unresolved. Beyond 266 the claim is [CONJECTURE]: NAIVE INFINITE-BAND LAW REFUTED (computed): the first-order law "failure iff max(dist(s,Z),dist(2s,Z)) < sqrt(2)/4" with s = eps/(2phi) predicts failure bands at j ~ 147-153, 187-266, 299-306, 372-379, 412-492 (centers j ~ 226.2n); exact certificates (j<=266) and exact candidate-window sweep (j<=600, 560/560 NOFAIL) refute every one. SHADOW-WINDOW MECHANISM (proved identity + computed): at every integer dip s = n + s* (n>=1, s* small) the 5-point mixed window rungs {k-4n, k/2-3n, 2n, k/2+n, k} (top-side +x variants, offsets {2n-2s*, 2n-s*, 2n, 2n+s*, 2n+2s*} in units of 2phi) has xspan = 2m*cos(4n*phi)*sin(4s**phi) = minTT*cos(4n*phi) < minTT, an exact sum-to-product identity [PROVED]; minTT = 2m*sin(4s**phi) since the two smallest |x| are rungs k/2-n (offset s*·2phi) and k-2n (offset 2s*·2phi). Verified exactly: j=226 (n=1) ratio 0.99999680 = cos(4phi) to 8 digits; j=452 (n=2) = cos(8phi); j=147 (2/3-dip) ratio 0.99999486 = cos(2phi+eps). Consecutiveness holds for s* < 1/4. BAND-1 UNIQUENESS (proved at first order, exact edges computed): at n=0 the same formula degenerates - the five rungs collapse to {k, k/2, rung 0}, i.e. the TT cluster itself; the shadow window is BORN at n=1, and at n=0 the cluster (4s·phi·m) undercuts the diagonal window (sqrt(2)·phi·m) iff s < 0.1768 iff j < 39.95, matching the exact edge j=40/41. S-LAW: s_j = eps_j/(2phi_j), eps_j = 22j·arctan(1/(7j)) - pi; measured slope 0.00442875 on j=41..600. EPISTEMICS: certificates are unconditional per-member exact judgments (window machinery verbatim-equivalent to K2673's validated kit); full no-resumption for all j >= 41 is [CONJECTURE] (remaining: 1/3, 2/3 dips at all n, hump-region diagonal dominance for all j). 11x11 open-board UNKNOWN invariant; no verdicts consumed.
- ONE-THIRD-FAMILY SHADOW-WINDOW UNIFIED LAW (computed, 6 spots n=0,1,2): at the 1/3 and 2/3 dips the winner window is uniformly the 5-point set at top-side offsets {0, d1, d2, 1-d2, 1-d1} (d1 = dist(s,Z), d2 = dist(2s,Z), units of 2phi; confirmed from rung labels at j=76/151/301/377/527/603). First-order ratio Xw/minTT = (1-min(d1,d2))/(2*max(d1,d2)), verified within 7e-6 at all five off-dip spots; the window beats minTT iff 2*max+min > 1, with equality exactly at the dips (d1=d2=1/3) AND identically on the whole n=0 region s in (1/3,1/2) as the FIRST-ORDER MARGIN OF THIS WINDOW (where {d1,d2}={s,1-2s} gives 2max+min=1; verified 2max+min-1=0 at j=76/90/110). CORRECTED (same session, after the first addendum overclaimed): this window is the GLOBAL winner only for s in (1/3, sqrt(2)/4) - the cos(2phi) PLATEAU j=76..80, measured ratio 0.9999929 = 1 - 2.0000*phi^2 = cos(2phi) to 5 digits (the 1/3-family analogue of the integer dips' cos(4n*phi)); for s > sqrt(2)/4 the near-diagonal window (value ~ sqrt(2)*phi*m) wins by a larger margin (boundary matches at j=80/81, s = 0.35312/0.35756 straddling sqrt(2)/4 = 0.35355), and for s in (0.43,0.57) the 1/2-family window wins. Full n=0 winner map (j=41..130, 90 members, exact sweep): diag-winner 45 (at the 1/4-dip s=0.2510 the near-diagonal window wins with ratio ~ 1/sqrt(2)), 1/2-family 31, 1/3-family (diag also beats) 7, cos(2phi) plateau 5, 1/3-family linear 2. At n>=1 dips the nearest j sit delta ~ 1.2e-3..1.9e-3 off the dip so the linear margin (2max+min-1) dominates with the same sign (window wins). At j=527/603 the diagonal window is 1.054x/1.396x minTT (does not save); only the shadow window does. Follow-up computed after the kit's 4-commit publication (same session); j=527/603 have no certificate (pipeline OOM at k=11594 in this environment, exit 137; sweep exact windows only).
---

# ktpi レイの終端とシャドウ窓 (k-ladder)

## 内容

1. **ktpi 終端の確定 [COMPUTED・j ≤ 266 は無条件]**: ktpi レイ
   (k, t) = j·(22, 7)（tie {k/2, k}）の failure 集合は j ∈ [1, 40]。
   j=1..40 は CERT-FAIL（従来キット）、j=41..266 は全て CERT-NOFAIL
   （従来 90 証明書 + 本キット 136 新規証明書 j=131..266・リーン
   パイプライン）。K2674 が「終端未発見・開問題」とした族の回答。
   証明書は各メンバーの無条件直接判定（タイ勝者形の仮定不要）。
2. **素朴な無限帯法則の反証 [COMPUTED]**: 1 次法則
   「failure ⟺ max(dist(s,ℤ), dist(2s,ℤ)) < √2/4」（s = ε/(2φ)）
   は j ≈ 147–153, 187–266, 299–306, 372–379, 412–492 に帯を予測するが、
   厳密計算は全て NOFAIL。証明書 (j ≤ 266) と厳密スイープ (j ≤ 600)
   の双方で反証。
3. **シャドウ窓機構 [PROVED 恒等式 + COMPUTED 検証]**: 整数 dip
   s = n + s*（n ≥ 1, s* 小）で 5 点混合窓
   rungs {k−4n, k/2−3n, 2n, k/2+n, k}（天側 +x 変種・オフセット
   {2n−2s*, 2n−s*, 2n, 2n+s*, 2n+2s*}・2φ 単位・span 4s*·2φ）の
   xspan = 2m·cos(4nφ)·sin(4s*φ) = minTT·cos(4nφ) < minTT。
   積和恒等式による厳密証明。minTT = 2m·sin(4s*φ)（2 最小 |x| は
   rung k/2−n と k−2n）。検証: j=226 (n=1) 比率 0.99999680 =
   cos(4φ) 8 桁、j=452 (n=2) = cos(8φ)、j=147 (2/3-dip) =
   cos(2φ+ε)。連続性条件 s* < 1/4。
4. **帯 1 が唯一である理由 [PROVED (1 次) + 厳密端 COMPUTED]**:
   n = 0 では同じ公式が TT クラスタ {r0, pair@k/2, pair@k} 自身に退化
   （5 点が崩壊）し、シャドウ窓は n=1 で誕生する。n=0 では
   cluster ≈ 4s·φ·m < diagonal ≈ √2·φ·m ⟺ s < 0.1768 ⟺ j < 39.95 が
   帯条件で、厳密端 j=40/41 と一致。以降の全整数 dip (j ≈ 226.2n) は
   シャドウ窓で守られる。
5. **s 法則**: s_j = ε_j/(2φ_j)、ε_j = 22j·arctan(1/(7j)) − π。
   測定スロープ 0.00442875 (j=41..600)。
6. **グリッド理論**: 天側 x-オフセット（2φ 単位）は 4 グリッド
   A={c}（低 rung）・B={|2s−c|}（rung k−c）・C={s+c}（rung k/2+c）・
   D={|s−c|}（rung k/2−c）。2 最小 |x| は m·sin(2φ·d)（d =
   dist(s,ℤ), dist(2s,ℤ)）で minTT ≈ 4φ·max(d1,d2)·m。1/3, 2/3 dip は
   {1/3,1/3,2/3,2/3,1} 型窓、1/2 近傍は係数 2 勝ち、hump 領域
   (s* ∈ (0.18,0.32)∪(0.36,0.64)∪(0.68,0.82)) は対角窓支配。
7. **1/3 族シャドウ窓の統一法則 [COMPUTED・6 スポット]**: 1/3・2/3
   dip での勝者窓は一様に 5 点 {0, d1, d2, 1−d2, 1−d1}（d1 =
   dist(s,ℤ), d2 = dist(2s,ℤ)・オフセット 2φ 単位）構造（rung
   ラベルで j=76/151/301/377/527/603 全て確認）。一次比率は
   Xw/minTT ≈ (1−min(d1,d2))/(2·max(d1,d2)) で、j=151 (2/3, n=0)・
   301 (1/3, n=1)・377 (2/3, n=1)・527 (1/3, n=2)・603 (2/3, n=2) の
   全てで 7e-6 以内で一致。窓が minTT に勝つ条件は
   2·max(d1,d2)+min(d1,d2) > 1 で、dip 点 (d1=d2=1/3) で等号。
   **n=0 の一次 tie と cos(2φ) プラトー（訂正済み）**: n=0, s ∈ (1/3, 1/2)
   では {d1,d2} = {s, 1−2s} より 2max+min = 1 が恒等的に成立し（dip に
   限らず領域全体で 1/3 族窓の一次マージンは 0・j=76/90/110 で
   2max+min−1 = 0 を確認）、1/3 族窓が全候補の勝者である範囲は
   s ∈ (1/3, √2/4) のみ（プラトー j=76..80・実測比率 0.9999929 =
   1 − 2.0000·φ² = cos(2φ) 5 桁一致・整数 dip の cos(4nφ) に対応する
   1/3 族の二次決定因子）。s > √2/4 では対角近傍窓（値 ≈ √2·φ·m）が
   より大きいマージンで勝ち（j=81 で境界一致・s = √2/4 = 0.35355 が
   hump 境界の理論値と一致）、s ∈ (0.43, 0.57) では 1/2 族窓が勝つ。
   n=0 の勝者構造の全地図（j=41..130・90 メンバー・厳密スイープ）:
   diag-winner 45（1/4-dip s=0.2510 では対角近傍窓が比率 ≈ 1/√2 で
   勝つ）・1/2 族 31・1/3 族 (diag も勝つ) 7・プラトー 5・1/3 族線形 2。
   n ≥ 1 の dip では j が dip から δ ≈ 1.2e-3〜1.9e-3 外れるため
   一次の線形マージン (2max+min−1) が支配し、同じ符号（窓の勝ち）。
   j=527/603 では対角窓は minTT の 1.054 倍・1.396 倍で勝てず、
   シャドウ窓のみが守る（dip 領域は対角支配でない領域の特定にも合致）。

## エピステミック状態

- [COMPUTED・無条件]: failure ∩ [1,266] = [1,40]（全証明書）。
  スイープ j=41..600（560 メンバー全 NOFAIL・D 側違反 0）・帯 1 正
  コントロール 40/40 FAIL-cand・決定性 byte 一致・リーンパイプライン
  等価検証（361 グリッド点 + 9 慣例点 + j=131 全フィールド一致）。
- [PROVED]: シャドウ窓 xspan 恒等式（積和公式・厳密）。各領域の
  連続性条件は有限グリッドチェック。
- [CONJECTURE]: 全 j ≥ 41 の no-resumption。残領域: 全 n での 1/3・
  2/3 dip の窓解析、hump 領域の対角支配の全称化。証明書は j ≤ 266、
  厳密スイープは j ≤ 600 まで。1/3・2/3 dip の窓解析は 6 スポット
  (n=0,1,2) で統一法則 {0, d1, d2, 1−d2, 1−d1}・一次比率
  (1−min)/(2·max) まで前進（上記 7.）。残る全称化は (a) n ≥ 3 の
  dip、(b) dip 近傍の全 s での窓連続性の厳密化、(c) hump 領域の
  対角支配の全称化。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。窓/証明書機構は K2673
  検証済みキットと等価検証済みのため、従来の検証がそのまま引き継が
  れる。
