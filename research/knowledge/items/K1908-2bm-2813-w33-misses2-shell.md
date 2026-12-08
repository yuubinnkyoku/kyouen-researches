---
id: K1908
title: K_circ(2,8,13) T=34 の W33 (2del+3add) シェル完全排除 — W33 [K1901] から 2点除去+3点追加で到達できる 34点集合のうち K1755 必要条件を満たすもの 38,752 候補を完全列挙しすべて違反 ≥ 1（safe 0・best viol=1 が全 528 除去対で一様）→ (2,8,13) の安全な 34点集合は W33 の ≥ 3 点を欠く（K1905 の ≥ 2 を W33 側で強化）・併せて K1905 の K=2 シェル（W33→34）は第3実装で 461=362+99 候補完全一致・K=3 シェル（W→34 の 201 含む added 部分集合）は独立実装で 356/356 完全一致（K1905 の単一実装開示を昇格）・B(2,8,12) の W+2 必要条件通過候補 0 も独立確認
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, local-exclusion, edit-neighborhood, witness-distance, sum2-saturation, cross-verification]
aliases: [2813 34 misses-2 shell, W33 2del+3add exclusion, edit shell round 2, witness distance 3]
relations:
- type: depends_on
  target: K1755
  note: 必要条件（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 2m−3]）が列挙の枝刈り。安全集合は必要条件を必ず満たすので過剰除去なし
- type: related
  target: K1901
  note: base witness W33 と (0del+1add)/(0del+2add) シェル（misses-0）の出版元
- type: related
  target: K1905
  note: (1del+Kadd) シェル（misses-1）の出版元。本項目は misses-2 に拡張し、K=2/K=3 シェルの交叉検証（第3実装）を提供
- type: related
  target: K1898
  note: 同じ編集近傍完全列挙手法（(2,7,19) T=38 では 6 状態だったものがここでは 4 万規模）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_23nb_2813_34.json
  role: data
  note: (2del+3add) シェル完全列挙の出力（528/528 除去対・38,752 候補・safe 0・per-removal minViol すべて 1）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/enum_12nb_2813_34.json
  role: data
  note: (1del+2add) シェル第3実装の出力（461 候補 = K1905 の 362 + 除去点再追加 99・safe 0・minViol 1 が全 33 除去で一様）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/crosscheck_23_vs_K1905.json
  role: verifier
  note: K1905 の W→34 (1del+3add) のうち added に 201 を含む 356 候補と本実装（rm={201,r}・triple が 201 を含む純粋 356 + 再追加 96 = 452）の完全一致
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/check_w34_2812_scan.json
  role: verifier
  note: B(2,8,12) 内 W+2 必要条件通過ペア完全走査 = 0（K1905 の misses-0 報告「W 側 0 つ」と一致・第3実装）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/enum_23nb_2813_34.js
  role: code
  note: (2del+3add) シェル列挙器（DFS・K1755 必要条件の増分チェック・quadIdx 違反計数・row cap と same-row mutual sum を明示的に処理）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/enum_12nb_2813_34.js
  role: code
  note: (1del+2add) シェル列挙器（第3実装）
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/crosscheck_23_vs_K1905.js
  role: code
  note: K1905 K=3 シェルとの部分一致交叉検証器
- path: research/log/2026-12-08-dimcirc-round37-2813-misses2-shell.md
  role: log
  note: 経緯（r36 K1902 完了後の継続セッション・環境復旧・シェル列挙・交叉検証・SA・分母確定）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) 容量研究の b=8 列 m=13 セル {33..35} に
  おける局所構造結果。(1) W33 の misses-2 編集シェル完全排除（新規・厳密）。
  (2) K1905 の K=2/K=3 シェルの第3実装による交叉検証（356/356・362+99）。
  T=34 全体の非存在は主張しない。11×11 空盤・19 roots には影響しない。
---

## 結果

**(1) misses-2 シェル完全排除（新規・厳密・完全列挙）**: W33（33点
witness [K1901]）から 2点除去して 3点追加した 34点集合のうち K1755
必要条件（行サイズ ≤ 3・全行 pair-sum distinct ⊆ [1, 23]）を満たす
ものをすべて列挙した:

