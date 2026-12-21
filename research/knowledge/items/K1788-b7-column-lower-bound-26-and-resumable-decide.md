---
id: K1788
title: K_circ(2,7,10) ≥ 26 (新規下界 witness・catalog-free 検査済み)、greedy witness の極大性補題、再開可能 decide v4 ((2,6,6) T=20 3 チャンク較正で v3 出版値と完全一致)、(2,7,7) T=24 チャインド完全決定の開始 (worklist)
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, lower-bound, greedy-maximality, resumable-search, b7-column]
aliases: [b7 column lower bound 26, greedy maximality lemma, decide v4 resume, T24 chain]
relations:
- type: extends
  target: K1787
  note: b=7 列 round9 の続き。(2,7,10) の下界を埋め込み 25 から 26 に更新 (上界 ≤29 は不変)。round9 の extend_witness 陰性の greedy-base 分を極大性補題で構造的に説明。
- type: depends_on
  target: K1755
  note: 予算定理 (上界 ≤29 の出所・v4 の前提補題)
- type: depends_on
  target: K1759
  note: 全 3 軸対和補題 (decide v1-v4 共通の前提)
- type: related
  target: K1786
  note: decide_2bm v2 → v3 (K1787) → v4 (本項) の系統。v4 は探索空間・カウンタを v3 と同一に保つ
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/decide_2bm_v4.js
  role: verifier
  note: v3 + resume/state チャンク実行。RESUME_FILE で state.yielded 個のアレンジメントをスキップして再開 (arrangements() は純関数なので再列挙コストは無視できる)。SAVE_INTERVAL_MS ごとに原子的 state 保存。較正: (2,6,6) T=20 を 3 チャンク (15s kill ×2 + 完走) で実行し published v3 レポート (cal_2_6_6_T20_v3.json) と全カウンタ・solutions_by_type・witness が完全一致。
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/greedy_2bm_T2.js
  role: verifier
  note: iterated greedy (交互に best seed バイアス restart と乱数 restart) + best-so-far 原子 flush + WARM_FILE 続行。衝突追跡は greedy_2bm_T.js と同一。witness は報告時に全カタログ再検査。較正: (2,5,8) T=21 で best 20 (published greedy 同水準)。(2,7,10) T=29 seed 777 で 26 点 witness (150k restarts・complete)。
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/extend_any.js
  role: verifier
  note: base witness に k 点を追加する全列挙 (addable フィルタ + DFS + 全カタログ再検査)。
- path: research/experiments/dimcirc-b7-round10-20261207/output/greedy_2_7_10_T29_s777.json
  role: data
  note: (2,7,10) 26 点 witness (seed 777・150k restarts・best_size 26・witness_reverified_full_catalog: true)
- path: research/experiments/dimcirc-b7-round10-20261207/output/wcheck_2_7_10_26.json
  role: data
  note: 26 点 witness の catalog-free Fraction 検査 (witness_check.py): C(26,4)=14,950 組・禁止組 0・safe。よって K_circ(2,7,10) ≥ 26 は厳密。
- path: research/experiments/dimcirc-b7-round10-20261207/output/extend_round10_report.json
  role: data
  note: 5 base (round9 greedy witness 3 件・本項 26 点 witness・(2,6,9) 25 点 decide witness の (2,7,10) 映像) の拡張陰性。すべて addable_points == 0 (greedy base は極大性補題により構造的・decide witness は K+1 不能により自明)。
- path: research/experiments/dimcirc-b7-round10-20261207/output/cal_v4_2_6_6_T20_chunked.json
  role: data
  note: v4 3 チャンク較正レポート (resumed_chunks: 1)。published v3 値 (6699/3357/485874/407944/453912/8 解) と完全一致。
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T24_277.state.json
  role: data
  note: (2,7,7) T=24 チャインド完全決定 chunk 1 の state (yielded=110・processed=110・pair_checks=14,580・解 0)。未完。再開プロトコルは同 directory の README.md。
- path: research/log/2026-12-07-dimcirc-round10-b7-lowerbound-v4.md
  role: log
  note: 発見順・環境リセット 1 回の再現記録・判断
scope: >-
  共円 4 点ゲーム 3D 箱 B(2,7,m) 列の下界 1 更新 ((2,7,10) ≥ 26)、
  greedy witness の極大性補題 (全称・構成的証明)、base 固定 k 点拡張の
  完全列挙による陰性 5 件、decide v4 (チャンク再開可能・較正済み)、
  (2,7,7) T=24 完全決定のチャインド worklist 開始。
---

## 命題

1. **K_circ(2,7,10) ≥ 26**。greedy_2bm_T2.js (seed 777・150k restarts・
   complete) の 26 点 witness が全カタログ再検査を通り、独立の
   catalog-free Fraction 検査 (witness_check.py・C(26,4)=14,950 組・
   禁止組 0) も PASS。既知の下界 (埋め込みで ≥ 25) を +1 更新。
   上界は K1787 の予算上界 ≤ 29 のまま。値の区間は {26,...,29}。
