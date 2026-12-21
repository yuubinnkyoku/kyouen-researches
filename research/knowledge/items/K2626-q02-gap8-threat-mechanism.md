---
id: K2626
title: "gap-8 予想の脅威機構（q0=2）: mod-8 補題（B の高さ y ≡ ±m mod 8）・同符号隣接 rung の Pell 補題（k 奇・W' ≡ 2 mod 4・4m² = (4k²+1)(W'²+16)）・W-最適トップクラスターの gap 合同 δ = 2a+b−m ≡ 0 mod 8 は全称・初等で証明済み。Type E（rung 間隔 4）経由の反例は Pell 族 + rung 下存在 + W'−W ∈ {0,2} に局在化。「最下位 rung」予想は m=20905・77285 で反例（ただし m=77285 は D-達成構成が Type E そのもの・W'−W = 2454 で予想生存）。脅威ゾーン m ≤ 20000 全列挙 1358 構成・脅威 0・min δ は edge 8 / top 32 / arc 184。追補: 補題 E1（垂直対+隣接シングル構成の span ≤ W+2 は隣接対高さ和 ≤ W+2 を強制・全称・初等）により Type E 構成は m ≤ 200000 で完全不在（必要条件 5 対のみ・5 クラス全列挙 0）。高さ差 2 の rung 対は存在（m=85 隣接 rung に 77/75、無限族 m = t²+1・t 偶数）: セッション内仮説「高さ差 2 なし」は検索バグと判明し廃棄"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- eps1
aliases:
- mod-8 lemma (universal, elementary): every point (x,y) of the type-c coset B has y = +m or -m mod 8 (x = 0 mod 4 gives x^2 = 0 mod 16, so y^2 = m^2 mod 16, and odd squares mod 16 determine the residue up to sign mod 8). Corollary M1: two rung heights have sum = 2 mod 4 iff same sign (difference 0 mod 8), and sum = 0 mod 8 iff opposite signs
- adjacent-rung Pell lemma (universal, elementary): if B has points at adjacent rungs x_b and x_c = x_b+4 with same-sign heights (y_c - y_b = 8k, k >= 1), then with W' = y_b + y_c: x_b + x_c = -2kW' (left edge), k is ODD, W' = 2 mod 4, and 4m^2 = (4k^2+1)(W'^2+16), equivalently m^2 = (4k^2+1)(w^2+4) with w = W'/2 odd; each odd k gives a Pell-type family c^2 - s*q^2 = -4 (s = squarefree part of 4k^2+1). Machine check: all 12 same-sign adjacent pairs m <= 200000 satisfy everything (k in {1,9,19}; m in {25,65,445,1165,7085,7565,7985,19805,20905,77285,135745,143285}), 0 violations
- top-cluster gap congruence G1 (universal, elementary): a top-cluster config {(+-a, +-b), (0,m)} in B (a = 0 mod 4, b odd, a^2+b^2 = m^2) has span = max(2a, m+b) and span_rot = 2a+2b; if it is W-optimal in a W = 2 mod 4 class then span = m+b (2a = 0 mod 8 clashes) and b = m mod 8 (opposite sign would give span = 0 mod 8), so delta = span_rot - span = 2a+b-m = 0 mod 8. Machine check: 1006 W-optimal top-clusters m <= 20000, all delta = 0 mod 8, min delta = 32
- threat localization (conditional reduction, proved as implication): a gap-8 counterexample needs a 5-subset with span <= W+6 and span_rot <= W+6. For W-optimal top-clusters G1 kills delta <= 6. For edge-clusters (2 mirror pairs + single) delta = rung spacing = 0 mod 4; the delta = 4 case (Type E, single exactly one rung above the higher pair) with span = W forces same-sign heights (M1) hence the Pell family with W' = W; with span = W+2 (opposite sign) no collapse (open sliver). Killing-config bound: a rung a below the pair gives W <= max(c-a, y_a+y_c) = W' - (y_b - y_a) when c-a <= y_a+y_c; same-sign a kills the threat (margin >= 8), opposite-sign leaves only W = W'-2
- lowest-rung conjecture REFUTED (finite, decisive): the outer rung of a same-sign adjacent pair need not be the lowest rung: m = 20905 (k=1) and m = 77285 (k=9) have rungs below the pair and the Type E config EXISTS with span = W' and span_rot = W'+4 (verified); for m = 77285 the D-achiever IS this config (D = 8578 = W'+4) yet the conjecture survives since W' - W = 2454 (gap = 2458 >= 8); m = 20905: W'-W = 13132, D = 8602 not from the config
- threat-zone census (finite): all 1207 W = 2 mod 4 gap classes m <= 20000, every 5-subset with span <= W+6 enumerated: 1358 configs (span=W: 1350, W+2: 4, W+6: 4), ZERO with span_rot <= W+6; min delta by type: edge 8 (the gap-8 classes m=425,1105,15665), top 32, arc 184, other 342; no spacing-4 Type E config with span <= W+2 exists
- Lemma E1 (universal, elementary, addendum): any 5-subset of B containing a vertical mirror pair at rung r and a single at an adjacent rung r' (|x|-gap 4) has y-range >= y(r) + y(r'); hence span <= W+2 forces y(r)+y(r') <= W+2. Proof by case analysis on pair placement (inner/outer), single sign, and second-pair position: pair at outer rung gives range_y = max(A,h)+max(B,h) >= A+B; pair at inner rung gives range_y = 2max(A,h) >= 2A > A+B
- Type E complete absence (finite, decisive, addendum, m <= 200000): by Lemma E1 a single-adjacent-to-pair config with span <= W+2 requires an adjacent rung pair with height sum <= W+2; across ALL W = 2 mod 4 gap classes m <= 200000 exactly 5 such pairs exist (m = 425 heights 87/65, 1105: 105/47, 19805: 597/445 same-sign Pell k=19, 19825: 1393/1335, 25877: 3435/3405), in all 5 the outer rung is the lowest rung; full 5-subset enumeration (span <= W+6) of the 5 classes finds 1-3 configs each, ZERO single-adjacent-to-pair, ZERO threats. So no Type E (indeed no single-adjacent-to-pair) config with span <= W+2 exists at all (either sign) for m <= 200000
- height-difference-2 rung pairs EXIST (addendum, correction of a session-internal hypothesis): the internal hypothesis that two rung heights never differ by 2 was a search bug (pairs checked only in one |x|-order) and is refuted: m = 85 has adjacent rungs |x| = 36/40 with heights 77/75, and for EVERY even t >= 2 the class m = t^2+1 has rungs 0 (height m) and 2t (height m-2), an infinite family ((2t)^2 + (t^2-1)^2 = (t^2+1)^2, 2t = 0 mod 4, t^2-1 odd). Consequence: the killing-bound worst case W <= W'-2 (opposite-sign rung below with y_b - y_a = 2) is NOT structurally excluded; it is merely unobserved in combination with Pell pairs (the only Pell classes with a rung below, m = 20905 and 77285, have y_b - y_a = 2904 and 2134)
relations:
- type: depends_on
  target: K2623
  note: 補題 0（x ≡ 0 mod 4）と gap-8 予想の記録元。S5（W ≡ 2 mod 4 で非 failure）も脅威分析の前提
- type: depends_on
  target: K2572
  note: W・D・span・failure の定義
- type: related
  target: K2625
  note: 同一キットのコセット T-代数・T1。gap 双対性 gap(T(B)) = 2W−D により上側境界 D ≤ 2W−18 は T(B) の gap ≥ 18 と読める
- type: related
  target: K2615
  note: span ≤ span_rot（補題 1）が脅威ゾーンの上限 span ≤ W+6 の根拠
artifacts:
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/proof.md
  role: proof
  note: 補題 M・M1・P・命題 G1・脅威分析・キリング構成・エピステミック状態
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/adjacent_rungs.py
  role: verifier
  note: 同符号隣接 rung の Pell・弦等式・k 奇の全数検証（m ≤ 200000・12 対・違反 0）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/threatzone.py
  role: verifier
  note: 脅威ゾーン全列挙とタイプ分類（m ≤ 20000・1358 構成・脅威 0）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/adjacent-rungs-200000.json
  role: data
  note: 12 対の全レコード（rung 座標・k・W'・lowest フラグ・クラス W/D）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/threatzone-20000.json
  role: data
  note: 脅威ゾーン集計・δ ヒストグラム・タイプ別最小 δ
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/threatzone-configs-20000.csv
  role: data
  note: 脅威ゾーン 1358 構成の全リスト（m, W, D, type, span, span_rot, delta）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/census-w2-20000.csv
  role: data
  note: W ≡ 2 mod 4 gap クラス 1207 件（m, size, W, D, gap）
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/scripts/typee_census.py
  role: verifier
  note: 補題 E1 必要条件センサス + 5 クラス全列挙（m ≤ 200000・5 対・構成 0・脅威 0）・高さ差 2 訂正データ
- path: research/experiments/coset-t1-gap-mechanism-1530z-20261218/outputs/typee-adjacent-200000.json
  role: data
  note: 5 対の全レコード（座標・dy mod 8・最外フラグ・全列挙結果）と高さ差 2 の実例・無限族の注記
scope: 証明済み（全称・初等）は mod-8 補題 M・M1・Pell 補題 P・トップクラスター合同 G1・補題 E1（追補）・脅威局在化の含意（「Type E 経由なら Pell 族上にある」など条件付き帰着）。脅威が空であること・両側境界・最下位 rung 反例後の生存・Type E 完全不在（必要条件 5 対 + 5 クラス全列挙）は有限観測（m ≤ 200000 / 20000）。高さ差 2 対の無限族（m = t²+1・t 偶数）は全称・初等で証明済み。gap-8 予想そのもの（W ≡ 2 mod 4 ⟹ D ≥ W+8）は open のまま。span > W の top/edge 構成の窄間（異符号 b で span = W+2・δ = 2 等）、Pell 対直下に高さ差 2 の rung が来る組合せの（不）可能性、arc/other の一般理論も open
evidence: universal_elementary_proof_M_M1_Pell_P_G1_conditional_threat_localization_machine_12_pairs_0_violations_threatzone_1358_configs_0_threats_min_delta_edge8_top32_arc184_lowest_rung_refuted_m20905_m77285_D_achiever_is_typeE_published_outputs_csv_json
---

# gap-8 予想の脅威機構（q0=2）

## 背景

K2623 は「W ≡ 2 mod 4 のクラスは failure しない（S5）」を証明し、そのセンサス
延長（m ≤ 200000）で gap = D − W ≥ 8 を観測、gap-8 予想として open 記録した。
本項は反例が現れるならどこかを構成タイプ別に特定する。

## 証明済みの補題

- **M**: $B$ の点の高さは $y \equiv \pm m \pmod 8$。系 M1: rung 高さ 2 つの和が
  $\equiv 2 \pmod 4$ ⟺ 同符号（差 $\equiv 0 \bmod 8$）。
- **P（Pell）**: 同符号の隣接 rung（x 間隔 4、$\Delta y = 8k$）は
  $k$ 奇・$W' \equiv 2 \pmod 4$・$4m^2 = (4k^2+1)(W'^2+16)$ を強制する
  （弦等式 + mod 32）。各奇数 $k$ で Pell 型族 $c^2 - sq^2 = -4$。
