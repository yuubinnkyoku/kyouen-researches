# 2026-12-08 高速レーン round19: T28_279 引継ぎ完走（K_circ(2,7,9)=27 決定）・b=7 列 m=11,12,13 スイープ（下界更新 K_circ(2,7,12) ≥ 29・K_circ(2,7,13) ≥ 30）

## 0. 概要

- **主成果 1: K_circ(2,7,9) = 27 決定 (K1852・proved)**。T28_279
  （(2,7,9) T=28 完全決定・47 代表元）を r18 セッションの再起動失敗から
  引継いで完走し **0 解**。下界 27（round15 の 27点 witness）と合わせ
  値確定。事前予測（04:32Z・結果判明前登録）「K=27=予算 28−1」が的中。
  b=7 例外帯 m=b+2 セルは b=5 (2,5,7)=19・b=6 (2,6,8)=23 に続き 3 列目の
  予算−1 で確定。
- **主成果 2: K_circ(2,7,12) ≥ 29 の下界更新**（従来 28）。29点 witness
  （witness_2_7_12_29.json・catalog-free Fraction C(29,4)=23,751 組 0 違反）。
  埋め込み完全 k=2 拡張で発見（27点 base + 139 (z=9) + 167 (z=11)）。
  列状態 {29,30,31}（予算 31）。
- **主成果 3: K_circ(2,7,13) ≥ 30 の下界更新**（従来 29）。greedy
  T=30（seed 2713004・200k restarts・warm 29点）が **30点 witness に到達**
  （reached_target: true・witness_reverified_full_catalog: true・
  witness_2_7_13_30.json）。catalog-free Fraction 検査
  C(30,4)=27,405 組 0 違反（wcheck_2_7_13_30.json・独立検証）。
  列状態 {30,31,32}（予算 32・予算−2 まで到達）。b=5 (m=17,18)・
  b=6 (m=16) に続き 3 列目の「greedy が予算−2 に到達」データポイント。
- 付随: (2,7,11) の埋め込み拡張ルート完全陰性（28点 witness は B(2,7,11)
  内で極大・27点 witness の addable は 139 のみ・k=2 陰性）・
  greedy T=29 200k restarts（seed 2711001）best=28。
  (2,7,10) greedy T=29 200k restarts（seed 2710002・warm 28点）best=28。
  (2,7,12) greedy T=30 200k restarts（seed 2712003・warm 29点）best=29。
  (2,7,13): 29点 witness は B(2,7,13) 内でも極大（addable 0）。
- カタログ独立検証: cat_2_7_11.json（n=154・72,474 禁止組・
  22,533,126 subset 双方向照合・差分 0）・cat_2_7_12.json（n=168・
  91,310 禁止組・32,018,910 subset・差分 0）とも PASS
  （catalog_check.py・Python Fraction 独立実装）。

## 1. T28_279 引継ぎ (r18 再起動失敗の診断)

- 前回状況: r17 系 driver は 08:18:36Z に 41/47・0 解を最後に停滞。
  r18 セッションが 08:35:49Z に引継ぎ主張 (ebc92d2b) を push したが、
  再起動は即座に失敗していた
  （driver279-r18.log 08:35:56Z:
  `nohup: failed to run command './launch279_r18.sh': Permission denied`。
  launcher script に実行権限がなく `./` 直接実行だったため。
  以降 8 分以上再試行なし・state は 08:18:36Z から 25 分超停滞）。
- r19（本セッション）は 08:46Z に引継ぎ主張 (614c263f) を push した後、
  `sh launch279_r18.sh` 経由で resume-safe 再起動
  （08:44:13Z resume: yielded=41 processed=38 sols=0）。
- **09:05Z 頃の foreground 300s cap 超過で環境リセットにより driver が
  死亡**（sleep を含む長時間 foreground コマンドが原因・5 度目の同種事故。
  教訓再確認: ポーリングは sleep ≤ 115s + timeout 余裕で分割）。
  state は 09:09:08Z 保存（yielded=44 processed=41・0 解）で測定損失なし。
  09:11:20Z に resume-safe 再起動（driver279-r19b.log）。
- 残り 6 代表元を完走（arr 42 c0=368・arr 43 c0=614・arr 44 c0=1084・
  arr 45 c0=396・arr 46 c0=762・arr 47）。
  **09:45Z: complete: true・solutions_found=0**
  （arrangements_total=183・processed=47・最終チャンク wall 2,049s・
  resumed_chunks=1）。→ **K_circ(2,7,9) = 27**（K1852）。
- r18 セッションはその後 (2,6,8) T=24 decide（T24_268）に移行しており
  （09:35:28Z 事前登録 a4c3672d）、T28_279 の再試行意图はなし
  （引継ぎ整合・主張 614c263f に証拠記載済み）。

## 2. b=7 列 m=11,12 スイープ (r19 所有・08:46Z 主張 614c263f)

