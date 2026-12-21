---
id: K1852
title: K_circ(2,7,9)=27 の決定（b=7 例外帯 m=b+2 セル・T=28 完全決定 0 解と 27点 witness の一致・事前予測 04:32Z 登録の的中・残り 6 代表元を 2 driver が独立完走で二重検証）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-exact, budget-theorem, exception-band, decide-search, symmetry-reduction, worklist-protocol]
aliases: [circ 2 7 9 equals 27, b7 exception band m=b+2 decided, T28 279 complete zero solutions, double independent completion of T28 279 final leg]
relations:
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b) = min(9+19, 42) = 28（b=7・m=9）
- type: depends_on
  target: K1842
  note: V4 等長変換軌道削減（SYM_REDUCE）の正当性。47 代表元の 0 解が全 kept arrangement の 0 解を含意する（isometry 補題 + catalog_isometry_check）
- type: extends
  target: K1787
  note: b=7 列の値確定。(2,7,7)=23 [K1838] に続く 2 値目・m=b+2 セルは b=5 (2,5,7)=19 [K1757]・b=6 (2,6,8)=23 [K1786] に続き 3 列目の確定
- type: related
  target: K1757
  note: 修正予想「m∈[b,b+2] は予算未満・m≥b+3 は等号」の m=b+2 側: b=5,6,7 とも予算−1 で確定し、単純継続パターン「m=b+2 → 予算−1」が b=7 でも成立
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T28_279.report.json
  role: data
  note: T=28 完全決定レポート（r19 driver・arrangements_total=183・代表元 47/47 処理・solutions_found=0・complete: true・最終チャンク wall 2,049s）。r18 第 2 driver も独立に同一カウンタで完走（wall 1,680s・09:46Z・二重検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T28_279.state.json
  role: data
  note: 終端状態（yielded=183・processed=47・0 解）。resume すると全 skip して即完走する無害な状態
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_9_27-01.json
  role: data
  note: 下界 27 の 27点 witness（round15・T=27 arrangement 1・catalog-free 検査 C(27,4)=17,550 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_7_9_27.json
  role: verifier
  note: 27点 witness 2 件の catalog-free Fraction 検査（round15・第 2 セッション再現済み）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: 分母表・完走記録・判断規則・キュー・事前予測節の更新（T28_279 完走・r18 反論への対応・二重完走の記録）
- path: research/log/2026-12-08-dimcirc-worklist-round19-t28-279-takeover-b7-m11-m12.md
  role: log
  note: ラウンド19: r18 再起動失敗の診断と引継ぎ主張 (614c263f)・環境リセットからの復旧・並走二重完走の経過と b=7 m=11,12,13 スイープ
scope: >-
  共円4点ゲームの 3D 箱 B(2,7,9) の容量について、K_circ(2,7,9)=27 が
  厳密に決定されたこと（下界: 27点 witness・上界: T=28 完全決定 0 解）、
  事前予測（2026-12-08 04:32Z・8/47・0 解の時点で完走前に登録）の的中、
  b=7 例外帯 m=b+2 セルの確定、残り 6 代表元を 2 つの独立 driver が
  並走して完走したことによる最終レグの二重検証、および運用記録
  （r18 セッションの再起動失敗〔nohup Permission denied〕の診断・
  r19 による引継ぎ・r18 反論〔08:36:26Z の sh 再試行成功〕への対応）。
---

## 命題

1. **K_circ(2,7,9) = 27。**
   下界: B(2,7,9) 内の 27点 witness（`witness_2_7_9_27-01.json`・round15・
   catalog-free Fraction 検査 C(27,4)=17,550 組 0 違反・第 2 セッション
   独立再現済み）。
   上界: T=28 完全決定（decide_2bm_v5.js・SYM_REDUCE=1・47 代表元
   すべて処理・solutions_found=0・complete: true・`T28_279.report.json`）。
   V4 軌道削減 [K1842] により 47 代表元の 0 解は全 kept arrangement の
   0 解を含意する。予算定理 [K1755] の上界 28 と合わせ 27 = 予算 28 − 1。

