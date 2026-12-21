---
id: K1838
title: K_circ(2,7,7) = 23 (T=24 完全決定・0 解・v4 チャインド完走: 分母照合 yielded 20,111 / processed 10,066・pair_checks 1,408,510) — 例外帯「m∈[b,b+2] は b≥5 で一律予算−1」の最初の反例 (b=7, m=b セル・予測 24 に対し実値 23 = 予算−2)
kind: proposition
status: computed
topics: [circle-4, 3d-box, capacity, decision-procedure, resumable-search, b7-column, counterexample]
aliases: [t24 277 decided, b7 column m7 exact, exception band uniform minus one refuted]
relations:
- type: extends
  target: K1787
  note: K1787 が残した K_circ(2,7,7) ∈ {23,24} を T=24 完全決定で確定。上界 ≤24 (T=25 の 0 解) と下界 ≥23 (greedy witness) の挟み撃ちの中央値を決定
- type: refutes
  target: K1786
  note: K1786 で再修正された予想「例外帯 m∈[b,b+2] は b≥5 で一律予算−1」の b=7, m=b セル (予測 24) を反例で否定。b=5 (16,18,19)・b=6 (20,22,23) の 6 セルで成立していた一律 −1 は b=7 の m=b で初めて破れる (実値 23 = 予算 25 − 2)。m≥b+3 等号側 (K1786・K1757) には影響しない
- type: depends_on
  target: K1755
  note: 予算定理 (行 cap 3 + Sum2 disjoint in [1,2m−3]) は decide v4 共通の前提
- type: depends_on
  target: K1759
  note: 全 3 軸対和補題 (y-column budget 2b−3, x-line rectangle ≤ 1) は decide v4 共通の前提
- type: related
  target: K1788
  note: decide v4 (resumable chunked) の開発と (2,7,7) T=24 チャインド開始・worklist プロトコルは K1788。本項はその完走結果
- type: related
  target: K1786
  note: b=6 列の決定法の系統 (v1→v2)。b=7 列は v3 (K1787) → v4 (K1788) で決定可能になった
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/T24_277.report.json
  role: proof-data
  note: (2,7,7) T=24 完全決定レポート (v4・complete: true・solutions_found 0)。arrangements_total 20,111 / processed 10,066 は arrangement_counts.json の独立純列挙分母と完全一致
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/arrangement_counts.json
  role: data
  note: 分母表 (count_arrangements.js 純列挙・探索と独立)。完走時の arrangements_total/processed 照合に使用
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/decide_2bm_v4.js
  role: verifier
  note: resumable chunked 完全決定器 (v3 と同一探索空間・較正 (2,6,6) T=20 3 チャンク全カウンタ一致・K1788)
- path: research/log/2026-12-08-dimcirc-worklist-round12-t24-277-decided.md
  role: log
  note: 完走までのチャンク履歴・driver 運用・分母照合の記録
---

## 命題

**K_circ(2,7,7) = 23** (共円4点ゲーム・3D箱 B(2,7,7) の最大安全石数)。

decide_2bm_v4.js による (2,7,7) T=24 の完全決定 (完全列挙・complete: true) は
**0 解** (solutions_found = 0・全3型 0)。分母は独立純列挙
(count_arrangements.js) と完全一致: arrangements_total = 20,111 (yielded) /
arrangements_processed = 10,066 (x-swap 対称商を通過した実探索分母)。

- 上界: T=25 の完全決定 0 解 (K1787・v2/v3 両方) で ≤ 24、
  本項の T=24 完全決定 0 解で **≤ 23**。
- 下界: greedy 23 点 witness (K1787・catalog-free Fraction 検査
  8,855 組 0 違反) で **≥ 23**。

よって K_circ(2,7,7) = 23。

## 例外帯予想への帰結

K1786 で再修正された予想「**m ∈ [b, b+2] は b≥5 で一律予算−1**」は
b=5 ((2,5,5),(2,5,6),(2,5,7) = 16,18,19)・b=6 ((2,6,6),(2,6,7),(2,6,8)
= 20,22,23) の 6 セルすべてで予算−1 が成立していた。

