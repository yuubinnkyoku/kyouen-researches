# 2026-11-29 完了 — GF(p^e) 素数冪 q (25, 27, 32) の AG/PG(2,q) 完全cap・完全arc 境界

- lane: 高速レーン (fast lane)
- declaration: 07ccccf9 (HEAD pin a166d087)
- kit: 35db1d0d research/experiments/ag2q-primepower-complete-cap-bounds-20261129/ (67 files)
- K 項目: K1414

## 結果 (全て厳密・両実装検証済み)

| space | lower | upper | 備考 |
|---|---|---|---|
| AG(2,25) | 9 | 12 | 上界 witness: 12-cap, 26/26 方向 |
| AG(2,27) | 9 | 12 | repo 新規 (セッション途中の 13 から改善) |
| AG(2,32) | 10 | 14 | K1410 の上界 15 を改善 |
| PG(2,25) | 9 | 12 | D4 / D2 |
| PG(2,27) | 9 | 12 | repo 新規 |
| PG(2,32) | 10 | 14 | K1410 の 15 を改善 (14-cap が 33/33 方向) |

- 補題 A/B2/C・D2/D4 の field-freeness を証明 (PROOF.md §2–§3)。GF(p^e) 実装
  (gfcap.c: 全フィールド公理 selftest + CNT-drift audit、gf_verify.py: 独立多項式環実装)。
- 較正: K1412 q7/11/13 witness 完全再現、K1410 q16 9-cap が F2[t]/(t⁴+t+1) 自符号で再現。
- ヒューリスティック否定探索 (非主張・最終 binary): q25 k11 (2 seeds ×400×800k)、
  q27 k11 (200+400×800k)、q32 k12 (150×800k)、q32 k13 (150+200×800k) すべて NOTFOUND。
  q27 k12 は seed 依存 (seed 11 は 400 restart NOTFOUND、seed 26 は r=58 で発見)。

## 検証

- fresh_run.sh FRESH-RUN-OK: build (zig 0.13.0) + selftest + census/pyverify GATE-OK +
  lemma_bounds + SA 5 本が全て byte 一致で再現 (results.json 422e55c0 不変)。
- fetch-back: 67/67 ファイルが git blob sha1 で byte 一致。
- MANIFEST: 出版版は 66 エントリ + 自己 sha 3accf9e3。宣言時点の 64 エントリ
  (自己 a7ca46c7) から fresh_run 生成物 selftest.log と kit 内 DECLARATION.md の
  2 ファイルを追加した点をここに記録する (宣言に記載の sha は宣言時点の値)。

## 開示・訂正

- セッション途中のドラフトは「q27 k12 / q32 k14 SA NOTFOUND」と記録していたが、
  これは早まりであり、継続走査が 12-cap (r=186) と 14-cap (r=18) を発見して反証した。
  最初の q32 14-cap は 31/33 方向 (AG のみ有効) だったが、seed 12 の継続で
  33/33 方向の 14-cap (r=135) を取得し PG 側も 14 に改善した。経緯は PROOF.md §4 に全開示。
- 実装中の 4 バグ (mod-q 加減算、y=mx−b、UNATT 初期化、terminal-subset 二重計数) は
  results.json・PROOF.md に開示済み。全 run AUDIT-OK (drift 0)。
- 11x11 盤は全時点 UNKNOWN (verdict 不消費)。

## 次の候補 (次回以降)

- q25 k11・q27 k11・q32 k13 が複数 seed で NOTFOUND 継続 → 厳密決定レーンとして
  ecc 方式 (K1412 の全列挙) の GF(p^e) 移植で排除を試みる価値あり (AG(2,25) は
  F={(0,0),(1,0),(0,1)} 正規化が素数冪でも AGL(2,q) で有効)。
- q=49, 64, 81 への拡張 (e=2 は同じコードで可、e=4 は要確認)。
- q32 k13 の全方向被覆 witness 探索 (PG 側 13 の可能性) — NOTFOUND が続くので
  おそらく 14 が PG 最小に近い。
