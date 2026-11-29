# 完了 log — ag2q17-q19 k=8 exhaustion phase 1 (takeover) — 2026-11-29

宣言 `6d8497ab` (2026-11-29T04:57Z, 並走高速レーン, scratch-first / claims contingent
on committed outputs) が 3 時間以上 kit を出さなかったため、第二高速レーン (本セッション)
が宣言済み計算を scratch から全て再実行して phase 1 を出版した (kit `6be12838`)。
宣言・K1412 kit の道具は全て byte-identical (fetch from main, zig cc 0.13.0)。

## 実行した内容 (全て本セッションの fresh run)

1. **AG(2,17) k=8 ecc exhaustion**: `EXHAUSTED leaves=335351688 complete=0`
   (ncand=241)。補題排除 (k<=6 by A, k=7 by C) + K1412 greedy k=10 終端より
   **9 <= min complete cap AG(2,17) <= 10**。外部直線還元 (D1) で
   **PG(2,17) の完全 arc は 8 個存在しない (min >= 9, 上界開放)**。
   宣言の事前登録 scratch 値と完全一致。
2. **ecc 較正**: q11 k6 -> 39,216 / q13 k7 -> 1,429,940 (complete=0) は
   出版 K1412 網羅出力と byte-identical。
3. **leaf-count 三重検証** (宣言 item 4): leafcount.c (新規 C) と leafcount.py
   (新規 pure Python) が両値を独立再現。3 実装一致。
4. **q>=23 検証済み上界** (宣言 item 5, 一部改善):
   - AG(2,23) k=12 witness (24/24 方向, verifier PASS) => 9 <= min <= 12;
     PG(2,23) 9 <= min arc <= 12 (D2)
   - AG(2,29) k=14 (29/30 方向) => 10 <= min <= 14; PG(2,29) >= 10 (上界開放)
   - **AG(2,31) k=14 (32/32 方向) => 10 <= min <= 14; PG(2,31) <= 14** —
     宣言の事前登録 k=15 を改善
   - AG(2,37) k=16 (38/38 方向) => 10 <= min <= 16; PG(2,37) 10 <= min arc <= 16
   - 下界は補題 first-admissible-k 再確認 (17:8, 19:8, 23:9, 29:10, 31:10, 37:10;
     出版 K1412 lemma_bounds.json と一致)。PG 下界は met-lines 論法
     (k-arc は C(k,2)+k(q+2-k) 本以下の直線しか交わらない < q^2+q+1 より外部直線が存在,
     D1 で AG 側に還元し補題表で排除)。
5. **MANIFEST-sha256** 22+1 エントリ (自己 sha つき, 純 JS sha256 は test vector で較正)。

## 開示

- 本セッションの実行環境が途中で長時間使用不能になり (execution tool 全滅)、
  q19 k8 exhaustion・q17 census (capcount)・ecc run2 決定性二重走・SA q17 k9
  (min=9 確定を目指す witness 探索) は **未完了 (phase 2)**。README/STATUS/results.json
  の pending に明記済み。何も過大主張していない。
- capcount.c の初回ビルドは dmax 停止を欠き dmax 以深も列挙した — 値を記録する前に
  気づいて kill・修正・再ビルド・再実行した (ソースコメントに開示)。
- 元宣言レーンが後から同 path に kit を出版した場合は統合時 (AGENTS.md) に調整する。
  重複した事前登録値 (leaves 335,351,688 / census / leaf counts) は全て一致済み。

## 標準盤

11x11 空盤・19 central-reply roots・二石 root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。

## レジューム

phase 2 (環境復旧後): (1) ecc q19 k8 (宣言 item 2; 期待 EXHAUSTED は予想であって証拠でない)、
(2) capcount q17 d=3..8 census 確定 (宣言 item 3)、(3) ecc q17 k8 run2 決定性、
(4) SA/greedy で AG(2,17) の完全 9-cap witness 探索 (見つかれば min=9 が厳密確定)、
(5) PG(2,29) の全方向 k=14 witness 探索。着手前に必ず最新 main 再取得・並走確認。