2. **greedy witness 極大性補題 (全称)**: greedy_2bm_T.js /
   greedy_2bm_T2.js の停止状態 chosen は常に極大 (どの未選択点も
   3 点既選択の禁止 4 点組を持つか conflict>0)。証明: greedy は点を
   順に追加し、点 p の追加が拒否されるのは (i) p を入れるとある禁止
   組の 4 点が揃う (その時点で 3 partner が既に chosen) か (ii)
   conflict[p] > 0 (p を第 4 点とする禁止組の 3 点が chosen) のいずれか。
   chosen は以後減らないので終状態でも全未選択点は追加不能。□
   系: greedy witness を base とする任意の k ≥ 1 点拡張は自明に陰性。
3. **5 base の拡張陰性 (完全列挙)**: extend_any.js により、round9 出版
   greedy witness ((2,7,7) 23・(2,7,8) 24・(2,7,9) 25)、本項の 26 点、
   (2,6,9) 25 点 decide witness の id 映像 base のすべてで
   addable_points == 0。b=7 witness の不存在は主張しない (構成ルートの
   消極的情報)。
4. **decide_2bm_v4.js (ツール・較正)**: v3 と同一の探索空間・補題・
   カウンタで、resume (yield 数スキップ) と周期 state 保存を追加。
   (2,6,6) T=20 の 3 チャンク分割実行が published v3 レポートと
   全カウンタ・solutions_by_type・witness で完全一致。300 秒制約の
   sandbox で重い decide を repo 上の state により継続実行可能にする。
5. **(2,7,7) T=24 チャインド開始 (未完)**: chunk 1 (285s) で 110
   arrangements・pair_checks 14,580・解 0。完了時に 0 解なら
   K_circ(2,7,7)=23 (予算 25・例外帯予想の 24 を下回る反例) 、
   解ありなら = 24 (予想どおり)。state とプロトコルは worklist に保存。

## 方法

下界は witness 構成 (greedy) + 2 重検査 (全カタログ・Fraction)。
極大性補題は greedy の停止条件からの構成的証明。拡張陰性は
addable フィルタ + DFS の完全列挙。v4 較正は kill/resume 分割実行と
published レポートの全フィールド照合。カタログは box_catalog.js を
ローカル再生成し既刊統計 (98/20,952・112/30,716・126/42,279・
140/56,225・72/8,596) と一致確認 (repo 既刊カタログとのバイト照合は
未実施)。

## 根拠と限界

- K_circ(2,7,10) ≥ 26 は厳密。= 29 (m=b+3 等号予想) の確定には
  T=27..29 の witness または decide が必要 (未実施)。
- 極大性補題は greedy 系ツールの構成に限定した全称命題で、
  witness 級サイズの最適性とは無関係。
- v4 の較正は 1 ケース (チャンク分割 3 回)。v4 は v3 と同一コード
  パスを持つが、(2,7,7) T=25 等での v4 単発再現は未実施。
- T24_277 は未完。「(2,7,7) T=24 の解なし」は現時点で主張しない。
- 実行環境のリセット 1 回に遭遇し、スクリプト・カタログ・較正・
  witness を再生成して再現した (greedy は決定論 PRNG で bit 再現)。
- check.py / build.py 未実行 (sandbox に repo なし・慣例開示)。

## 事後進展 (2026-12-08 worklist round12)

- 本項が開始した (2,7,7) T=24 チャインドが完走 (0 解・complete・
  分母照合 20,111/10,066)。**K_circ(2,7,7) = 23** (K1838)。
  判断規則どおり例外帯予想 (予測 24) の反例。worklist の queue は
  T28_279 (7/92) に移行。

## 事後進展 (2026-12-08 worklist round14 追記7)

- **K_circ(2,7,10) ≥ 28**: r15 の T=27 arrangement-1 witness-01
  (27 点・K_circ(2,7,9) ≥ 27 の根拠) を B(2,7,9) ⊂ B(2,7,10) に
  埋め込み (b 同士・id 保存)、extend_any.js の完全 k=1 検査で
  **唯一の addable 点 139 = (x,y,z)=(1,6,9) (新 z=9 層)** を発見。
  **28 点 witness が存在** (witness_2_7_10_28.json・safeFull
  (カタログ 56,225 quad) + witness_check.py (catalog-free Fraction・
  C(28,4)=20,475 組 0 違反) の二重検証)。139 が唯一の addable 点
  なので 28 点 witness は B(2,7,10) 内で極大。
  **区間は {26..29} → {28,29}** (上界は予算 29 [K1755])。
  決着は T=29 decide (長期格下げ中・280 代表元) 完走時:
  0 解なら **K=28 (m=b+3 予算等号予想の b=7 反例)**・
  解ありなら **K=29 (予算等号)**。T=28 decide は不要になった。
- 本項 3. の「拡張陰性」リストへの補足: **「元の box で極大なら
  super-box でも極大」は偽** (反例: witness-01 は B(2,7,9) で極大
  (addable 0) だが B(2,7,10) では 1 点拡張可能)。対照: (2,6,9)
  25 点 decide witness [K1786] の B(2,6,10) 埋め込みは極大
  (addable 0・K_circ(2,6,10) ∈ {25,26} 不変)。
  極大性は box の組ごとに決まる有限確定値。
- 成果物: research/experiments/dimcirc-b7-round10-20261207/output/
  witness_2_7_10_28.json・wcheck_2_7_10_28.json・output/worklist/
  extend_2_7_10_from_27w01_report.json・
  extend_2_6_10_from_2_6_9_25_report.json (log 2026-12-08-dimcirc-
  worklist-round14-v5-symmetry-reduction.md 追記7・commit d41f7064)。
