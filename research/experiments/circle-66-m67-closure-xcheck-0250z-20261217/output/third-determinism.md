# 第 3 実装の決定性記録（3 回 byte-identical）

`python3 scripts/xr66_third.py output/census66.json output/run67on66.jsonl`
を 3 回実行（同一マシン・非並列・約 49 秒/回）。

| run | stdout (third-vantage.json) sha256 | stderr (per-case 詳細) sha256 |
|---|---|---|
| 1 | 7977a7d9c7e5ae8bee30be76d16456a411f15db365f1caaa6c0804ebe4061769 | b79f3f0aacaa8ffabebdf3c8ced2cf247835d5331abfba7002c13feea961a0e9 |
| 2 | 7977a7d9c7e5ae8bee30be76d16456a411f15db365f1caaa6c0804ebe4061769 | b79f3f0aacaa8ffabebdf3c8ced2cf247835d5331abfba7002c13feea961a0e9 |
| 3 | 7977a7d9c7e5ae8bee30be76d16456a411f15db365f1caaa6c0804ebe4061769 | b79f3f0aacaa8ffabebdf3c8ced2cf247835d5331abfba7002c13feea961a0e9 |

stdout 22 checks 全 PASS・fail 0。`output/third-vantage.json` は run-1 の
stdout、`output/third-case-detail.log` は run-1 の stderr をそのまま
収録（per-case の mode/leaves/closed/cyclic 全行）。

枝刈り 6 ケースの pruned leaves == closed（5,712 / 37,696 / 1,080 ×4・
計 47,728）は 3 回とも同一値。非枝刈り 65 ケースの leaves 総和
919,712 == exactEnum 919,712 も 3 回同一。
