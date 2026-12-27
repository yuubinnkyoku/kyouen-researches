# 2026-12-27 K番号重複の全数センサス: 27件・正典判定つき (long-lane)

- 実行: long-lane 0005z枠追作業（lightweight環境・GitHub code search/list_commits API）。
- 背景: K3487衝突記録（`research/log/2026-12-26-k3487-cross-lane-id-collision-note.md`）とK3397/K3399解消実績（`research/log/2026-12-26-k3397k3399collision-0645z.md`）を受け、repo全体で同種の番号二重使用が他にも潜在していないかを全数監査した。

## 1. 手法と限界（誠実記録）

- GitHub code search（`"id: K0x"` 番号帯phrase検索・`path:research/knowledge/items`・ページネーション）で items/ 約3,238ファイルを列挙し、ファイル名K番号でグループ化。K1帯は検索1000件上限のため10分割。
- 限界: 検索インデックスのラグ（削除済みゴースト・新規未収録）、ページ重複による取りこぼし、ファイル名とid:の不一致（misfile）は本手法では検出不能。**権威ある検証はネイティブ check.py**。本センサスは cleanup の作業台帳であり、単独で registry 整合性を保証しない。
- 機械可読版: `results/k_number_collision_census_20261227.json`。

## 2. 結果: 27件の重複番号（54ファイル・全て実在確認済み）

正典判定は AGENTS.md「mainに既に存在するK番号は変更しない」+ K3397/K3399実績の後着改番規約により、**初回コミット時刻の早い方を正典**とした。

| K | 正典（先着） | 改番対象（後着） | 先着 | 後着 | 参照数 |
|---|---|---|---|---|---|
| K1658 | row-full-maximal-counts | modulus-barrier-movoid-relaxations | 12-04 15:20 | 12-04 15:49 | 78 |
| K1670 | q2w-census-all-w-prefix-induction | three-row-q4-f-table-ext | 12-04 19:42 | 12-04 19:57 | 32 |
| K1688 | coplanar-5x5x6-capacity | even-q-census-refutes-conjecture | 12-05 05:00 | 12-05 05:18 | 31 |
| K1711 | four-row-q6-subwall-level-table | four-row-q7-allfull-bonferroni | 12-05 18:41 | 12-05 19:24 | 38 |
| K1730 | four-row-q5-full-row-16-mstar-7 | lemma-s-local-core-width-tau-b | 12-06 07:31 | 12-17 04:08 | 19 |
| K1731 | w33-orbit-decomposition-two-covers-two-classes | c1-template-determinant-boundary-refuted-restricted | 12-06 07:36 | 12-17 04:08 | 29 |
| K1732 | q4q-complete-m-ovoid-spectrum-conjecture | c2-k1-contig-conjecture-refuted-mod4-restricted | 12-06 08:33 | 12-17 04:08 | 31 |
| K1733 | q4q-direct-quadric-duality-verified | c4-candidate-b-2207-status-restricted | 12-06 08:46 | 12-17 04:08 | 29 |
| K2151 | ab-budget-tightness-saturation | ab-box-saturation-parity | 12-12 01:12:27 | 12-12 01:13:13 | 38 |
| K2156 | extension-class-is-a-linear-map | 2d-strips-a4-a5-diagonal-refuted-v3 | 12-12 02:45 | 12-12 04:10 | 22 |
| K2323 | master-universal | sporadic-jn-proofs | 12-14 10:53:32 | 12-14 10:54:20 | 22 |
| K2413 | tsmi-xrule | diag-vertex-odd | 12-15 18:59 | 12-15 19:01 | 31 |
| K2512 | cap-gram-rank-lemma | three-row-q4-k0351-mathcore-audit | 12-16 09:07 | 12-16 10:58 | 11 |
| K2520 | cubic-surface-27-lines-gq24-dictionary | width85-p34-exact | 12-16 10:53 | 12-16 11:18 | 51 |
| K2573 | failure-structure-theorems | m65-grind-tier-e1e8 | 12-17 09:53 | 12-17 10:08 | 24 |
| K2574 | canon-grind-tier1-e8 | m65-on-65-canon-grind-progress | 12-17 10:08:31 | 12-17 10:30 | 12 |
| K2641 | n11-safe-layers-6-7-8 | cased-census-1e15-pure12-famA26columns | 12-18 21:15 | 12-18 22:03 | 7 |
| K2754 | tlogt-universal | s52-prescan | 12-21 01:13 | 12-21 01:51 | 20 |
| K3248 | grid-gside-witness-consume | grid-tight-witness-gside | 12-25 08:44 | 12-25 08:57 | 26 |
| K3290 | y0-projective-orbit-gsp-min-overlap2 | genmin-odd | 12-25 18:55 | 12-25 22:05 | 66 |
| K3291 | singer-invariant-m4-covers-indecomposable | odd-mstar | 12-25 18:55 | 12-25 22:12 | 42 |
| K3292 | y0-overlap2-near-repair-bounded-unsat | mixmstar | 12-25 18:55 | 12-25 22:16 | 45 |
| K3293 | disjoint-2cover-trivial-stabilizer | mixcen | 12-25 19:28 | 12-25 22:19 | 53 |
| K3294 | pseudo-involution-invariant-line2-covers | wtdist | 12-25 19:28 | 12-25 22:22 | 36 |
| K3295 | f7-boolean-macaulay-gate-negative | multexcl | 12-25 19:28 | 12-25 22:30 | 10 |
| K3473 | a19-trade-compact-pattern175-all-infeasible-conditional-lower-bound20 | qqfirst | 12-26 16:45 | 12-26 18:01 | 18 |
| K3487 | two-token-tail-regime-corollary | two-token-y24-parametric-closed-form-fit | 12-26 21:30:34 | 12-26 21:30:57 | 50 |

