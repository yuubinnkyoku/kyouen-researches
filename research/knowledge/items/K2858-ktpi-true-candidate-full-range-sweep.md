id: K2858
title: "ktpi 真候補集合フルレンジスイープ: 公刊範囲 j=41..1300 全 1260 メンバーが真の対角族中心 (C=20, round((2m+1)ρ/4)) の下で NOFAIL（verdict・tt_pair とも公刊 hi と全メンバー同一・diff 0）で、K2857 の打ち切りアーティファクト発見後の no-resumption 厳密支持 j≤1300 が真の候補集合で再成立 + 勝者窓の全域構造マップ（shadow 746 / diag-shared 514・diag 勝ちは全て span-1・24 連続 run = 各プラトーサイクル 4 hump 帯 (b_n,0.32),(0.36,1/2-dip),(1/2-dip,0.64),(0.68,0.82) で 1/3・1/2・2/3 dip とプラトーは shadow 勝ち・各サイクル最初の diag 勝ち = 226n+40 を n=1..5 で全域再確認）+ b_n(true) bracket の全域再導出（5 bracket 全て √2/8 を含む・両端は n とともに単調増加で D4 の n² 項と整合）+ W 公式 relW ≤ 1.78e-15 を 514 diag 勝ち窓全てで検証（0250z の 41 レコードの 12.5 倍）+ D-winner 0（公刊状態と同一）"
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
  target: K2857
  note: K2857 次回レジューム項目 (1) を実行。K2857 が打ち切りアーティファクトと特定した公刊候補集合に代わり真の候補集合 (C=20, 対角族真中心) で公刊全範囲 j=41..1300 を再掃きし、verdict が全メンバーで不変 (NOFAIL・diff 0) であることを確定。K2857 の break 領域限定の真中心スイープを全範囲に拡大し、勝者構造マップ（4 hump 帯 × 5 サイクル + n=0 の 4 帯 = 24 span-1 run）と b_n bracket (n=1..5) を全域データから再導出（0250z bracket と完全一致）。
- type: extends
  target: K2675
  note: no-resumption [CONJECTURE] の厳密スイープ支持 j≤1300 が、K2857 発見後の証拠基盤の欠陥（打ち切り候補集合）を真の候補集合で置き換えて再成立。無条件証明書の範囲 (j≤266 + 構造 6 点) は不変。
artifacts:
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/outputs/true-041-500-slim.jsonl
  role: data
  note: 真中心 C=20 スイープ j=41..500 (460 レコード、slim)。以下 true-{501-680,681-820,821-930,931-1020,1021-1100,1101-1170,1171-1230,1231-1300}-slim.jsonl と合わせ 1260 メンバー全 NOFAIL・FAIL-cand 0。スイープ本体は 0250z キット diag_sweep_dual.py mode "true" (不改変・sha256 94a0837e…)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/scripts/true_full_analysis.py
  role: analysis
  note: 検証ドライバ A〜E (A: verdict census 1260/1260 NOFAIL, B: D-winner census 0, C: 勝者窓の rung 同一性による分類 + span-1 run 24 本 + b_n bracket, D: 公刊 hi との verdict/tt_pair/winner 対照 (diff 0/0/303), E: W 公式 relW ≤ 1.777e-15 (514 窓) + プラトー体制 ratio 法則 exact 形 rel ≤ 9.5e-12・一次形 √2/(8s*) rel ≤ 1.05e-3)。公刊 hi slim は repo 相対 (pub/ に配置して実行)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/outputs/true-full-analysis.txt
  role: certificate
  note: 全検証出力 (A〜E + 決定性)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/outputs/det-true-full-slim.jsonl
  role: certificate
  note: 決定性検証: j=41, 452, 1170 の 2 回実行が非時間フィールドで byte-identical (チャンクレコードとも一致)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/scripts/coverage_full_check.py
  role: analysis
  note: addendum: K2857 命題 D5 の spread 判定を全 1260 メンバーへ拡張したクロス集計。必要条件方向 (hi が span-1 勝者窓を取りこぼす ⟹ spread > 6.055) は 303/303 で全域成立 (min spread 6.5319)。逆方向は hump 帯 s*≈0.36-0.43 の 13 メンバーで拡張しない (打ち切り族が coset 標準構成でない span-1 窓を spread 6.076-6.289 で含み hi 勝者になる)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/outputs/coverage-full-check.txt
  role: certificate
  note: addendum 検証出力 (クラス別 spread 統計・例外 13 メンバー全列挙・結論)。