本項の K_circ(2,7,7) = 23 は予算 (m+3b−3 = 25・K1787) の **2 下**であり、
b=7, m=b セル (予測 24) で初めて一律 −1 が破れる。
例外帯の過不足は b に対して単調ではない可能性を示す最初のデータ点。
m≥b+3 の等号側 ((2,5,9)=22・(2,6,9)=25・K1757/K1786) には影響しない。
b=7 の残る例外帯セル (m=8 は {24,25,26}・m=9 は {25..28}) の決定は
worklist チェーン (T26_278・T28_279) に残る。

## 背景

- K1787: 上界 K_circ(2,7,7) ≤ 24 (T=25 完全決定 0 解・v2/v3)・下界 ≥ 23
  (greedy 23点 witness)。よって {23, 24}。
- K1788: decide v4 (resumable) と (2,7,7) T=24 チャインド開始
  (分母 10,066・round10 chunk1 110 arrangements)。
- greedy は T=24 に 7 seed × 計 2.8M restarts で未到達・witness 拡張探索
  (b≤6 witness base の完全列挙・9 系統) もすべて陰性 (K1787) だった。
  24 点集合が存在しないという本項の結果は、これらの構成的失敗と整合的。

## 方法

v4 は v3 (K1787・較正 3 例) と同一の探索空間・補題・カウンタを持ち、
チャンク分割実行 (RESUME_FILE による yielded-prefix skip + 15s 原子的
state 保存) のみを追加する。セッションをまたいだ resume で単一の v3
実行と等価な全カウンタを持つことは (2,6,6) T=20 の 3 チャンク較正
(kill/resume ×2 + 完走・全カウンタ+solutions_by_type+witness 完全一致)
で検証済み (K1788)。

本完走は 2026-12-07〜08 の複数セッションにまたがるチャインド実行:
round10 chunk1 (yielded 110) → round11 chunk2 (152) → round11
background driver (7,181・infra error で死亡) → round11 復帰 driver
(13,160 まで・state は repo に 10,844 まで反映) → round12 driver
(13,160 → 20,111 完走・2026-12-08 02:19Z)。最終カウンタは
チャインド全体の合計 (pair_checks 1,408,510・xline_pruned 1,202,100・
colpairs_pruned 2,015,990)。

前提補題 (行 cap 3・z 軸対和の互いに素な収容 [1, 2m−3]・y 軸対和
[1, 2b−3]・スプリット分類 P/C (3+1 split なし)・x-swap 商・x-line
rectangle 補題) は K1755/K1759 の全称証明 + 機械検証済み。

## 根拠と限界

- 本項は有限完全列挙 (complete: true) による厳密値。カタログ (2,7,7)
  (n=98・quads 20,952・P 6,364+6,364・C 8,224・p_slice_mismatch 0) は
  3 実装検証済み (K1787)。
- 分母 20,111/10,066 は探索と独立の純列挙 (count_arrangements.js) と
  完走時に照合一致 (探索が全 arrangement に到達したことの独立確認)。
- 解なし (solutions_found=0) のため witness 検査は不要。下界 23 の
  witness は K1787 の既存 artifact (catalog-free 検査済み)。
- チャインド実行中の 2026-12-08 01:35-01:37Z に 277 driver が誤って
  二重起動していた (2 分間・片方は即死・正常側を継続)。両 driver は
  同一 state から独立に resume しており、生存 driver のカウンタは
  自身の実行のみを計上するため結果への影響はない (決定論的探索で
  両者とも解 0)。運用記録は log に開示。
- K_circ(2,7,8) ∈ {24,25,26} (T26_278 4/2,058・一時停止)・
  K_circ(2,7,9) ∈ {25..28} (T28_279 7/92)・K_circ(2,7,10) ∈ {26..29}
  は本項では不変。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本レーンは無関係)。
- check.py / build.py 未実行 (sandbox に repo checkout なし・慣例開示)。
