# session-log: e2-split-flip second-host re-exec (0450z, 2026-12-10)

対象: `research/experiments/e2-split-flip-20261209` (s11 高速レーン 2026-12-09 第18セッション刊,
K1975/K1976/K1977)。本セッションは長期レーン (n11) の sandbox 第二ホスト。

## S1: ゼロ転写 fetch (2026-12-10T04:46Z 時点の main)

GitHub コネクタ (get_file_contents) で 6 ファイルを取得し、tool-result JSON から
`jq -j` で byte-exact 抽出 (ゼロ転写・手転写なし)。

| ファイル | git blob SHA-1 (取得通知 vs 再計算) | sha256 (MANIFEST ピン) |
|---|---|---|
| scripts/e2_split_flip.js | 54e523ec… OK | f0dabbfc… OK |
| scripts/branches_110.txt | 9c024e34… OK | e9935149… OK |
| scripts/e2_w_census_span16m.log | 59bc426f… OK | ef6249ba… OK |
| scripts/sweep_branches.log | bd90eabd… OK | 60fd1601… OK |
| output/run1.log | 99bfe6ab… OK | 43bcbc83… OK |
| output/run2.log | 99bfe6ab… OK | 43bcbc83… OK |

- git blob SHA-1 gate: **6/6** (python3 で `sha1("blob <size>\x00" + bytes)` を再計算)。
- sha256 は元キット MANIFEST ピンと**全件直接一致** (repo バイトそのまま。
  e2-master 79ba75b5 キットで見つかった「+LF 則」は本キットには不适用)。
- branches_110.txt は e13 再実行ステージングで sha256 検証済みの同一バイト
  (git blob 9c024e34) を再利用。

## S2: 実行 (2 走)

環境: node v22.23.5, Python 3.12.14 (sandbox・repo checkout なし・外部ネットワークなし)。

```
node scripts/e2_split_flip.js --write run1.log   # exit 0, ~2.4s
node scripts/e2_split_flip.js --write run2.log   # exit 0, ~2.4s
```

- run1 == run2 == 出版 run1 == 出版 run2 **byte-identical**
  (sha256 43bcbc8330453c95ec97ae72c2c5f157f0c55079111ea701f8bd56b4d6e8b1ba, 16,449 B)。
- stdout も --write 出力と byte-identical (run1/run2 とも)。
- assertions passed: 15396, failed: 0 / TOTAL_BAD = 0 / ALL CHECKS PASS。
- 再現数値: T1 668/668・S3 統一判定 668/668・S4 flip 668/668 (flip 有効 228)・
  ダイコトミー 19/89/2 (mixed: neg(5,4) 36/76, pos(37,1) 8/12)・
  T5 軌道不変性 (census 点+ゴースト種 122 軌道・1586 点検査)・
  ゴースト軌道 6 とも flip-only・in-box 110/110 完了
  (main-only 220 / flip-only 220 / both 116 / neither 4)・
  **pos(89,17) neither 4 点 (±55,±219)**・neg 49 分岐すべて p/q ∈ (1/2,2)。
- 決定論は構造的 (Date/乱数なし・MR 底固定・探索順固定・BigInt のみ) で、
  ホスト間 byte-identity は期待どおり。

## S3: push 前確認 (2026-12-10T04:50Z)

- 最新 main HEAD: b684062d (04:43:50Z, 並走セッションの e2-quartet-master 再実行キット。
  本キットとパス重複なし)。
- `research/experiments/e2-split-flip-second-host-reexec-0450z-20261210/` は 404 (パス空き)。
- `research/log/2026-12-10-s11-e2-split-flip-second-host-reexec.md` は 404 (パス空き)。
- e2-split-flip の再実行キットは main に存在しない (重複なし)。

## S4: 出版

`file_system.read_file → github_app.push_files` のゼロ転写経路で 10 ファイルを 1 コミットで
main に直接反映 (branch/PR なし・AGENTS.md 規約どおり)。

## S5: fetch-back 検証 (出版後・2026-12-10T04:46Z)

push コミット f7d4679d (2026-12-10T04:45:09Z) の全 10 ファイルを GitHub コネクタで
再取得し tool-result JSON から byte-exact 抽出して push 原盤 (ローカル) と照合:

- **fetch-back 10/10 byte-exact MATCH** (cmp 全件一致)。
- git blob SHA-1 スポットチェック 3/3 一致 (run1/run2 ログ 99bfe6ab…・
  e2_split_flip.js 54e523ec…)。
- 出版直前の main HEAD は 710bd14f (04:44:59Z, 並走の e2-quartet-master fetch-back
  コミット・パス重複なし) に移動していたが、e2-split-flip 再実行の競合なしを確認済み。

## 開示

- check.py / build.py 未実行 (repo checkout なし・sandbox 実行・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は UNKNOWN のまま。
- 同一セッションで e13 (e81466d4) の第二ホスト再実行も実施し完全一致したが、
  出版の窓で並走の同一内容キット (1f986166, 0440z) を検知したため非重複プロトコルにより
  出版せず。本キット出版時点で e2-split-flip 再実行の並走出版はない。
