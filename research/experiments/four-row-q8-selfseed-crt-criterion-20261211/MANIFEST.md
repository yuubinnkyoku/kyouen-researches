# MANIFEST — four-row-q8-selfseed-crt-criterion-20261211

出版日: 2026-12-11。sha256 ピン（出版時点）。

| ファイル | sha256 | 役割 |
|---|---|---|
| README.md | 0906778f559688c441dc53ee8031016bd3f243a2c358dce8330fd89b82f7427c | 定理・結果・検証・教訓 |
| scripts/sweep_ext.js | e147d672981ce7293eb93e0885af6e2481c2bee0427e6722e003a0bb8854eb22 | 掃引本体（CRT 判定+RESUME） |
| scripts/compare_100.js | 43cd952e8f687b77878468db3f1cb06ead3f7ed903eb3c4b33e4a2ceb07ee586 | K2146 出版一致検証 |
| scripts/criterion_verify.js | c0fd105377d6ab2a9750296e6a4dcf5370a6dcb785cc70fc135d8e560275fab0 | V1..V7 検証器 |
| scripts/analyze_and_slim.js | 498cd6a32b5e89bbbc8a4fc9d5f4b15565dda2b62c0b34fb160f4ae0f4213402 | 出版物生成 |
| scripts/debug_mismatch.js | da4eee53ed548b42b35ef5ed78dd45ee466113e1980d0cd8834d3479219839a4 | オーバーフロー特定（教訓の記録） |
| output/sweep_summary.json | 27dab44060bed633f88d2ee4c852f3d1c2acf1039ed55e33576fcf649181a5b9 | 掃引統計（区間・障害・kmin・下界） |
| output/solvable_2000_slim.json | 77688ddf1eb2251e9ae3ad1dc5251a98d993990b1493c65c9015964812c6eb6f | 可解 1,412 族（素数冪・kmin・T・seed sha256） |
| output/unsolvable_2000_compact_p1.jsonl | 1bf0ab065ddc9fa79b39de4e8cb06b12af2cf3fc831143750a7873f558ba62d2 | 不可解 u ≤ 999（14,867 行） |
| output/unsolvable_2000_compact_p2.jsonl | cdb3540bdb468d66fa65b674b694416399b67faa12b69f2c0ada327a3f733308 | 不可解 u ≥ 1000（11,787 行） |
| output/localok_300_decisions.json | 2c741d0599c4bcbcbc67a115e7d123e6e6931d9986acfabb39a8c7e6f7f6340a | u,v ≤ 300 完全判定表（809 localOK） |
| output/criterion_verify.log | ffc4fa66f05f22a255c9ba17ae1b6f1cedb40bdf182ffbbca46146bac8869a21 | V1..V7 実行ログ（BAD=0） |
| output/compare_100.log | 7d6b7afcc10505f1fb218dc27910f5f0ba80855d23fb77cac2bc3b0e68cf8e18 | K2146 一致ログ（EXACT MATCH） |

巨大中間产物（sweep_{100..2000}.json・ckpt_localok_*.jsonl）は
スクリプト再実行で決定論的に再生成可能なため出版しない
（K2147 と同じ運用方針）。p1/p2 分割はファイルサイズ制約による
（行集合の分割で内容は単一掃引と同一）。
