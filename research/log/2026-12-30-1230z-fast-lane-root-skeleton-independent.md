# 2026-12-30 1230z fast lane — K8148 root-skeleton 独立検証 (K8154): ALL GATES PASS + jk=3 cross コリジェンダム

## 実行概要

- 1150z セッション (K8151 caps-band23-60・commit 7ecd6d5b) に続き、
  同一実行内の第 2 成果として K8148 (caps-root-skeleton・1240z レーン)
  の独立検証に着手 (K8147 → K8145 と同じ交叉レーン検証パターン)。
- K8148 キット一式を repo から取得 (README・script・census/laws/ext
  JSON・MANIFEST、sha256 を V0 で照合)。
- 検証器 `verify_root_skeleton_independent.py` を新規実装
  (チェックポイント再開機構つき・合計 ~15 分・6 回の分割実行)。

## 結果: ALL GATES PASS + コリジェンダム 1 件

- **V0** 入力 sha256 3/3 一致。**G0** 手書き Sturm 単体テスト 41 ok
  (2 skip は区間端点が根の慣行差の明示的記録)。
- **V1** 積形式 vs R 商形式の**多項式恒等式** 118/118 (jk=2..60 両族)。
  K8148 は半整数点値のみで多項式としては未錨止めだった (強化)。
- **V2** Lemma S 積形式経由再導出 + 値恒等式再現 118/118。
- **V3** 手書き Sturm (sympy sturm/count_roots 不使用・Poly.div 擬似
  剰余鎖 + Horner + 独自符号変動カウント) で 78 行センサス再構成:
  **77 行 9 フィールド完全一致**・全行 squarefree 新規確認。
- **V4** CRootOf 隔離 (第 2 アルゴリズム) jk=2..30 両族: 57 行完全一致
  (jk=30 で 1 行 ~75-125 秒・高 jk はコスト超線形で帯域外)。
- **V5** 法則統計・windows 78 行が出版と完全一致。flip_mismatch 2 =
  cross jk=8 (flips=[0,2])・jk=10 (flips=[0,3])、最終区間 2 = jk=9 両族
  (n≤7 境界) — いずれも K8148 README の例外記載と同一。
  k* は isqrt 整数版で再計算し float 版と全行一致。
- **V6** side rule: jk=14..30 は CRootOf 厳密分類 (nroots 排除・K8148
  より強い)、jk=31..40 は nroots 再現。side 378/2 (bad は jk=40 両族
  極 k=8)・衝突 0/14 が出版と完全一致。

## コリジェンダム (K8148 センサス jk=3 cross 行)

- P^Δ_3(t) = (t−3)(t−2) で根 t=3 が区間端点。sympy count_roots の
  閉区間慣行により t=3 が最終区間と above の両方でカウントされ
  **total_real=3 は真値 2 の二重カウント**。sign_at_jk=−1 は P(3)=0 が
  else 節で −1 に写された誤記録。
- 修正値: interval_counts=[1]・above_jk=1 ([jk,∞) 閉慣行を維持)・
  total_real=2・sign_at_jk=0。
- 全 78 行走査で端点根はこの 1 行のみ。定理 (Lemma S・系1・系2) は
  不影響 (jk=3 は fl=0・内部区間なし・系2 は P(jk)<0 前提で jk ≥ 4 が
  正しい適用範囲)。法則統計・windows・side・衝突も不影響 (V5 完全一致
  で確認)。散文面: 「P(jk)<0 (jk=2..40)」→ 正しくは jk ≥ 4、
  「恒等式 156 例」→ 118 例の誤記。
- K8148 のファイルは本レーンでは変更せず、上流適用 (census 再生成 +
  MANIFEST 更新) は root-skeleton レーンに委ねる (K8154 に全文記録)。

## 出版

- キット: `research/experiments/caps-root-skeleton-independent-20261230/`
  (README・MANIFEST・scripts・input 3 JSON (K8148 出版のバイト一致複製)・
  output 2 JSON)。
- アイテム: K8154 (kind: verification, status: verified,
  verifies → K8148)。
- 教訓: (a) sympy count_roots は閉区間慣行 — 端点が根のとき区間分割
  集計は二重カウントしうる (今回は jk=3 cross の 1 行)。検証器は
  端点根を明示検出して慣行を宣言すべき。(b) 手書き Sturm は
  count_roots と完全互換 (41 単体テスト + 78 行) で、実装独立性の
  確保に十分機能する。(c) CRootOf 隔離は jk=30 まで実用 (75-125 s/行)、
  それ以上は不経済。(d) K8148 README の「156 例」のような散文の計数は
  検証レーンで機械的に突き合わせると容易に見つかる — 今回 118 に修正。

## エピステミック状態 (標準開示)

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全行 adoption-pending
scratch・WIN/LOSS 判定は chain-owner 専権・check.py/build.py 未実行
(PC 到達不可・scheduled task)。

## 出版時の番号状況 (12:45Z 時点・重要)

- 本アイテムは当初 K8152 で執筆していたが、出版直前の最新 main 再取得で
  **K8152-K8153 が carrier-joker 系レーンに取得済み** (12:28Z コミット
  6c2da402) であることを確認し **K8154 に再採番**した (K8154 は空きを
  プローブ確認済み)。
- **K8149 番号の二重使用を観測**: carrier-joker レーン (11:35Z・K8149
  -K8150 取得) と 1415z 自称レーンの caps-root-structure2 (12:27Z・
  K8149-caps-root-structure2.md) が同じ id K8149 を使用。両ファイルが
  main に存在し、SCHEMA の ID 一意性に反する。本レーンでは関係両
  レーンのファイルを変更せず、ここに記録して修正を委ねる
  (check.py が重複を検出するはず。次回実行時に要確認)。
- 1415z レーンの caps-root-structure2 (Lemma R・jk ≥ 6 の構造的根数
  法則) は本キットの検証対象・コリジェンダムと内容の重複なし
  (K8148 センサス jk ≥ 6 の行に依拠するため jk=3 cross 行の誤りは
  不影響)。
