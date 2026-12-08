---
id: K1902
title: K_circ(2,7,8) = 25 決定（T26_278 decide 完走・0 解・1036/1036 V4 代表元・3 セッション chunked resume・カタログ独立再生成 byte-exact）— 下界 25点 witness（round22b・再検査 PASS）と上界「26点安全集合なし」（K1755 予算空間の完全列挙）で確定・転置 [K1858] で (2,8,7) = 25 も同時決定・b=7 列の確定値は m=7:23・m=8:25・m=9:27 となり予算 (m+3b−2) との差は 3,2,1 と単調収束（m=10 {28,29}・m=15..18 予算等号）・b=8 列 m=7 セルも 25（予算 29 − 4）で確定
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b7-row, complete-enumeration, decide-v5, symmetry-orbit-reduction, transpose-symmetry, exception-band, chunked-resume]
aliases: [278 25cap decided, T26_278 complete, b7 row m8 cell decided, 287 25 transpose]
relations:
- type: depends_on
  target: K1755
  note: 予算定理（行 cap 3・Sum2 distinct ≤ 2m−3 = 13）。26点安全集合はすべて v5 探索空間（arrangement × sliceConfigs）に含まれるため 0 解完走は上界 K ≤ 25 を与える
- type: depends_on
  target: K1759
  note: 全 3 軸対和補題（y 列予算 2b−3 = 11・x-line rectangle ≤ 1）。v5 の cap0/cap1 枝刈りの正当性
- type: depends_on
  target: K1842
  note: v5 V4-isometry 軌道縮約（kept 2058 → 代表元 1036・catalog_isometry_check で目録の V4 不変性を機械検証済み）。代表元上の 0 解は全 arrangement 上の 0 解を含意
- type: depends_on
  target: K1787
  note: (2,7,8) T=27 完全決定 0 解（v2・decide_2_7_8_T27_v2.json）で上界 26 が既出。本項目の T=26 完走と合わせて上界 25。例外帯 m=b+1 の b=7 セル
- type: related
  target: K1858
  note: 転置対称性 K_circ(2,8,7) = K_circ(2,7,8)。(2,8,7) = 25 も同時決定（b=8 列 m=7 セル・予算 29 − 4）
- type: related
  target: K1897
  note: b=7 列の現況。m=7:23 [T24_277]・m=8:25（本項目）・m=9:27 [T28_279]・m=10 {28,29}・m=11..13 {cap−1,cap}・m=14 {32,33}・m=15..18 予算等号 34/35/36/37・m=19 {37,38}・m=20..22 {cap−1,cap}
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T26_278.report.json
  role: verifier
  note: 最終レポート（complete: true・solutions_found: 0・arrangements_total 4109・processed 1036/1036 代表元・symmetry_skipped 1022 = 2058−1036・3 型すべて 0・pair_checks 179,396・wall_ms 186,513 は r36 最終 chunk のみ）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T26_278.state.json
  role: data
  note: 終端 state（yielded=4109・processed=1036・solution_count=0・saved_at 2026-12-08T20:33:26Z）。resume すると全 yield を skip して同一計数で即完走する無害な終端状態（r36 で実測確認・resume_terminal_check）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T26_278.final_chunk_r36.log
  role: data
  note: r36 最終 chunk の生 transcript（resume banner・SYM_REDUCE kept=2058 reps=1036・prog 1026..1036・最終 report・11 代表元を 186.5 秒で完走）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_278_25_r36.json
  role: verifier
  note: 下界 witness の closeout 再検査（wcheck27.py 変更なし・fresh run）。25点 witness [round22b] と転置 witness の両方で catalog-free Fraction C(25,4)=12,650 組 0 違反・catalog 交差 contained=0（30,716 quads）・構造 PASS
- path: research/log/2026-12-08-dimcirc-round36-278-25cap-decided.md
  role: log
  note: 経緯（takeover 事前登録・カタログ独立再生成 byte-exact・最終 chunk・終端 resume 整合確認・出版手順）
- path: research/log/2026-12-08-dimcirc-round36-t26278-takeover-prereg.md
  role: log
  note: 事前登録（判断規則・0 解予測は r28/r34 を継承・結果判明前に push）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列 m=8 セル
  {25,26} の決定。上界は K1787 の T=27 完全決定（0 解 → ≤ 26）と
  本項目の T=26 完全決定（0 解 → ≤ 25）の積み重ねで、下界は round22b の
  25点 witness（三重検査・本 closeout で再検査 PASS）。両者の一致により
  K_circ(2,7,8) = 25 が決定し、転置 [K1858] で K_circ(2,8,7) = 25 も
  決定。T=26 の完全列挙は K1755/K1759 の既証明な空間制約で枝刈りした
  v5 パイプライン（V4 軌道縮約 [K1842]・3 セッションにわたる chunked
  resume・計数は公開 snapshot 系列と単調）で実施。11×11 空盤・
  19 roots には影響しない。
