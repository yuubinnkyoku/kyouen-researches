# 2026-11-29 宣言 — GF(p^e) 素数冪 q = 49, 64, 81 の AG/PG(2,q) 完全cap・完全arc 境界

- lane: 高速レーン (fast lane)
- HEAD pin (宣言時点の main): d7e36ac897924862e3faf3299783e550f38a2efc
- 予定 kit dir: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/
- 予定 log: research/log/2026-11-29-ag2q-primepower-cap-bounds-q49-64-81-{declaration,completion}.md
- 予定 K 項目: K1416 (統合時に main の採番と衝突した場合は再採番。K1415 は並走
  (evenchar cone 系) が作業仮番号として使用中のため本項目は K1416 を使用。
  宣言時点で main items の最大番号は K1414 であることを git tree API で確認済み)
- 競合確認: K1410–K1414 (q ≤ 32 の完全cap/arc) と直交。repo に q ≥ 49 の
  完全cap/arc 境界の既存成果はない。n11 長期レーン (k11 採用系) とは無関係。

## 事前登録する結果 (宣言前 scratch 実行済み・全開示)

範囲: **素数冪 q = 49, 64, 81 のみ** (GF(7²), GF(2⁶), GF(3⁴))。11x11 盤は全時点 UNKNOWN。

1. **厳密な両側境界 (新規・確定値は開放)**:
   - AG(2,49): 12 ≤ min ≤ 19 / PG(2,49): 12 ≤ min ≤ 19
   - AG(2,64): 13 ≤ min ≤ 23 / PG(2,64): 13 ≤ min ≤ 23
   - AG(2,81): 15 ≤ min ≤ 27 / PG(2,81): 15 ≤ min ≤ 27
   - 下界は K1410 補題 A/B2/C (field-free、K1414 PROOF §2 監査をそのまま適用)。
     first-admissible-k: q=49→12, q=64→13, q=81→15 (k=11/12/14 は補題C排除)。
   - 上界は greedy 終端 witness (終端は構成上完全cap)。PG 側は K1413 D2/D4
     (field-free) で同一の境界。
2. **上界 witness 3 個** (C census と独立 Python verifier の両実装で
   cap+complete+全方向被覆を検証・GATE-OK):
   - q49 k19: [0,46,113,144,208,324,514,532,640,1077,1448,1463,1473,1743,1780,1962,2138,2151,2335] (50/50 方向, sec=171 tan=608 ext=1671)
   - q64 k23: [1,27,78,84,528,581,725,755,1164,1312,1323,1405,1419,1638,2075,2137,2196,2241,2680,2693,2768,3127,3159] (65/65 方向, sec=253 tan=989 ext=2918)
   - q81 k27: [6,23,117,384,490,801,1526,1667,1672,2168,2583,2840,3200,3220,3615,3723,4044,4340,4370,4477,4657,4845,5001,5889,6034,6213,6466] (82/82 方向, sec=351 tan=1512 ext=4779)
3. **体の構成**: GF(49)=F7[t]/(t²+1) (`1,0,1`), GF(64)=F2[t]/(t⁶+t+1)
   (`1,1,0,0,0,0,1`), GF(81)=F3[t]/(t⁴+t+2) (`2,1,0,0,1`)。既約性は毎実行の
   gfcap selftest (全積表の結合・分配・可換律 + 全非零元の逆元) で機械証明。
4. **較正**: K1414 出版 witness (q25 k12・q27 k12・q32 k14) を同一 binary で
   完全再現 (out/calibration.log・3/3 RESULT cap=yes complete=yes all_dirs=yes,
   sec/tan/ext すべて出版値と一致)。p=3 (→q81)・p=2 (→q64) 経路の encoding pinning。
5. **ヒューリスティックな否定的探索 (非主張)**: SA (terminal-subset init,
   t0∈{2,3,8,16}, 最大 400×800k・seed 1–5 / random init t0=16, 40×4M・seed 6) で
   q49 k≤18, q64 k≤22, q81 k≤26 すべて NOTFOUND。greedy 400 restart (seed 2) の
   終端最小も 19/23/27 で不変。q25–32 では「greedy 最小 −1」に SA が到達したのと
   対照的。存在否定ではない (K1414 §4 の早まった NOTFOUND 教訓を踏まえ、
   seed・パラメータまで明記して記録)。

## 事前登録する sha256 (主な kit 出力)

- out/results.json: d027fa89b933ed1997f600733900074c51a7b7ed9fd5002837083cd7a1afb597
- out/verify_witnesses.json: c3ce0d3d932f96fb0689787cacae735b81290eab8ca03e97ad1df078a9e105f8
- out/lemma_bounds.json: d069da57b07d8df3317223fa8facc6bbf43feec7b71f9cf806e880859dd5a849
- out/calibration.log: 15b31c4af3e1fed56e18ea777f153af4103e494f797c7f4e34a0b3a17cb1f9f3
- MANIFEST-sha256.txt 自己 sha: (kit 確定時に再生成・完了logに記録)
- SA 決定論: 全 greedy/SA 実行は seeded。fresh_run.sh を宣言後に 2 回連続実行し
  byte 一致 (GREEDY-BYTE-IDENTICAL, FRESH-DOUBLE-RUN-BYTE-IDENTICAL 確認済み)。

## 開示

- 本レーンの全実行は宣言前に scratch で行った (publish-then-execute の
  「宣言前 scratch 開示」形式)。宣言以降の再実行は kit の fresh_run.sh で行う。
- scripts/ の 3 ファイル (gfcap.c, gf_verify.py, lemma_bounds_fieldfree.py) は
  K1414 出版 kit からの verbatim copy (改変なし・q 引数のみ新規)。
  新規コードは make_outputs_ext.py と fresh_run.sh のみ。
- ヒューリスティック探索は存在否定として扱わない。上界は witness、下界は補題のみ。
- 11x11 盤・全局面は UNKNOWN のまま (verdict 不消費・bookkeeping のみ)。
