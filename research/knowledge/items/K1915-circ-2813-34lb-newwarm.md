---
id: K1915
title: K_circ(2,8,13) ≥ 34 決定 — K1909 の新 33点 witness の B(2,8,13) 埋め込み +199（k=1 最小 viol=1 拡張・K1909 出版列挙）を warm start とした SA（anneal_2bm_any2.js・seed 613371・iter 5,708,873・wall 447s）が 34点 witness を発見・三重検査済み（catalog 169,948 quads viol=0・catalog-free Fraction C(34,4)=46,376 組 0 違反・構造 maxRow=3・Sum2 pairwise distinct 22/23）・セル {33..35} → {34..35}（cap 35 [K1755]）・m 単調埋め込みで K_circ(2,8,14) ≥ 34（{33..36} → {34..36}）・witness は W33/W/W' の各 28 点を欠き K1908/K1912 の misses ≥ 3 と整合（28/28/28・事後・非循環）・同一 warm の seed 90210 は 12M 不発（best=1・seed 依存）・W33 系 6 run 陰性 [K1908/K1912 era] の後の発見で「SA 陰性の重ね合わせは非存在の証拠にならない」を再実証
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, b8-row, lower-bound, witness, simulated-annealing, warm-start, coverage-gap, witness-rigidity]
aliases: [2813 34 witness, new-witness warm start, 2814 34lb monotone]
relations:
- type: depends_on
  target: K1909
  note: warm base（新 33点 witness の B(2,8,13) 埋め込み）とその k=1 拡張完全列挙（最小 viol=1 が +199）が本発見の直接の起点
- type: related
  target: K1908
  note: W33 misses-2 シェル完全排除（同一セッション前半）。本 witness は W33 の 28 点を欠き整合
- type: related
  target: K1912
  note: W/W'/T=35/(2,8,12) misses-2 シェル完全排除（同一セッション後半・直前の出版）。本 witness は W/W' の各 28 点を欠き整合
- type: depends_on
  target: K1906
  note: m 単調性 lemma（id 保存埋め込みで safe 性保存・禁形は 4 点のみの性質）。(2,8,14) ≥ 34 の帰結に使用
- type: depends_on
  target: K1755
  note: cap(2,8,13) = 35 がセル上界。Sum2 必要条件が SA の探索空間
- type: related
  target: K1897
  note: warm start 設計の系譜（witness+1点 warm）。K1909 の full-cover warm に続き「他 witness の viol=1 拡張 warm」の有効性を実証
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_13_34_sa_newwarm.json
  role: certificate
  note: 34点 witness（box [2,8,13]・witness 34 ids・source: SA warm K1909 new33+199 seed 613371 iter 5,708,873・catalog_viol 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2_8_13_34_sa_newwarm.json
  role: verifier
  note: witness_check.py catalog-free Fraction 検査（C(34,4)=46,376 組・forbidden 0・safe true・34 distinct）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/flush_2813_34_newsa_g.json
  role: data
  note: SA run g の flush（safeFull 再検証後に書き込まれた witness・violated 0）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/warm34_2813_newsa.json
  role: data
  note: warm start（K1909 新 witness 埋め込み + 199・viol=1・K1909 k=1 列挙と一致を本セッションで再確認）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/dist_check_2813_34sa.json
  role: verifier
  note: K1908/K1912 排除との事後整合（W33/W/W' の各 28 点欠落・warm base から 27 点移動）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_2813_34_g_s613371.log
  role: data
  note: 発見 run の log（FOUND at iter 5,708,873・wall 447s）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_2813_34_h_s90210.log
  role: data
  note: 同一 warm・異 seed の対照 run（found=false・best=1・12M iters・wall 559s）
- path: research/log/2026-12-08-dimcirc-round37-2813-misses2-shell.md
  role: log
  note: 経緯（§14–§15・K1912 出版後の新 witness warm キャンペーン）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=8 列の下界
  更新。m=13 セルが {33..35} から {34..35} に、m 単調性で m=14
  セルが {33..36} から {34..36} に狭まる。b=8 列は m=12 {33..34}
  [K1909]・m=13 {34..35}・m=14 {34..36} となる。11×11 空盤・
  19 roots には影響しない。
