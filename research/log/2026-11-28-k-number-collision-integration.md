# K番号衝突の統合解消（2026-11-28）

## 概要

AGENTS.md の「統合時に main 上の番号と衝突する新規項目を再採番する」手順の実行。
`research/knowledge/items/` の走査（code search `K12 in:path` / `K13 in:path`、全 193 file）で
K番号の二重採番 14 組を検出し、各組で**先に main に存在した側が番号を保持**し、
後から出版された側を次点の空き番号 K1390–K1403 に再採番した。
新規番号の衝突確認: `K14 in:path` で items に K14xx は 0 件、K1387 は意図的に空けた（並走レーンの仮採番との混乱防止）。

## 再採番マップ（後出版 → 新番号）

| 旧 | 新 | 項目 | 先行（番号保持側） | 先行の初回出版 |
|---|---|---|---|---|
| K1254 | **K1390** | non-miquelian-inversive-arcs | K1254-generalx-merge-and-frontier-reduction | 2026-11-23 09:34 |
| K1274 | **K1391** | steiner3-spectrum-duality | K1274-strip-z6-min5 | 2026-11-23 22:44 |
| K1275 | **K1392** | k4-k5-spectrum-exact | K1275-strip-z7-min5 | 2026-11-23 23:54 |
| K1303 | **K1393** | prediag-cpsfgen-allw | K1303-pg2q9-complete-arc-orbits | 2026-11-24 20:14 |
| K1321 | **K1394** | strip-z15-min9 | K1321-pg2q9-conic-layer | 2026-11-25 14:15 |
| K1330 | **K1395** | strip-z19-min14 | K1330-pg2q8-pgammal-cap-orbits | 2026-11-25 18:35 |
| K1335 | **K1396** | strip-z20-min15 | K1335-ag2q7-grundy-two | 2026-11-25 20:24:45 |
| K1339 | **K1397** | strip-z22-min17 | K1339-ag2q5-s3-grundy-decomposition | 2026-11-25 21:37 |
| K1364 | **K1398** | pg2q13-arc-census-layers | K1364-ag2q5-s4-grundy-decomposition | 2026-11-27 21:09 |
| K1376 | **K1399** | w22-s5-layer-structure | K1376-pg25-s4-orbit-structure | 2026-11-28 12:43 |
| K1382 | **K1400** | design-parity-census | K1382-pg24-size9-orbit-structure | 2026-11-28 15:53 |
| K1386 | **K1401** | w24-s45-game | K1386-smallq-geometry-grundy-spectra | 2026-11-28 18:01 |
| K1388 | **K1402** | ag2q8-s2-full-dp-and-extension-signature | K1388-mspectrum-grundy-determinacy | 2026-11-28 19:25 |
| K1389 | **K1403** | ag2q8-s3-layer-census | K1389-ag2q11-complete-spectrum | 2026-11-28 19:25 |

各組の「どちらが先に main に存在したか」は `list_commits?path=` の当該 file の初回 commit 日時で判定した。

## 参照の更新

再採番した項目を参照する relation / Markdown 参照（items 24 file + `docs/FINITE_RING_STATUS.md`）を
参照先の意味ごとに機械確認（code search の text_matches で文脈照合）の上、新番号へ書き換えた。

- K1253 / K1252 / K1058 / K1297 → K1254 は非Miquelian 反転平面（→K1390）。
- K1291 / K1292 / K1293 / K1295 / K1297 / K1382-design / K1275-k4-k5 → K1274 は Steiner 3-設計の (s,d) 双対（→K1391）、K1275 は K4/K5 スペクトル（→K1392）。
- K1308 / K1309 / K1310 / K1311 / K1313 → K1303 は prediag CPSF band（→K1393）。K1331 / K1304 / K1359 → K1303 は PG(2,9) 完全アーク軌道（保持）。
- strip 系相互参照（K1322/K1325/K1328/K1334/K1345 → K1321・K1330、K1332/K1337/K1344 → K1330・K1335・K1339）はすべて strip 側（→K1394–K1397）。K1327 → K1330 は PΓL(3,8) 軌道（保持）、K1333/K1331/K1323 → K1321 は conic layer（保持）、K1338/K1336 → K1335 は AG(2,7) G=2（保持）。
- K1379 / K1381 / K1385-w23 → K1376 は W_22 s=5 層構造（→K1399）。K1378 → K1376 は PG(2,5) s=4 軌道構造（保持）。
- K1385-w23 / K1386-w24 → K1382 は W_24 s=6 census（→K1400）。K1383 / K1386-smallq → K1382 は PG(2,4) size-9 軌道（保持）。
- K1389-ag2q8-s3 → K1388 は AG(2,8) s=2 full DP（→K1402）。K1389-ag2q11 → K1388 は M(S) determinacy（保持）。
- `docs/FINITE_RING_STATUS.md`: K1254→K1390（4箇所、うち「K1250–K1254」の範囲表記は「K1250–K1253・K1390」に変更）、K1274→K1391、K1275→K1392。K1303/K1321/K1330/K1335/K1364 の言及は保持側の意味のため不変。
- K1334 の「K 番号 1334 は仮（repo には既に K1330 の二重採番が存在）」の注記は、解消済みである旨を追記して更新。

experiment / log / archive の一次資料は歴史的記録として不変（AGENTS.md）。`research/knowledge/generated/` と root `README.md` の生成領域は編集せず、次回 `uv run --locked python tools/knowledge/build.py` 実行時に再生成されるのを待つ（本統合時点で generated は K0894 までと既に旧い）。

## 制限・開示

- 検出は GitHub code search の path index（`K12 in:path` 99 file + `K13 in:path` 94 file）に基づく。K0001–K1199 は K11 走査で重複 0。search index の取りこぼし可能性は残るが、items の機械一覧（1000 件 cap 超え）を code search で補完した現状の最良の走査。
- 高速レーンの単一実行内で実施。並走（毎時）レーンとの競合に備え、push 直前に main の HEAD と `K14 in:path` を再確認した上で反映。
- 本変更は知識構造の統合作業であり、数学的な主張の追加・変更は一切ない。11×11 の verdict は不消費（UNKNOWN のまま）。

## 再現

1. `K12 in:path` / `K13 in:path` / `K11 in:path` で items の番号別 file 集計 → 重複 14 組。
2. 各 file の `list_commits?path=` 初回日時で保持側を決定。
3. 参照側の意味は code search の text_matches 文脈で全件照合。
4. sed による置換は新旧 diff の行数照合で全件検証（意図しない置換 0）。
