# MANIFEST-sha256 — circle-65-slice-parallel-1840z-20261217

| file | bytes | sha256 |
|---|---|---|
| README.md | 5,522 | 0f4369dfb25823abd0e8fd7840d80c670ef9c929ae2e15f338636c1ec2586067 |
| scripts/canon65par.patch | 1,203 | 864f7a79713f050e0aacb54ba7b7f6c1d4059f0c1460dc88e83cc430feb929f3 |
| scripts/canon65par.js | 113,910 | df9bf4617f09fd7c86c4b03bde0944fa8d5297217080b3515838c59e58ef6efc |
| scripts/slice_partition.js | 5,544 | 82af74cf682e5c71972e7dc9918a17bd4550638415216343092bcdeb282882d1 |
| output/parallel-verification.json | 4,087 | 1ed13c0a3852bacef72974dc565b302a7d5add4dc48fe824ecfd66b7613cf3d7 |
| output/phaseA.jsonl | 122,924 | 51939c21dc4436760a56354ffde808fda0f7a1201be2d532ca5781104485ee42 |
| output/par-merged.jsonl | 183,523 | 92843dbd4974d3c1c242b30458aad12f2e7ba3d6dc9410d3b18a54808aa8b8d4 |

参照（読み取り専用）: 逐次参照record gate-273223.jsonl（sha256 8f2ca366…・1720z kit公刊値・
本セッションで第7レーン再現済み）。worker中間ファイル（par-w0/w1.jsonl・only-w0/w1.txt）は
par-merged.jsonlとparallel-verification.jsonで完全に記述されるためkit外。

## アドエンダム（whale phase A適用・進捗push 3と同一commit）

| file | bytes | sha256 |
|---|---|---|
| README.md | 7,493 | 1dfaf3e9d90419c2a0228e8b31e8ff9040a00e973603014ad3e97cb54d7874af |
| output/phaseA-whale-summary.json | 1,573 | 171b43d3cdb3fcb287f5b2012cdc3fa90118f7ec6d1c3e9460622009e42b6d0a |

phase A record（pa-269412/269414.jsonl）は出版whale recordからrecipeで再生可能なため
出版外（検証手順: 両recordに `canon65par.js canon-slice65 --thresh 1e10 --only 空ファイル`
を適用し、split行のslice→c0/c1写像を比較・1,203/1,203一致を確認）。

## 追記（269410レーン横断検証・同一commit）

| file | bytes | sha256 |
|---|---|---|
| README.md | 8,685 | e3c5560350ddd713dbffdc3f2cd1553ad144e69583e3e4f640aa9b3452414a58 |
| output/phaseA-whale-summary.json | 1,703 | 7a458edd2d71f5ab95e5df0f555c79c74a1bf3c75c478cf2832130792860ef3c |

269410検証の再現手順: 1645z kitの公刊 `output/whale-269410.jsonl` を取得→
phase A（thresh 1e10・`--only` 空ファイル）→ pa-269412.jsonl（本kitのrecipeで
whale-269412.jsonlから再生）とslice→c0/c1写像を比較。

## 追記2（269416 fresh-start検証・同一commit）

| file | bytes | sha256 |
|---|---|---|
| README.md | 9,777 | cd648fedca0f539c934338d96ddb8fa132c07b89d40d5d521e10ba87e2e84380 |
| output/phaseA-whale-summary.json | 1,908 | 0d1ca85992f2088e386288a6d2e7093d027f1fe994ad13c8911adf7924b98ea2 |
