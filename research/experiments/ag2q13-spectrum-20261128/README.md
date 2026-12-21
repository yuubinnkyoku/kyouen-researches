# AG(2,13) s=2 完全 Grundy スペクトラム (maxG=5)

実験ID: `ag2q13-spectrum-20261128` (高速レーン・publish-then-execute。
宣言 commit `6a237d4c`, HEAD pin `90c9addb`。本 kit は fresh 再実行の成果物)。

## 結果 (有限計算・全数、三角形を含む局面に限る。規約は K1389 と同一)

- 錐 F={0,1,13}: cone_size 10,845,290 / max_g **5** / viol 0
  (G≥4 の初出現。q≤11 では maxG≤3, K1386/K1389)。
- 全盤 (AGL(2,13), N3=738,192): 三角形を含む局面 136,372,933,008、
  G 総計 {0:33,316,215,192 / 1:39,517,579,608 / 2:41,388,949,056 /
  3:21,605,403,456 / 4:487,206,720 / 5:57,578,976}。
- シグネチャ 93 (混合 33、最大多値度 5: `7|9.10.11`)。
  K1300 系「maxG≤3」の q=13 反例。K1298 パリティ違反 0。

## ファイル

- `DECLARATION.md` — 事前登録宣言 (出版済み `6a237d4c` から再取得・不改変)。
- `scripts/cone_analysis192.c` — 192-bit (3×u64) mask 錐 DP 本体。
  q=5,7,9,11 の出版 JSON と較正済み (impl・F 以外完全一致)。
- `scripts/count_cone.c` — canonical increasing-order DFS による独立の錐サイズ計数。
- `scripts/count_maximal.c` — 錐内極大キャップのサイズ別独立計数。
- `scripts/cone_node13b.js` — 独立 JS 実装 (Uint32 typed-array・オープンアドレス)。
  ゲート 6。**amendment**: 宣言の node BigInt 実装は q13 錐 10.85M 局面に
  対し >1GB のヒープを必要とし、本サンドボックスの cgroup 上限 1.04GB 内で
  は実行不能 (OOM)。よって宣言の規定に従り amendment として開示し、本実装を
  代替独立実装とした。q=5,7,11 で出版 py JSON と完全一致較正済み (q11 は
  byte-identical)、q13 で c192 と全項目一致。
- `scripts/finalize13.py` — F2/F3 不変性・クラス単位整数性 (fail-closed)・全盤換算。
- `scripts/refined_check.c` — K1404 refined key (k, M, childM 多重集合) の
  q13 全錐決定性検査 (補助解析)。
- `scripts/dump_sig.c` — 5 値混合クラス `7|9.10.11` の局面ダンプ (補助解析)。
- `out/cone_ag2q13_c192.json` (+`_F2`,`_F3`) — C 実装の錐集計。
- `out/cone_ag2q13_node2.json` / `out/cone_ag2q11_node2.json` — JS 独立実装 (ゲート 6)。
- `out/final13.json` — 整数性検査済み全盤スペクトラム。
- `out/fresh_run.log` / `out/runner.log` — 実行ログ。
- `COMPLETION.md` — 検証ゲートの結果・amendment・環境リセット再構築の開示。
- `MANIFEST-sha256.txt` — 全ファイル sha256。

## 検証ゲート (宣言 `6a237d4c` の規定)

1. 較正 q=5,7,9,11 (出版錐 JSON と完全一致) — PASS
2. 錐不変性 F2/F3 — PASS
3. 独立列挙 count_cone / count_maximal — PASS
4. 全クラス整数性 (finalize13.py, fail-closed) — PASS
5. K1298 パリティ違反 0 — PASS
6. 独立実装との全項目一致 — PASS (amendment: JS typed-array 実装で代替、詳細は COMPLETION.md)

標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。
一般 q への外挿はしない。