- **G1**: W-最適トップクラスターの $\delta = 2a + b - m \equiv 0 \pmod 8$。

## 脅威の局在化

反例は span ≤ W+6 かつ span_rot ≤ W+6 の 5 点構成を要求する。

- top-cluster（W-最適）: G1 で $\delta \le 6$ が不可能。
- edge-cluster: $\delta \equiv 0 \pmod 4$。$\delta = 4$（Type E・シングルが
  上ペアのすぐ上の rung）で span = W なら同符号 → Pell 族・$W' = W$。
- キリング構成: rung 下存在時 $W \le W' - (y_b - y_a)$（同符号 $a$ なら
  余裕 ≥ 8 で脅威消滅、異符号でも ≥ 2）。
- **残存条件**: Pell 族上 + rung 下存在 + 下側 rung すべて異符号かつ
  $y_b - y_a = 2$ + $W = W' - 2$（または rung なし→構成不存在）。

## 有限観測（決定的なものを含む）

- 「最下位 rung」予想の**反例**: m=20905・77285 で rung 下が存在し Type E 構成が
  実在（span_rot = W'+4 を検証）。m=77285 は D-達成構成が Type E そのもの
  （D = 8578 = W'+4）だが W'−W = 2454 で予想は成立。
- 脅威ゾーン全列挙（m ≤ 20000・1207 クラス）: 1358 構成、span_rot ≤ W+6 は 0。
  min δ: edge 8（gap=8 クラス m=425, 1105, 15665）、top 32、arc 184、other 342。
