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
| output/unsolvable_2000_compact_q1.jsonl | cf6487881b964215d6e12ebd3d9935fb40c7e1883ee172258bb883a2834fdfb5 | 不可解決定表 1/5（5,331 行） |
| output/unsolvable_2000_compact_q2.jsonl | 22d18f07c4fa327a7bdfdc4bb54ba5458a7aaa8bcff7bb007c136fce1be87962 | 不可解決定表 2/5（5,331 行） |
| output/unsolvable_2000_compact_q3.jsonl | 1bbbd3c73738aeaa13eabac887c3de812a61b179d434f30f2e8fc9ac6e6d8271 | 不可解決定表 3/5（5,331 行） |
| output/unsolvable_2000_compact_q4.jsonl | dbbccae2986213209a2c4855edc2471efcce7738e306bc25f7e712b9d5412595 | 不可解決定表 4/5（5,331 行） |
| output/unsolvable_2000_compact_q5.jsonl | 9f51b22c6b9cce3800ea96a6f9499d3a38732cd8d53a0e62545d47d14dbf3f53 | 不可解決定表 5/5（5,330 行・計 26,654） |
| output/localok_300_decisions.json | 2c741d0599c4bcbcbc67a115e7d123e6e6931d9986acfabb39a8c7e6f7f6340a | u,v ≤ 300 完全判定表（809 localOK） |
| output/criterion_verify.log | ffc4fa66f05f22a255c9ba17ae1b6f1cedb40bdf182ffbbca46146bac8869a21 | V1..V7 実行ログ（BAD=0） |
| output/compare_100.log | 7d6b7afcc10505f1fb218dc27910f5f0ba80855d23fb77cac2bc3b0e68cf8e18 | K2146 一致ログ（EXACT MATCH） |

巨大中間产物（sweep_{100..2000}.json・ckpt_localok_*.jsonl）は
スクリプト再実行で決定論的に再生成可能なため出版しない
（K2147 と同じ運用方針）。q1..q5 分割はファイルサイズ制約による
（行集合の連続分割で内容は単一掃引と同一・行数 5,331×4+5,330）。
