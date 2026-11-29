# 2026-11-29 完了 — AG(2,q) 素数 q 完全cap最小サイズ厳密決定 (q=7:6, q=11:7, q=13:8) + PG 対応 (+ q=17,19 境界)

- lane: 高速レーン。宣言 98c8be28 (HEAD pin aa6875cd) → kit 4ac73cc0 (23 file) → 本完了 log + K1412 + K1413。
- 実験dir: research/experiments/ag2q-prime-complete-cap-minima-20261129/

## 確定した結果

1. **min 完全 cap AG(2,q) = 6, 7, 8 (q = 7, 11, 13)** (厳密・新規)。
   K1410 表 (4:4, 5:5, 8:6, 9:6, 16:9) を素数側に拡張。
   - 下界: K1410 補題 A/B2/C の from-scratch 再実装 (scripts/lemma_bounds.py)。q7 k<=4=A・k5=C / q11 k<=5=A / q13 k<=5=A・k6=C。
   - 有限網羅: **新ツール ecc** (scripts/exhaustive_complete.c, zig cc 0.13.0) — 固定三角形 F={(0,0),(1,0),(0,1)} を含む全 k-cap を列挙し完全性判定。AGL(2,q) 正規化により EXHAUSTED は「完全 k-cap は存在しない」を意味する (PROOF.md §2)。
     - q=11 k=6: EXHAUSTED leaves=39,216 complete=0 (2 回 byte 一致)
     - q=13 k=7: EXHAUSTED leaves=1,429,940 complete=0 (2 回 byte 一致)
   - witness (上界): q7 k6 は ecc 直接 2 本。q11 k7・q13 k8 は seed 付き SA 各 2 本。全 8 witness が独立 verifier (全 q(q+1) 直線センサス・cap・sec=C(k,2)・tan=k(q+2-k)・ext・完全性・方向被覆) PASS (out/verify_outputs.json)。
2. **min 完全 arc PG(2,q) = 6, 7, 8 (q = 7, 11, 13)** (厳密・新規)。
   K1411 の D4/D5 を適用 (q7 k<=5: 30<57, q11 k<=6: 57<133, q13 k<=7: 77<183 で全 arc が外部直線を持つ → AG 帰結) し、witness が全方向被覆 (8/8, 12/12, 14/14) なので D2 により完全 arc。
3. **AG(2,17), AG(2,19): 8 <= min <= 10** (開放)。上界 witness は greedy 終端 k=10 (seed 201/202, 完全性検証済み)。
4. 補題 first-admissible-k 表 (out/lemma_bounds.json): q=4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37 → 4,5,6,6,6,6,7,8,8,8,9,9,9,10,10,10,10。K1410 既知値と較正一致 (q16 は first-admissible 8 に対し min 9 = bb16 必要、q32 10<=min<=15)。

## 検証

- **fetch-back 21/21 byte-identical** (kit commit 4ac73cc0 の全 21 file を raw CDN から取得し MANIFEST-sha256.txt と照合)。
- **fresh_run.sh**: 宣言前 scratch で FRESH-RUN-OK、**出版後 fresh 再実行でも FRESH-RUN-OK** (全 SA/greedy 出力 byte 一致 = seed 決定論の再現、ecc 両 EXHAUSTED 再現、8 witness 検証 PASS)。
- ecc 決定論: q11 k6・q13 k7 とも 2 回実行 byte 一致 (out/ecc_q13_k7_run1/2.txt, out/ecc_runs.log)。

## 開示・事故

1. **宣言の事前登録 sha (results.json = d456c0f5...) は最終版前の値**: q7 の下界理由テキスト修正 (k=5 の排除補題を A→C と修正・数値は不変) の後に再生成したため、出版版 results.json は 33bbe1b7...。数値・結論への影響なし。正しい正は MANIFEST (自己 sha 80486ea0...) + fetch-back 21/21。
2. 実装中に 3 バグを検出・修正 (全て独立検証で発見・PROOF.md §6 開示): ecc 転置 index バグ (q5 k5 witness が verifier に落ちて発覚)、collinearity の mod-q 忘れ (ncand=100 != 91 で発覚)、SA 変種の二重計数 (q17 k9 偽 witness が 13 点未攻撃で発覚・当該変種は不採用)。
3. 環境リセット 2 回で作業 tree 消滅。全成果は決定論的ツール + seed で完全再現し、最終版は全て出版済み。
4. ecc q17 k8 は宣言時点でも本完了時点でも未完 (数時間規模) — 結果を主張しない。次課題とする。
5. 素数冪 q (8,9,16,25,27,32) には本ツールを適用していない (Z/q 演算のため)。K1410 の値と競合しない。
6. 11x11 盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の bookkeeping のみ)。

## レジューム (着手前に必ず最新 main 再取得・hourly 並走注意)

高速レーン次候補:
1. **q=17 の min 確定**: ecc に must-join counting 枝刈り (bb16 方式) を入れて k=8 → k=9 を網羅 (現在の無枝刈り ecc は数時間規模)。決まれば AG(2,17)・(D4/D5 経由で) PG(2,17) も確定。q=19 も同様 (k=8/k=9)。
2. **素数冪への ecc 拡張**: GF(q^e) 演算 (log 表 or 乗法表) を入れて q=25,27 (first-admissible 9) の witness/排除。K1410 の q32 (10<=min<=15) の下界 11 以上への補題強化も未解決。
3. greedy 終端分布の q=23..37 系で上界 witness を整備 (q23 first-admissible 9, q29/31: 10)。
4. ecc の leaf count (固定三角形を含む k-cap 総数) はそれ自体が新しい有限幾何の計数量 — q7 k6 (ecc), q11 k6=39,216, q13 k7=1,429,940。独立計算との照合は未実施 (次課題)。
