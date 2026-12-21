# 2026-11-29 宣言 — AG(2,q) 素数 q (7, 11, 13) の完全cap最小サイズ厳密決定 (+ q=17,19 の境界)

- lane: 高速レーン (fast lane)
- HEAD pin (宣言時点の main): aa6875cd8d7a2233e869177c8225ad19dcac6aff
- 予定 kit dir: research/experiments/ag2q-prime-complete-cap-minima-20261129/
- 予定 log: research/log/2026-11-29-ag2q-prime-complete-cap-minima-{declaration,completion}.md
- 予定 K 項目: K1412 (AG 素数 q 完全cap最小), K1413 (PG 素数 q 完全arc最小)

## 事前登録する結果 (宣言前 scratch 実行済み・全開示)

範囲: **q 素数のみ** (GF(p))。使用ツール (ecc / SA / greedy / verifier) は Z/q 演算で
あるため素数冪 q=8,9,16,25,27,32 には適用しない。補題表は計数のみで全素数冪に有効。

1. **min 完全 cap AG(2,q) = 6, 7, 8 (q = 7, 11, 13)** — 厳密・新規。
   - 下界: K1410 補題 A/B2/C の独立再実装 (lemma_bounds.py) で q7: k≤4(A), k=5(C) /
     q11: k≤5(A) / q13: k≤5(A), k=6(C) を排除。
   - 排除 (有限網羅): 新ツール ecc (三角形 F={(0,0),(1,0),(0,1)} を含む k-cap を
     全列挙し完全性を判定; AGL(2,q) 正規化で EXHAUSTED ⇒ 不存在):
     - q=11, k=6: EXHAUSTED leaves=39216 complete=0 (2 回実行で byte 一致)
     - q=13, k=7: EXHAUSTED leaves=1429940 complete=0 (2 回実行で byte 一致)
   - witness: q7 k6 は ecc 直接 [0,1,7,8,17,18] / [0,1,7,8,17,23]。
     q11 k7・q13 k8 は seed 付き SA (各 2 本・独立 seed)。全 witness が独立
     verifier (全 q(q+1) 直線の厳密センサス・cap・完全性・方向被覆) を PASS。
2. **min 完全 arc PG(2,q) = 6, 7, 8 (q = 7, 11, 13)** — 厳密・新規。
   K1411 の D4/D5 (外部直線→AG 帰結) を q7: k≤5 (30<57), q11: k≤6 (57<133),
   q13: k≤7 (77<183) に適用し下界; witness が全方向を被覆 (q7: 8/8, q11: 12/12,
   q13: 14/14) なので上界。
3. **AG(2,17), AG(2,19): 8 ≤ min ≤ 10** (開放)。下界は補題 (k≤6 A, k=7 C)、
   上界は greedy 終端 k=10 (seed 201/202・完全性検証済み)。ecc q17 k8 は宣言時点で
   未完 (実行中・結果を主張しない)。
4. 補題 first-admissible-k 表 (q=4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37):
   4,5,6,6,6,6,7,8,8,8,9,9,9,10,10,10,10 — K1410 の既知値 (4/5/8/9/16/32) と較正一致。

## 事前登録する sha256 (主な kit 出力)

- out/results.json: d456c0f5fbd5ddf1b01abb01161fb8a8054bc74d63108b98f755ddcf9a179159
  ただし宣言時点での值。evidence 上の正は kit push 後の fetch-back 検査による。
- MANIFEST-sha256.txt 自己 sha: 80486ea0ea90b5b4eeecf1421f16ba98998663110f33efe3f771643f26c5f011
  (21 エントリ + 自己。zig tarball・ホスト依存 binary ecc・未完の ecc_q17_k8.txt は対象外)
- ecc 決定論: q11 k6 と q13 k7 の 2 回実行が byte 一致 (out/ecc_q13_k7_run1/2.txt)。
- fresh_run.sh: 宣言前 scratch で FRESH-RUN-OK (全 SA/greedy 出力 byte 一致・
  ecc 両 EXHAUSTED 再現・8 witness 検証 PASS)。出版後に fresh 再実行し completion log に記録する。

## 開示

- 本レーンの全実行は宣言前に scratch で行った (publish-then-execute の
  「宣言前 scratch 開示」形式)。宣言以降の fresh 再実行は kit の fresh_run.sh で行い、
  結果を completion log に記録する。
- 実装中に検出・修正した 3 バグ (ecc 転置 index、mod-q 忘れの整数 cross、
  SA 変種の二重計数) は PROOF.md §6 に開示済み。修正後のツールでのみ結果を出した。
- 11x11 盤・全局面は UNKNOWN のまま (verdict 不消費・bookkeeping のみ)。
