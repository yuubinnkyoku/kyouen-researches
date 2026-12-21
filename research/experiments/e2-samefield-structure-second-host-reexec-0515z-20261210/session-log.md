# session-log: e2-samefield-structure second-host re-exec (0515z, 2026-12-10)

対象: `research/experiments/e2-samefield-structure-20261209` (s11 高速レーン 2026-12-09 刊,
K1948)。本セッションは長期レーン (n11) の sandbox 第二ホスト。

## S1: ゼロ転写 fetch (2026-12-10T05:00Z 時点の main)

GitHub コネクタ (get_file_contents) でキット 5 ファイル + 入力分岐表 2 件を取得し、
sandbox の file_system.write_file で直接保存 (ハッシュゲートでバイト完全性を担保する
零転写経路)。

| ファイル | git blob SHA-1 (取得通知 vs 再計算) | sha256 ピン |
|---|---|---|
| scripts/same_field_pairs.js | dee1644c… OK | 8b38b829… OK (直接) |
| scripts/quartet_products.js | 9823eacc… OK | e3f9ea20… OK (直接) |
| output/same_field_pairs.log | 9cc39e94… OK | 182623fd… OK (直接) |
| output/same_field_pairs_16m.log | 5a4508b0… OK | a6fc4f84… OK (直接) |
| output/quartet_products.log | e79bbfd1… OK | 77784aab… OK (直接) |
| (入力) e2_branch_table_16m.log (K1947 kit) | 15bc431c… OK | 72d005a1… OK (直接) |
| (入力) e2_branch_table_1m.log (K1944 kit) | 8b6de32c… OK | 3a64309f… OK (**+LF 則**) |

- git blob SHA-1 gate: **7/7** (python3 で `sha1("blob <size>\x00" + bytes)` を再計算)。
- キット 5 ファイルと 16m 分岐表は MANIFEST ピンと**直接一致**。
- 1m 分岐表 (K1944 kit 由来) は e2-master 再実行 (031d442e) で発見された **+LF 則**
  (repo bytes + 末尾 LF == pin) で一致。実行には著者の真の出力バイト (LF 復元・
  sha256 3a64309f… に一致) を使用。スクリプトのパース (split) には末尾 LF の有無は
  影響しないが、著者バイトを厳密に再現する意味で復元して使用。

## S2: 実行 (3 出力 × 2 走)

環境: node v22.23.5, Python 3.12.14 (sandbox・repo checkout なし・外部ネットワークなし)。

```
node same_field_pairs.js table1m_pluslf.log      # exit 0, 即時
node same_field_pairs.js table1m_pluslf.log      # exit 0
node same_field_pairs.js e2_branch_table_16m.log # exit 0, 即時
node same_field_pairs.js e2_branch_table_16m.log # exit 0
node quartet_products.js                         # exit 0, 即時
node quartet_products.js                         # exit 0
```

- 1m 表 (65 分岐・212 class rows): run1 == run2 == 出版ログ **byte-identical**
  (sha256 182623fd…, 8,908 B)。同一場ペア 9・a+c=9b 65 分岐 FAIL=0・
  d1 保存 38/38 メンバー対・span 一致 18/38 再現。
- 16m 表 (110 分岐・110 class rows): run1 == run2 == 出版ログ **byte-identical**
  (sha256 a6fc4f84…, 13,068 B)。**同一場ペアちょうど 14** (全て D 比ちょうど 9・
  pos-neg 混合・3 つ組なし)・単項スワップ写像 κ/λ・Φ 構成 49 neg 分岐
  (L1preserved 49/49・うち 14 がセンサス pos 分岐)・τ 相互逆性 τ(lo)·τ(hi)=−1/3・
  d1 保存 (9 ペア rep レベル) 再現。
- quartet_products.js: run1 == run2 == 出版ログ **byte-identical**
  (sha256 77784aab…, 2,390 B, TOTAL_BAD=0)。Q1 (neg(53,41),pos(65,29))×
  (neg(33973,17876),pos(16690,593)) と Q2 (neg(65,41),pos(89,17))×
  (neg(46804,28013),pos(21865,3074)) の双線形 τ 積恒等式
  (w_neg=−den(τ(A₁))·num(τ(B₂)) = −812301 / −1321767・交差 span 対応など) 全 OK 再現。
- 決定論は構造的 (Date/乱数なし・BigInt のみ・探索順固定) で、
  ホスト間 byte-identity は期待どおり。

## S3: push 前確認 (2026-12-10T05:10Z)

- 最新 main HEAD: cdafd42b (04:52:52Z, 本セッションの branch-local-obstruction
  fetch-back fixup。以降の並走コミットなし)。
- `research/experiments/e2-samefield-structure-second-host-reexec-0515z-20261210/` は
  404 (パス空き)。
- `research/log/2026-12-10-s11-e2-samefield-structure-second-host-reexec.md` は
  404 (パス空き)。
- e2-samefield-structure の再実行キットは main に存在しない (重複なし)。

## S4: 出版

`file_system.read_file → github_app.push_files` のゼロ転写経路で 14 ファイルを 1 コミットで
main に直接反映 (branch/PR なし・AGENTS.md 規約どおり)。

## S5: fetch-back 検証 (出版後・2026-12-10T05:15Z)

push コミット 0cb74ade (2026-12-10T05:12Z 頃) の全 14 ファイルを GitHub コネクタで
再取得し byte-exact 照合:

- **fetch-back 14/14 byte-exact MATCH** (cmp 全件一致・出版原盤と完全同一)。
- 特記事項: `scripts/e2_branch_table_1m.log` は LF 復元版 (sha256 3a64309f… に直接一致)
  を出版したため、本キットの repo コピーは K1944 元キットの repo コピー (末尾 LF 欠損・
  +LF 則) と異なるバイト列で、**K1944 の MANIFEST ピンに直接一致する初の repo 正本**
  となった (監査者は本キットのコピーを hash すれば +LF 操作なしでピン一致する)。
- 出版直前の main HEAD は cdafd42b (04:52:52Z・本セッションの fixup) で不変・
  e2-samefield-structure 再実行の並走出版なし。

## 開示

- check.py / build.py 未実行 (repo checkout なし・sandbox 実行・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は UNKNOWN のまま。
- 同一セッションの成果: e13 重複検証 (出版せず・非重複プロトコル)・
  e2-split-flip 再実行キット (f7d4679d+14445b82)・
  e2-branch-local-obstruction 再実行キット (8d7f8d79+cdafd42b)・本キット。