- 除去対: C(33,2) = 528 すべて（時間予算打ち切りなし・完走）
- 必要条件通過候補: 38,752（除去点の再追加を含む。純粋 misses-2 は
  これの部分集合）
- **safe（違反 0）: 0**
- best viol = 1 が**全 528 除去対で一様**（viol=2 以上のみの除去対なし）

帰結: **(2,8,13) の安全な 34点集合は W33 の ≥ 3 点を欠く**。K1901
（misses-0）と K1905（misses-1・W33 側 362 候補）と合わせ、T=34
witness（存在すれば）は W33 との編集距離が ≥ 3 除去にある。
W・W' 側は K1905 の ≥ 2 のまま（本項目では拡張しない）。

**(2) K1905 シェルの第3実装による交叉検証（厳密）**:

- K=2 シェル（W33→34・1del+2add）: 本実装 461 候補 = K1905 の 362
  （除去点再追加を除外）+ 再追加 99（33 除去 × 3 候補 {194,163,126}）。
  候補数・safe 0・min viol 1 が完全一致。
- K=3 シェル（W→34・1del+3add）の added に 201 を含む部分集合:
  K1905 出版値 356 に対し本実装（rm={201,r}・201 を含む triple）は
  純粋 356 + 再追加 96 = 452 で 356/356 完全一致。K1905 が「K=3/4
  シェルは単一実装」と開示していた部分のうち 201 部分集合を独立検証
  （開示の昇格）。
- B(2,8,12) の W+2（0del+2add・T=34）: 必要条件通過ペア完全走査
  = **0**（row cap・same-row mutual sum を明示処理）。K1905 の
  「misses-0 で W 側 0 つ（9 候補はすべて z=12 点を含む）」と一致。

**(3) 観察（min viol=1 の一様障壁）**: (1del+2add) 461 候補（33 除去
すべて min=1）と (2del+3add) 38,752 候補（528 除去対すべて min=1）
で、W33 の編集近傍全体が viol=1 の壁で囲まれている。T=34 SA
（warm/cold 計 6 run・本 round log 参照）も全 run best=1 で停止し、
ヒューリスティックと完全列挙の両方で同じ障壁が観測される。
K_circ(2,8,13) = 33 仮説（T=34 不存在）を強く支持するが非証明
（セル {33..35} 維持）。

### 列挙の完全性と実装

- 枝刈りは K1755 必要条件のみ（安全集合は必要条件を必ず満たす・
  過剰除去なし）。行サイズ 4 は同行 4 点の共線、等和ペアは平行 2 行
  の共円 quad [K1755/K1759]。
- DFS は追加点を id 昇順に選び（重複なし）、追加ごとに新規和
  （行内相手との和・先行追加点との same-row mutual 和）の上限 23・
  base 和との非交差・既使用和との非交差・行 cap（行サイズ ≤ 3）を
  増分チェックする。
- 違反計数は quadIdx 経由で追加点を含む quad のみ走査
  （base は W33 の部分集合で safe・除去点を含む quad は 4 点揃わない）。
- 除去点の再追加（triple が r1/r2 を含む場合）は (1del+2add)/
  (0del+1add) シェルに帰着し、K1905/K1901 で陰性の領域を再覆盖
  （本列挙でも safe 0・整合）。
- catalog は box_catalog.js で本セッション再生成（n=208・
  quads=169,948）し、W33 が viol=0・witness_check.py catalog-free
  （C(33,4)=40,920 組 0 違反）で再検証済み。viol=1 候補
  W33+{194} の violated quad [28,38,160,194] が catalog-free
  Fraction 検査でも forbidden=1 と一致（catalog と独立実装の照合）。

## エピステミック状態

- (1)〜(2) は完全列挙・厳密。T=34 全体の非存在は主張しない
  （セル {33..35} 維持）。
- SA 陰性はヒューリスティック・非証明（log 参照）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。