事前の列状態: m=9 {27,28}（T28_279 進行中）・m=10 {28,29}。
予算 [K1755] min(m+19, 42): m=11 → 30・m=12 → 31・m=13 → 32。
既知下界は m=11 ≥ 28・m=12 ≥ 28（witness_2_7_10_28 の id 保存埋め込み）。

### m=11 (B(2,7,11)・n=154・カタログ 72,474 禁止組・cat_check PASS)

- 埋め込み拡張（完全 k=1..2）:
  - 28点 witness は B(2,7,11) 内で**極大**（addable 0）。
  - 27点 witness 2 件の addable は 139 のみ（k=1 → 28点・k=2 → 0）。
    29点への埋め込みルートは完全陰性。
- greedy T=29（seed 2711001・200k restarts・warm 28点・wall 587s）:
  best=28・reached_target: false（ヒューリスティック陰性・非証明）。
- **結果: K_circ(2,7,11) ∈ {28,29,30} 不変**（下界 28 維持）。

### m=12 (B(2,7,12)・n=168・カタログ 91,310 禁止組・cat_check PASS)

- 埋め込み拡張（完全 k=1..2）:
  - 28点 witness の addable は 167=(1,6,11)（新 z=11 層）のみ →
    **29点 witness**（witness_2_7_12_29.json）。
  - 27点 witness-01 の addable は 3 点（139 を含む）・k=2 完全 DFS は
    同一の 29点集合（27w01 + 139 + 167）を 1 件。
  - 29点 witness は B(2,7,12) 内で**極大**（addable 0）。
- witness_check.py（catalog-free Fraction）: C(29,4)=23,751 組 0 違反・safe。
- **下界更新: K_circ(2,7,12) ≥ 29**（従来 28）。列状態 {29,30,31}。
- greedy T=30（seed 2712003・200k restarts・warm 29点・wall 822s）:
  best=29・reached_target: false（ヒューリスティック陰性・非証明）。

### m=13 (B(2,7,13)・n=182・カタログ 113,009 禁止組)

- 29点 witness は B(2,7,13) 内でも**極大**（addable 0・k=1..2 陰性）。
  埋め込みチェーンは m=13 で停止。
- **greedy T=30（seed 2713004・200k restarts・warm 29点）が 30点 witness
  を発見**（flush: best_size=30・reached_target: true・
  witness_reverified_full_catalog: true・complete: true）。
  witness_2_7_13_30.json として保存し witness_check.py（catalog-free
  Fraction・JS 非依存）で独立検証: C(30,4)=27,405 組・forbidden 0・safe。
  → **K_circ(2,7,13) ≥ 30**（列状態 {29,30,31,32} → {30,31,32}）。
  埋め込みチェーン（極大で停止）と greedy（到達）の分離は
  (2,5,19)・(2,6,15) と同じパターン: チェーン停止後に greedy が
  別ルートで予算近傍 witness を発見。

### 構造観察

- 29点 witness = 27点 ((2,7,9) decide witness) + 139 (z=9) + 167 (z=11)。
  **z=10 層を飛ばして z=9→z=11 に伸びる**。b=5 チェーンの「addable は
  常に最新 z 層のみ」という観察（round17・有限観察）の対照データ:
  super-box 拡張点は「新しい層」ではあるが、直前の層 (z=10) ではなく
  2 層先 (z=11) が addable になり得る。
- 「元の box で極大なら super-box でも極大」は偽（round14・既知）の
  追加データ: 28点 witness は B(2,7,10)/B(2,7,11) で極大だが
  B(2,7,12) では 1 点拡張可能。ただし B(2,7,11) の新 z=10 層には
  addable がなく、B(2,7,12) の新 z=11 層の 167 が初めて addable。
  極大性の破れは層依存（どの super-box で新 addable が出るかは
  事前に決められない・有限観察）。
- 139=(1,6,9) と 167=(1,6,11) は同じ (x,y)=(1,6) 縦線上にある
  （id 13+14z・z=9, 11）。この縦線には witness 内に 2 点のみ
  （4 点で禁止のため 2 点まで可）。

## 3. エピステミック状態

- 下界の主張は witness + catalog-free 検査による厳密主張。
  埋め込み拡張の陰性は「その base に対する完全列挙」であり
  29/30点安全集合の不存在の全称主張ではない。greedy 陰性は
  ヒューリスティック・非証明（seed 1 本あたり・m=15 seed 分散 lesson
  により複数 seed が望ましい）。
- K_circ(2,7,9)=27 は有限完全探索（対称性削減の正当性は K1842）+
  witness の厳密主張。
- 標準 11×11 空盤・19 roots・全 closure class は全時点 UNKNOWN・
  verdict 不消費・check.py/build.py 未実行（repo checkout なし・
  慣例開示）・パソコン到達不可（scheduled task 実行）。
- 作業dir: `/home/user/knowledge/kyouen-research/_dimcirc-worklist-lane/`。
