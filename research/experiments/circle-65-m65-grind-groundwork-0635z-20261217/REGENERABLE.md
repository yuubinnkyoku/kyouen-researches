# REGENERABLE — census65on65-full.jsonl（kit 外・16MB）

全 565,278 行のワークロード表（`{"i":idx,"k":k,"e":enumeration}`・idx 順 = derive6565 の割当順 = census65on65 モードのケース反復順）。

- 行数: 565,278
- sha256: `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44`
- サイズ: 16 MB（`wc -c` = 16,708,939 bytes 級・正確な値はローカル再生成時に確認）

## 再生成コマンド（決定性確認済み）

```sh
node grind65_precompute.js census65on65 --from 0      --to 120000 --out census65on65-full.jsonl
node grind65_precompute.js census65on65 --from 120000 --to 240000 --out census65on65-full.jsonl
node grind65_precompute.js census65on65 --from 240000 --to 360000 --out census65on65-full.jsonl
node grind65_precompute.js census65on65 --from 360000 --to 480000 --out census65on65-full.jsonl
node grind65_precompute.js census65on65 --from 480000 --to 565278 --out census65on65-full.jsonl
sha256sum census65on65-full.jsonl   # 上記 sha256 と一致すること
```

計 173 秒（1 コア・cgroup 1.04GB 環境）。1 ページ（2,000 行）の再実行が byte-identical であることを確認済み（kit README の決定性節）。

## 集計（census65on65-summary.json と同一・正本はそちら）

- 総列挙 4,218,855,878,118,032
- byK: k4 96,554 割当 / 298,553,891,812,512・k3 172,775 / 956,188,073,431,392・k2 295,949 / 2,964,113,912,874,128
- 層: zero 8,056・[1,1e6) 493,106・[1e6,1e9) 56,674・[1e9,1e12) 7,209・≥1e12 233
- whale（≥1e12）233 割当・総量 3,919,891,503,150,712（92.91%）・最大 idx 269,329 = 1,029,816,560,841,112
