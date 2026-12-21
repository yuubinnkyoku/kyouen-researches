# n11-5969-dup-confirm-1230z-20261209 — r5969==r2779 dup再現検証スクリプト（完了前出版・script-first）

## 目的

14170レーンの最終queue行 r5969 の dup義務（r5969==r2779, 14171 `_n11-218th-class14171-lane`）の
第三者機械検証スクリプト。**本キットは14170ドライバーがr5969に到達する前に出版される**
（script-first policy: f181dcc5, 92509d78, f8520e2f前例）。r5969は14170 queueの最終行であり、
完了で LANE14170_DONE（58/58）となる。

期待値はすべて14170レーンのpreregistered pinned predictions
（dup-partner-predictions.txt, 2026-12-09T09:36:00Z、ドライバーのr5969到達前）と
14171側の測定済み一次資料（r2779: 2026-12-09 06:57-07:49Z）から取られる:

- gate: `2 7147849 15000000` (LOSS(2) @7,147,849 @15M, 4/4 node-exact)
- third: `2 8417208 15000000 pair-identical` (LOSS(2) @8,417,208 @15M, A/B pair-identical)
- key `1152921504606847008:70437463654402`, worklist s5_index 483963, legal 100

## ファイル

- `verify_dup_closure2.sh` — 独立bash検証器（G1-G12, 24検査）。r5844/r5967クロスチェック
  （336707c9, VERIFY_DUPCLOSURE_OK=50/BAD=0）の第二実装ファミリ。python実装
  （check_r5844_dup.py/check_r5967_dup.py, bb4a3b9d/224c4d05）とコード共有なし。

## 検査構成（G1-G12）

- G1: worklist pin sha256 202992f5...（`_coverage-census-20261208-2230z/input/probe-worklist.csv`）
- G2a/G2b: worklist上のr5969行・r2779行が同一key/index/legal（dup行の定義確認）
- G3a: 両レーンのr5969/r2779 input CSVのsha256一致
- G4a/G4b: third_impl.js pin 08ea958f...（両レーン同一）
- G5a/G5b: gate .done byte-exact（予測対14170、14170対14171）
- G6a-G6e: gate 4pp replay行のnode-exact単一性・key照合・cross-lane一致
- G7a/G7b: third .done byte-exact（予測対14170、14170対14171）
- G8a/G8b: レーン内third A/B pair-identity（非意味フィールドid(2)/wall(9)は設計除外）
- G9a/G9b: third A/Bのcross-lane raw identity
- G10a/G10b: pinned prediction対照
- G11a/G11b: lane14170.log行照合
- G12: pp .err空（4ファイル合計0バイト）

## 出版時点の状態（2026-12-09 ~12:30Z）

- 14170ドライバー: r5968 gate完了（12:22:35Z, LOSS(2) @11,108,953）、third pair実行中。
  r5969未到達。本キット出版はr5969完了に先行する。
- 14171側r2779一次資料は完了済み（gate 07:01Z, third 07:47-07:49Z）で、
  ドライラン（r5969ファイル欠落状態）で14171側検査11 PASS / 欠落分13 FAILを確認済み。
  FAILはすべてr5969ファイル未生成に起因（G5a/G5b/G6b/G6e/G7a/G7b/G8a/G9a/G9b/G10a/G10b/G11a/G11b/G12）。
- 既知の設計注記: G6aの`echo|wc -l`は空入力で1を返すため、ppファイル全欠落でも
  G6a単独はvacuous PASSになり得るが、G6bがreplay行の実在で補完する。

## 実行方法

```bash
bash verify_dup_closure2.sh   # r5969完了後。exit 0 iff BAD=0
```

成功時は `VERIFY_DUPCLOSURE2_OK=24 BAD=0`。2回実行してbyte一致を確認する。
結果はoutput/に保存し、成功時のみcloseout扱い。WIN/LOSS conflict・node-exact
violationは即座にFAILとして報告される。

## エピステミック状態

11x11空盤は**UNKNOWN**。verdicts未消費。WIN/LOSS裁定はchain ownerのみ。
nodesはdf-pn帳簿であり勝敗・距離ではない。本キットはdup行の再現性検証のみを行う。