（初回コミットSHA・時刻の全数はJSON版に収録。参照数は番号のrepo全体文字列照合総数。）

- **K3487のみ既記録**（21:49 note）。他26件は未記録の潜在衝突。
- 特記事項: K1730..K1733の後着4件は同一コミット 2387a9eb（12-17 04:08:54Z）で一斉出版。K3290..K3295の後着6件（genmin-odd, odd-mstar, mixmstar, mixcen, wtdist, multexcl）は 12-25 22:05..22:30 のfastlane/pellband系出版で、18:55..19:28のw37系と衝突。K2151（46秒差）・K2323（48秒差）・K3487（23秒差）は純粋な同時出版レース。
- いずれの衝突も両命題の内容自体には問題がない（番号管理の問題）。

## 3. K3487参照影響範囲の完全確定（前回noteの未完部分）

参照50ファイルを全文脈で分類した（監査時点の検索結果。本日のlong-lane出版ファイルも正典tail則参照を含む）。

- **正典tail則参照（保持）30ファイル**: y23 battery系（verify_y23_preflight/c2b/c11r_dp/c11r_census・各audit・report・log・takeover宣言・c2b/c11r-census/c11r-dp/preflight各log）、tail-regime-corollary実験一式（report・verify_tail_corollary.js・audit.json・log・claim）、identity-cases/band-rows/beyond-rows/ladder-rows各report・audit、K3502（canonical明記）・K3503（depends_on target = 証明済みtail則）各item、衝突note自体。
- **y24 fit参照（改番時に更新）20ファイル**: item本体、K3488 item（relations target + B子fit依存記載）、K3489 item（evidence "after K3487 (y=24)"）、K3490 item（relations extends target = y=24 fit・evidence・audit.json記載）、y24/y25/y27/y28 fit各log、general-y-conjecture log、fastlane-z12y4 log（行39のみ。行4のtail則参照は保持）、y24/y25/y26/general-y各実験report・cand24.js・cand25.js・audit.json群。全ファイルリストはJSON版。
- relations判定例: K3490のextends target K3487はnote文「y=24 fit (engine 85,560点)」でy24 fit指す→改番。K3503のdepends_on target K3487は「証明済み |X|=2 tail則に条件付き」→保持。
- **空き番号**: 監査時点で K3494..K3499・K3504・K3505 は未使用（検索インデックスベース。実行時に最新mainで再確認必須）。
- 実験kit内の旧番号表記はK3397/K3399実績では「歴史的記録として残す」（MANIFEST-sha256整合性）扱い。K3487 noteはreport/log更新を提案しており、両スコープの調整は実行レーンが判断（JSON版に注記）。

## 4. 残作業（native-capable runへ引き継ぎ）

1. 26件（K3487以外）の参照分類 → 後着ファイルの改番（新ファイル名+id更新+改番記録relation追加）・旧番号item削除・参照更新。手順はK3397/K3399実績コミット（8ab8a6f2・a185e94f・5d1bb9ca・615e7568）に準拠。
2. 全改番後に慣例の統合確認（uv sync / check.py / unittest / build.py / git diff --exit-code -- README.md research/knowledge/generated）。
3. なお generated/ は現状 K0237 時代から未再生成（約3,000項目未反映・K3487参照なし）。改番作業自体には影響しないが、次回ネイティブbuild.pyで一括更新される見込み（K3397/K3399 log記載の「checkoutなし慣例」と整合）。

## 5. 影響

- 番号の二重使用は registry 整合性の問題であり、命題の内容・証明・実験の有効性には影響しない。正典側の成果はすべて無傷。
- **11×11空盤は UNKNOWN 不変。verdicts 不消費。K1258はobservedのまま。**