- path: research/experiments/ktpi-true-sweep-full-0333z-20261223/README.md
  role: source
  note: 結果・エピステミック状態・再現手順。
aliases:
- KTPI TRUE-CANDIDATE FULL-RANGE SWEEP (computed): after K2857 identified the published sweep's diagonal-family truncation artifact (centers (2m+1)k//8 instead of the true (2m+1)*rho/4, missing all span-1 windows at n>=3 and at j=0 mod 4 / hump members at n>=2), the entire published range j=41..1300 was re-scanned with the true candidate set (C=20, true centers, the 0250z kit's diag_sweep_dual.py mode "true", unmodified). ALL 1260 members are NOFAIL with 0 FAIL-cand; verdicts and tt_pairs are IDENTICAL to the published hi sweep at every member (diffs 0/0), so the strict-sweep support of the no-resumption conjecture at j<=1300 is re-established on the corrected candidate set. Winner map (window identity by exact integers): shadow windows win 746 members, span-1 diagonal windows win 514 (always found by both the top-side and diagonal scans, "diag-shared"; diag-strict wins are 0 because a diagonal window is always a sub-window of the upper arc); the span-1 diag wins form 24 contiguous runs = 4 hump bands per plateau cycle (s* in (b_n,0.32), (0.36,1/2-dip), (1/2-dip,0.64), (0.68,0.82)) interrupted by shadow wins at the 1/3, 1/2, 2/3 dips and the plateau. The first diag win per cycle is j = 266, 492, 718, 944, 1170 = the 226n+40 family (n=1..5), confirmed at full range. The b_n(true) brackets re-derived from the full range ((0.172532,0.176958], (0.172872,0.177298], (0.173131,0.177557], (0.173368,0.177793], (0.173594,0.178020]) all contain sqrt(2)/8 = 0.1767767 and both endpoints increase monotonically with n, consistent with K2857 D4's b_n = sqrt(2)/8 + (sqrt(2)/4)*mu*phi + (sqrt(2)/8)*(8n^2+1/12)*phi^2 + O(phi^3). The exact W formula W = 2*N^k*sin(pi/4+|abar|)*sin(span*phi) holds at relW <= 1.777e-15 on all 514 diag winner windows (12.5x the 0250z verification); in the plateau regime (s*<0.25, minTT = 2m*sin(4s*phi)) the exact ratio form holds at rel <= 9.5e-12 (101 windows) and the first-order sqrt(2)/(8s*) at rel <= 1.05e-3 (max at j=44 where phi is largest, median 6.7e-6). No winner window is a D-winner (D <= W: 0 of 1260 shadow / 0 of 780 beating diag), matching the published sweep state; D < minTT occurs at 294 members as an observation (the verdict criterion fail_conj = (Xw == minTT) is W-based and unchanged). The true candidate set strictly improves the best window W at 375 members (max factor 1.131 at j=1175, the n=4 break where the published S+_4 was 13% worse than the true span-1 window) and switches the winner kind at 303 members, all in the direction hi=shadow -> true=diag-shared, located at n=2 break members j = 0 mod 4 (where the published sweep lacked the span-1 window) and at n>=2 hump bands (the truncated families also drop span-1 windows there; consistent with the K2857 coverage-law spread = 3s - F_2 - F_3 growing with s). Determinism: j=41, 452, 1170 two runs byte-identical (non-time fields). Addendum (full-range cross-tab of the K2857 D5 spread criterion, coverage_full_check.py): the necessary direction (hi misses the span-1 winner => spread > 6.055) holds at full range (303/303, min spread 6.5319); the converse does NOT extend beyond the break region — at hump s* ~ 0.36-0.43 the truncated families contain differently-composed span-1 windows (not of the canonical coset gap structure (s*, 1-3s*, s*, s*)) at spread up to 6.2887 (13 members, e.g. j=539), because 1-3s* degenerates negative for s* > 1/3; D5 itself (break region, s* in (0.15,0.26)) is unaffected. 11x11 open-board UNKNOWN invariant; no verdicts consumed; the no-resumption statement for all j >= 41 remains [CONJECTURE] (unconditional certificates still j <= 266 + 6 structural points).

