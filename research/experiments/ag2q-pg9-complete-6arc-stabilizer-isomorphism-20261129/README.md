# K1431: PG(2,9) 完全6-arc 安定化群の同型類型 (A5) + q=8 (S4)

publish-then-execute。宣言: `research/log/2026-11-29-ag2q-pg9-complete-6arc-stabilizer-isomorphism-K1431-declaration.md` (commit 5e6df2e2, HEAD pin b74d313c)。

## 主張

- PG(2,9) 完全6-arc の setwise PGL(3,9)-安定化群 ≅ **A5** (位数60・census {1:1,2:15,3:20,5:24}・推移的次数6作用・点安定化群 D5・位数5の元はすべて (5,1) 型・単純)。
- PG(2,8) 完全6-arc の setwise 安定化群 ≅ **S4** (位数24・census {1:1,2:9,3:8,4:6}・正規部分群 {1,4,12,24})。
- frame-incidence: frameを含む完全6-arc は q=9 で6個・q=8 で45個 (3軌道×15、canon-set分類で直接確認)。

## ファイル

- `stab_identify.py` 主実装 (14 checks)。`out/stab_identify.json`
- `verify_stab_independent.py` 独立検証器 (6 checks・別GF実装・別frame-projectivity構成)。`out/verify_independent.json`
- `gfpg.py`, `exp_pg6arc.py`: K1430 kit からの verbatim copy (provenance: commit b74d313c, sha256 は MANIFEST 参照)
- `pg9_single_orbit.json`: K1430 出版出力の copy (較正入力)
- `fresh_run.sh`: 全再生成 + byte一致検査 (約10秒)

## 再現

```sh
./fresh_run.sh
```

決定的 (seedless)。3回実行で `out/*.json` は byte-identical。

## ステータス

宣言からの偏差ゼロ。開発バグ3件 (検証器) は PROOF.md に開示。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict不消費。