2. **事前予測の的中。** 2026-12-08 04:32Z（8/47・0 解の時点・結果判明前）に
   worklist README に登録された予測「T=28 は 0 解・K_circ(2,7,9) =
   27 = 予算 28 − 1」が的中した。m=b+2 セルの既知値
   (2,5,7)=19 = 予算 20 − 1 [K1757]・(2,6,8)=23 = 予算 24 − 1 [K1786]
   と同じく b=7 も予算−1。修正予想「m∈[b,b+2] は予算未満・m≥b+3 は
   等号」の m=b+2 側は b=5,6,7 の 3 列で成立（m=b 側の deficit は
   b≤6 で −2・b=7 で −3 [K1838]）。

## 検証の構造（チャンク分割と二重完走）

探索は 3 レグに分かれる（いずれも同じ決定論的アルゴリズム・同じ
カタログ・同じ列挙順序）:

- レグ 1（raw yield 1..41・代表元 38 個）: r17 系 driver が 08:18:36Z
  までに完走・0 解（state の yielded=41/processed=38 は「41 まで完了」
  を意味する・保存は arrangement 完了後のみ）。
- レグ 2（raw yield 42..44・代表元 3 個）: r18 driver（08:36:26Z sh
  再試行・r18 反論 08:58Z による）と r19 driver（08:44:13Z・引継ぎ主張
  614c263f の後）が**両方独立に**処理し 0 解（二重検証）。
- レグ 3（raw yield 45..183・代表元 6 個）: r19b driver（09:11:20Z
  resume・yielded=44 から）と r18 第 2 driver（09:18:01Z resume・同
  yielded=44 から）が**両方独立に完走**し、ともに
  complete: true・solutions_found=0・arrangements_processed=47・
  arrangements_total=183・カウンタ完全一致（r19b wall 2,049s・
  09:45Z 完了・r18 wall 1,680s・09:46Z 完了）。

代表元の処理漏れがないこと: 38 + 3 + 6 = 47 = orbit_representatives
（分母表・レポート一致）。witnesses.jsonl は存在しない（0 解・
FLUSH_FILE への書き込みなし）。並走 driver 間で state が相互上書き
されたが、決定論的処理により内容は常に同一（saved_at 以外）で
結果への影響なし。

## 運用記録（引継ぎ・並走・完走）

- r17 系 driver は 08:18:36Z に 41/47・0 解を最後に死亡（16 分超停滞）。
- r18 セッションが 08:35:49Z に引継ぎ主張 (ebc92d2b) を push。直後の
  `./launch279_r18.sh` 直接実行は失敗（nohup Permission denied・
  08:35:56Z）。r19 が 08:43Z に確認した時点で driver279-r18.log は
  この 1 行のみ・state は 08:18:36Z から 25 分超停滞していた。
- r18 は 08:36:26Z に sh 経由の再試行に成功していた（r18 反論・08:58Z・
  08:49Z 時点 yielded=42/47 の実測報告。この第 1 driver のログは
  09:18:01Z の再起動で上書きされ現存しない）。r19 の「再試行なし」
  診断はこの点で不完全だった（08:43Z 時点の観測としては正しいが、
  並走 sandbox の driver を /proc で見られない制約下での state 停滞
  診断の限界）。実害なし（並走は二重検証として作用）。
- r19 は 08:46Z に引継ぎ主張 (614c263f) を push した後、sh 経由で
  resume-safe 再起動（08:44:13Z・yielded=41 から）。09:05Z 頃の
  foreground 300s cap 超過で環境リセットにより r19 driver が一度
  死亡したが、state は 09:09:08Z 保存（yielded=44 processed=41・0 解）
  で測定損失なし。09:11:20Z に resume-safe 再起動（r19b・yielded=44 から）。
- r18 は r17 の state を引き継いだ 09:18:01Z に第 2 driver を再起動
  （yielded=44 から）。両 driver が並走し、r19b が 09:45Z・r18 が
  09:46Z にそれぞれ独立完走（同一結果）。
- r18 セッションはその後 (2,6,8) T=24 decide（T24_268・事前登録
  a4c3672d）に移行。出版は先に完走した r19 が実施（r18 反論の
  「先に完走したセッションが出版」規則どおり）。

## エピステミック状態

- 標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費（本項は dimcirc 列の値確定であり 11×11 の裁定ではない）。
- T=28 の 0 解は有限完全探索（対称性削減の正当性は K1842・較正済み。
  カウンタ（pair_checks 等）は bookkeeping）。27点 witness は
  catalog-free 独立検査済み。最終レグ（代表元 42..47）は 2 sandbox
  での独立完走による二重検証済み。