# ktpi 真候補集合フルレンジスイープ (k-ladder)

## 内容

1. **全 1260 メンバー NOFAIL [COMPUTED]**: K2857 が公刊スイープの
   対角族打ち切りアーティファクトを発見した後、公刊範囲 j=41..1300
   を真の候補集合 (C=20, 対角族真中心) で全域再掃きし、
   verdict が公刊 hi と全メンバー同一 (NOFAIL・diff 0) であることを
   確定。tt_pair も全メンバー同一 (C=20 軸族拡張は j≤1300 では
   minTT を変えない)。no-resumption [CONJECTURE] の厳密スイープ支持
   j≤1300 は真の候補集合の下で再成立。
2. **勝者窓の全域構造マップ [COMPUTED]**: shadow 746 / diag 514。
   diag 勝ちは全て span-1 で「diag-shared」(上側弧の部分窓として
   影スイープも同じ窓を見つける・diag-strict は 0)。span-1 run 24 本
   = 各サイクル 4 hump 帯。各サイクル最初の diag 勝ち = 226n+40
   (n=1..5) を全域再確認。1/3・1/2・2/3 dip とプラトーは shadow 勝ち。
3. **b_n(true) bracket の全域再導出 [COMPUTED]**: 5 bracket 全て
   √2/8 を含み、0250z break 領域スイープの bracket と完全一致。
   両端は n とともに単調増加 (K2857 D4 の n² 項と整合)。
4. **W 公式の全域検証 [COMPUTED]**: 514 diag 勝ち窓全てで
   relW ≤ 1.777e-15。プラトー体制の exact ratio 形は rel ≤ 9.5e-12
   (101 窓)、一次形 √2/(8s*) は rel ≤ 1.05e-3 (j=44)・中央値 6.7e-6。
5. **D-winner 0 [COMPUTED]**: 勝者窓の D ≤ W は 0 件 (公刊状態と
   同一)。D < minTT は 294 メンバーで観測されるが、verdict 規準
   (fail_conj = Xw == minTT) は W ベースで不変。
6. **hi vs true 差分 [COMPUTED]**: 最良 W は 375 メンバーで真候補集合が
   厳密に改善 (最大 1.131× at j=1175)。勝者種切り替わり 303 メンバー
   (全て hi=shadow → true=diag-shared): n=2 break の j ≡ 0 (mod 4) と
   n≥2 の hump 帯 (打ち切り族は hump でも span-1 を取りこぼす)。
7. **coverage 法則の全域クロス集計 (addendum) [COMPUTED]**: K2857 命題 D5
   の必要条件方向 (hi が span-1 勝者窓を取りこぼす ⟹ spread = 3s − F₂ − F₃
   > 6.055) は全域 303/303 で成立 (min spread 6.5319)。逆方向 (span-1 生存
   ⟹ spread ≤ threshold) は hump 帯 s* ≈ 0.36–0.43 の 13 メンバーで拡張
   しない: 打ち切り族が coset 標準構成 (s*, 1−3s*, s*, s*) でない span-1 窓
   を spread 6.076–6.289 で含み hi の勝者窓になる (s* > 1/3 で 1−3s* < 0
   退化が原因)。D5 自体 (break 領域 s* ∈ (0.15, 0.26) 検証済み) は無影響。

## エピステミック状態

- 本キットの全数値: [COMPUTED] (1260 メンバー完全・決定性 3 点)
- K2857 補題 D0〜D3・命題 D4/D5: [PROVED] のまま (本項目は検証範囲の
  拡大であり証明の追加ではない)
- 全 j ≥ 41 の no-resumption: 引き続き [CONJECTURE]
  (厳密スイープ j ≤ 1300 は真候補集合の下で再成立・
  無条件証明書は j ≤ 266 + 構造 6 点のまま)
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費