---

## 結果

**(1) 下界更新（厳密）**: K_circ(2,8,13) ≥ 34。witness は SA
（anneal_2bm_any2.js・warm = K1909 の新 33点 witness の B(2,8,13)
埋め込み + 199・seed 613371）が iter 5,708,873（wall 447s）で発見。
三重検査:

- (a) catalog cat_2_8_13.json（169,948 quads・[r28] 全照合済み）
  viol = 0。
- (b) witness_check.py catalog-free Fraction 完全幾何
  （C(34,4)=46,376 組・4 共線 or 4 共円 0・safe true・34 distinct）。
- (c) 構造検査: 行サイズ最大 3・全行 pair-sum distinct（22/23
  使用・max 22 ≤ U=23）[K1755 必要条件]。

セル {33..35} → **{34..35}**（cap 35 [K1755] は不変）。

**(2) m 単調帰結（厳密）**: witness は z ≤ 12 なので id 保存で
B(2,8,14) に埋め込み可能。禁形（4 共線・4 共円）は 4 点のみの
性質で箱に依存しないので safe 性は保存 [K1906 m-monotonicity
lemma]。よって **K_circ(2,8,14) ≥ 34**・セル {33..36} → {34..36}。

**(3) 既存排除との整合（事後・非循環）**: witness S は
|W33∖S| = 28・|W∖S| = 28・|W'∖S| = 28（共通は 5/4/4 点）で、
K1908/K1912 の「安全 34点集合は W33/W/W' の各 ≥ 3 点を欠く」
と整合（witness は両 item の出版後に発見・列挙は witness を
含まない領域の完全性を主張するものなので矛盾しない）。
warm base（K1909 新 witness）からは 27 点移動（共通 6 点）で、
SA が warm の近傍から大きく跳んだことを示す。

**(4) seed 依存（ヒューリスティック観察）**: 同一 warm・seed 90210
は 12M iters 不発（best=1・viol=1 障壁で停止・wall 559s）。
seed 613371 のみ 5.7M で発見。K1909 の warmseed 依存
（s11 発見・s12 不発）と同様、単一 seed の陰性は情報量が小さい。

**(5) 手法の教訓**: W33 系 warm 3 本 + cold 1 本 + misses-2 warm
2 本の計 6 run がすべて viol=1 障壁で不発 [K1908/K1912 era] の
後、K1909 が出版した「別 witness の viol=1 拡張」warm から
1 run 目（run g）で発見。K1909 の「SA 陰性の重ね合わせは
非存在の証拠にならない」の再実証であり、(2,8,13) T=34 は
W33 近傍では硬いが全体としては存在した（局所障壁と大域構造の
分離）。T=35（cap 等号）は引き続き open・長期レーン
（arrangement 1 が 110s+・代表元 5,600 [本 round §6]）。

## エピステミック状態

- 下界 ≥ 34 は witness の三重検査で厳密。T=35 の存在・非存在は
  主張しない（セル {34..35}）。T=35 が存在すれば K=35（cap 等号）・
  0 解なら K=34 が確定する。
- (2,8,14) ≥ 34 は m 単調性で厳密。セルは K1906 出版時の
  {33..36} から **{34..36}** に狭まる（cap 36 [K1906/K1755]）。
- SA の挙動に関する記述はヒューリスティック。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
## 改番注記

本項目は当初 K1913 として出版された（commit b4208a3f・2026-12-08T22:08:47Z）が、
s11 高速レーンが 10 分前の 21:58:58Z（commit a54dc60e）に別成果「最大行構造
センサス」で既に K1913 を取得していたことが fetch-back で発覚し、K id 一意性の
ため K1915 に改番した（同日・本セッション）。先取得は s11 なので s11 側が
K1913 を維持する。数学的内容・証明・三重検査・artifact は一切無変更。
commit b4208a3f/b218d6d2 の message 内の "K1913" は歴史的表記であり、
すべて本項目（K1915）を指す。実験 JSON の provenance ラベル "[K1913]" は
「[K1915]」に更新済み。K1913 は以後 s11 レーンの最大行構造センサスのみを指す。
