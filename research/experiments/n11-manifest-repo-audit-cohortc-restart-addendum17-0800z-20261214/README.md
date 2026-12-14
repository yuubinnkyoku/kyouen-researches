# n11 manifest-repo audit, cohort C restart — addendum 17 (0800z, 2026-12-14)

cohort C v2 manifest-repo 監査の addendum 17。前段（addendum 16, 0700z）の done 187 から引き続き、idx 220-266, 268 の軽量スコープ 48 件をクローズし、done 235 / light 275（heavy 34）まで到達した。

本監査はキット輸送整合（manifest pin vs repo 内容）の検証であり、探索の再実行ではない。11×11 空盤の勝敗は本監査の対象外で UNKNOWN のまま（verdicts 不消費、WIN/LOSS 裁定は chain-owner 専限、nodes は df-pn ledger counts であり距離ではない）。check.py / build.py は repo checkout なしのため未実行（慣例開示）。

## 今回クローズしたスコープ（48 件、全て final record を output/ に JSONL 収録）

- idx 220-246: e2/e3/e4/e5/e6/e7/e8 系（wcensus-span16m, neither-patterns, global-neither-threshold, zclass-*, hardneither-census, sharpened-hardneither 各ペア）ほか、全行 OK。
- idx 247: g-reconfiguration-census-20261209 — **FINDING C13**（下記）。
- idx 248-252: point-set-excl3 系ほか、全行 OK。
- idx 253: hesse-embedding-q-mod3-theorem-20261128 — **FINDING C14**（下記）。
- idx 254-266, 268: k1922-box-2-2-9（**FINDING C15/C16**, idx 255）、k1922-grundy-m6-m8、pg25-s4-orbit-census / characterization / structure、pg2q9-baer-pair-blocking、planar-k2d-a7-gap ほか。
- idx 267 (planar-k2d-8x9-exact-20261207) は 767 行の巨大 manifest と判明したため heavy に再分類（部分状態 25/767 行は冪等再開可能）。

## FINDING C13（g-reconfiguration-census-20261209, idx 247）

README.md と scripts/g10.js が manifest 出版コミット fba93b70d8（2026-12-09T23:42Z）の 15 分後のコミット 08ffaef14f（23:57Z）で内容改変されたのに MANIFEST-sha256.txt が再生成されていない。出版時リビジョンでは両者とも plus-newline で pin 一致。現行 main の実効 pin（末尾改行つき換算）: README.md=4073056e875c350843ff11e298374c3279e3657efa41b622a5cabb1c289226d8, scripts/g10.js=c4447ca7841a7c41e99bb12e1ee9a25b13015b777e00de06ac6d34ea6b347b63。owner action: manifest 再生成または repin。

同キットの scripts/g9bridge.js は純粋な出版時末尾改行輸送損失（C8 級 #6）で、修復コミット d78cb9f0058bd808ac15161f23700c0f5e2544d6 で末尾改行を復元し fetch-back 検証済み（sha256 == pin 903e7852bfaadc42b877a934256e2d58e550aa91c041f4e45f09c5b68a229e0f）。

## FINDING C14（hesse-embedding-q-mod3-theorem-20261128, idx 253）— 良性

manifest はルート相対パスで記載されているが実体は scripts/（6 ファイル）と out/（3 ファイル）に配置されている。全 9 ファイルとも再配置先で byte-exact に pin 一致（out/ 側 3 件は本セッションで手動検証）。内容ドリフトなし。runner7 の再配置候補に out/ を追加する構造改善を行った（scripts/runner7.js 収録版に反映）。

## FINDING C15（k1922-box-2-2-9-20261209, idx 255）— 1 文字 pin 転写 typo

scripts/verify_grundy_mask_py.py の manifest pin `6e9410c9cc1105270da8b0496741e664fb...` は実内容 hash `6e9410c9cc1105270da8b0496741e662fb...` とちょうど 1 桁のみ異なる（32 桁目 4 vs 2）。SHA-256 の雪崩効果により内容変化では起こり得ないため、manifest の pin 転写 typo と確定。owner action: `6e9410c9cc1105270da8b0496741e662fb912a10041c9c8f6b97a69fc78ba950` への repin。

## FINDING C16（k1922-box-2-2-9-20261209, idx 255）— 未 push ローカル内容からの pin

output/quad_classify_22m.log, output/sbound_22m.log, output/verify_cross3_237_335_2210.log, output/verify_tau_2_2_10.log の 4 log は repo 内容と全改行変換でも不一致。当該 log は 05:25Z（commit 7642238142）が最終 push だが MANIFEST は 07:14Z（45dff8a98e）まで 5 回再生成されており、最終再生成は push されていないローカル内容から計算されたと判定。owner action: repo 内容への repin、または pin 対応ローカル版の push。

## 実装改善

- runner7.js: MISSING 行の再配置候補パスに `out/` を追加（idx 253 で out/ 配置を見落として偽 MISSING になった教訓）。
- 監査継続のための per-row state / supervisor2 運用は addendum 16 と同一（RUNNER-EDGE-3/4 対策済み）。

## 独立検証方法

1. 本キット scripts/ の runner7.js + supervisor2.js と sha256-inc.js（addendum 16 収録・20 検証ベクトル済み）で、output/audit-rows-*.jsonl の各 record の manifest/sha を再取得して rows を再検証できる。
2. state-cohortc-v2-0800z.txt に done/heavy の全リストと再開手順（supervisor2 id=0269 から）を記録。

## エピステミック状態

11×11 空盤は UNKNOWN。本アドエンダムの全記録は kit 輸送整合の監査事実であり、勝敗主张ではない。