---

## 結果

**K_circ(2,7,8) = 25（決定）**・**K_circ(2,8,7) = 25（転置・同時決定）**。

- 上界: K_circ(2,7,8) ≤ 26 [K1787・T=27 完全決定 0 解] に加え、
  **T=26 完全決定 0 解（本項目）で K ≤ 25**。
- 下界: 25点 witness [round22b・anneal F25 seed 278303・三重検査]。
  closeout 時に wcheck27.py で再検査（catalog-free Fraction 12,650 組
  0 違反・catalog 交差 contained=0・構造 プロファイル (3,2×9,1×4)・
  Sum2 12 distinct ≤ 13）。
- **T=26 完全決定 (T26_278・v5 SYM_REDUCE)**: arrangements_total 4109・
  kept 2058・**V4 代表元 1036 をすべて処理**（symmetry_skipped 1022 =
  2058−1036・処理漏れなし）・3 型
  (22222222222211 / 22222222222220 / 32222222222111) すべて 0 解・
  pair_checks 179,396・**solutions_found = 0・complete: true**。
  0 解は代表元上のみならず全 arrangement 上で成立（V4 isometry と
  catalog の V4 不変性 [catalog_isometry_check] により skipped 成分の
  解は代表元の解の鏡映像）。

### 実行の完全性（3 セッション chunked resume）

- 探索は r22b (12:1xZ) → r28 (14:36Z 一時停止 → 16:50Z 再開) → r34
  (17:41Z env reset を resume で生存) → **r36 (20:30Z takeover・残り
  11 代表元を 186.5 秒で完走)** の 4 chunk 構成。
- state 計数は公開 snapshot 系列（12:11Z 463 → 12:30Z・17:07Z 681 →
  17:46Z 827 → 18:41Z 1025 → 20:33Z 1036）で単調・分母（yielded 4109・
  kept 2058・代表元 1036）は count_arrangements.js の確定値と一致。
- **カタログ独立検証**: cat_2_7_8.json（112 点・30,716 quads）を
  box_catalog.js で独立再生成し **byte-exact 一致**（sha256
  9176f78741683733362e086c6ad94060ae02d2d07991faa65b6678897caacfc6
  両者同一・cmp 0 差分）。b=7 カタログ 4 箱は K1787 で 3 実装検証済み。
- **終端 state 整合**: 終端 state から resume すると全 4109 yield を
  skip して同一計数（pair_checks 179,396・3 型 0・complete: true）で
  即完走することを確認（wall 698ms・resume protocol の動作確認）。
- 較正履歴: v5 は (2,6,6) T=20 で v3/v4 出版 witness を完全再現
  [K1842]・v4 chunk 分割は (2,6,6) T=20 の全計数・witness を再現。
  同一パイプラインの T24_277・T28_279 完走は出版済み（T28_279 は
  2 driver 独立完走で計数完全一致）。

### b=7 列の現況と例外帯の構造（観察）

| m | K_circ(2,7,m) | 予算 m+3b−2 | 差 |
|---|---------------|-------------|-----|
| 7 | 23 [T24_277・T25 v2] | 26 | 3 |
| 8 | **25（本項目）** | 27 | 2 |
| 9 | 27 [T28_279] | 28 | 1 |
| 10 | {28,29} | 29 | {1,0} |
| 15..18 | 34/35/36/37 [K1876/K1897] | 34/35/36/37 | 0 |

予算との差は m=7,8,9 で 3,2,1 と単調に収束し、m=10 で {1,0}、
m=15..18 で等号。m ≤ b+1 の例外帯は m が小さいほど深く、m=b+2 で
予算−1、m≥b+8 付近で等号に到達する（有限観察・一般則としては
未証明）。転置側 b=8 列の m=7 セルは 25（予算 29 − 4）で、
b が大きい列ほど例外帯が深い。

## エピステミック状態

- 上界・下界とも厳密（完全列挙は既証明の空間制約に基づく・witness は
  catalog-free 厳密検査）。SA・ヒューリスティックは本項目の証拠に
  含まれない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- 事前予測（r28 14:36Z・r34 16:50Z・r36 20:3xZ・いずれも結果判明前）:
  「完走 0 解 → K = 25」が 3 回連続で登録され、結果は予測どおり。
