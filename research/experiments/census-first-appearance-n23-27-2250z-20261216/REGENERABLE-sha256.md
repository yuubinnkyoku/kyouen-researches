# REGENERABLE: フルセンサス出力（kit 外・ハッシュで担保）

フル出力 `ext2-n{23..27}.json`（circles 全行を含む・計 9,682,415 バイト）
はサイズのため kit には含めない。以下の sha256 と再現コマンドで担保する。
2 回の独立実行（run1 / run2）で byte-identical を確認済み。

```
python3 scripts/probe_nonhalf_ext2.py 23 output/ext2-n23.json
python3 scripts/probe_nonhalf_ext2.py 24 output/ext2-n24.json
python3 scripts/probe_nonhalf_ext2.py 25 output/ext2-n25.json
python3 scripts/probe_nonhalf_ext2.py 26 output/ext2-n26.json
python3 scripts/probe_nonhalf_ext2.py 27 output/ext2-n27.json
```

| file | size (B) | sha256 (run1 = run2) |
|---|---|---|
| ext2-n23.json | 1,090,481 | 8401aee5f5cdf0c72b638a4a58e2e7108983be4fa0b38b94a85b1b7a21935415 |
| ext2-n24.json | 1,430,213 | 54bcdfec0e46fedc78ffd5d082d80fd1921eb330af7d30fa76a1f662fd796ddc |
| ext2-n25.json | 1,851,888 | d4a05f31c15e0b7f20f2ae13f25050395fa6ec81fc6dfedbc179bc7bcdcbb484 |
| ext2-n26.json | 2,353,084 | db187898abed346deb4bee54624d34d107cfa7c58b22b1e10607928e5b873598 |
| ext2-n27.json | 2,955,899 | 9884ecd1d12491d289a4d6f8d5412883b7129a75272e8e0a60dd4953f262f6ba |

交差検証（n=19..22 は出版 probe_nonhalf_ext.py と byte-identical）:

| n | sha256（= 2035z kit 出版 probe 出力） |
|---|---|
| 19 | 1fba8fb9065c9c1c17c6b6e2e1d461378e1a2d6b7dc09bcbf0d1ab5f4a0b9d5 |
| 20 | d0c5734944864696a058d0124668c8651e52a83acecf385a58b54d0739e18680 |
| 21 | 15a9ea439bf178ccacd93f4834429c953028bc2c6ffa9088da9f286b67353b70 |
| 22 | d64ae1ee3e0b3b419c29c093506c670489628241d438b05cdedb18a35e7e4a5a |

kit 収録の `ext2-n{N}-compact.json` はフル出力から circles 全行を
`circles_new_denom`（cd∈{18,26,34,38}）だけに置き換えたものであり、
それ以外の全フィールド（nonhalf_m5・nonhalf_unique_m3plus・denom_hist・
m5_by_m・violations・allPass）はフル出力と同一。