- 同符号隣接 rung は m ≤ 200000 で 12 対のみ（k ∈ {1,9,19}）、Pell 等式 12/12。

## 追補（同日 16xxZ）: Type E 完全不在と高さ差 2 の訂正

- **補題 E1（全称・初等）**: 垂直鏡映対を rung $r$、シングルを隣接 rung $r'$
  に含む 5 点構成の $\mathrm{range}_y \ge y(r) + y(r')$（場合分け:
  ペア外側なら $\max(A,h) + \max(B,h) \ge A + B$、ペア内側なら
  $2\max(A,h) \ge 2A > A + B$）。span ≤ W+2 なら隣接対の高さ和 ≤ W+2。
- **Type E 完全不在（$m \le 200000$・有限・決定的）**: 必要条件を満たす
  隣接対は 5 対のみ（425: 87/65、1105: 105/47、19805: 597/445 同符号 Pell、
  19825: 1393/1335、25877: 3435/3405）。全て外側が最外 rung。
  5 クラスの全列挙（span ≤ W+6）で single-adjacent-to-pair 構成 0・脅威 0。
  両符号で Type E 構成は 1 つも存在しない。
- **高さ差 2 の訂正**: セッション内仮説「高さ差 2 の rung 対なし」は
  検索バグ（$|x|$ 順の一方向チェック）による誤りで廃棄。$m = 85$ は
  隣接 rung 36/40 に高さ 77/75。$t$ 偶数で $m = t^2 + 1$ は常に
  rung 0（高さ $m$）と rung $2t$（高さ $m-2$）を持つ（無限族・証明済み）。
  キリング上界の最悪ケース $W \le W' - 2$ は構造的には可能だが、
  Pell 対との組合せは $m \le 200000$ で未観測（2 実例は差 2904・2134）。

## 残る open

gap-8 予想本体、異符号 span = W+2・δ = 2 の窄間（top/edge 両方）、
Pell 対直下の高さ差 2 rung の組合せの（不）可能性、
arc/other の一般理論、$D \equiv 0 \bmod 8$ コセットの $T(B)$ 非 failure。
