# 2026-11-29 宣言 — GF(p^e) 素数冪 q (25, 27, 32) の AG/PG(2,q) 完全cap・完全arc 境界

- lane: 高速レーン (fast lane)
- HEAD pin (宣言時点の main): a166d08798891a70afa68b9fb7905efb1fcc0923
- 予定 kit dir: research/experiments/ag2q-primepower-complete-cap-bounds-20261129/
- 予定 log: research/log/2026-11-29-ag2q-primepower-complete-cap-bounds-{declaration,completion}.md
- 予定 K 項目: K1414 (素数冪 q の AG/PG 完全cap・arc 境界; 補題の field-freeness)
- 競合確認: K1412/K1413 (素数 q) は本拡張と直交。並走レーンの q17/19 k=8
  exhaustion (宣言 6d8497ab)・K1415 (evenchar cone) とは範囲が重ならない。

## 事前登録する結果 (宣言前 scratch 実行済み・全開示)

範囲: **素数冪 q = 25, 27, 32 のみ** (GF(p^e) 実装)。11x11 盤は全時点 UNKNOWN。

1. **厳密な両側境界 (新規・確定値は開放)**:
   - AG(2,25): 9 ≤ min ≤ 12 / PG(2,25): 9 ≤ min ≤ 12
   - AG(2,27): 9 ≤ min ≤ 12 / PG(2,27): 9 ≤ min ≤ 12
   - AG(2,32): 10 ≤ min ≤ 14 / PG(2,32): 10 ≤ min ≤ 14
   - 下界は K1410 補題 A/B2/C、上界の PG 側下界は K1413 D4 の計数のみ
     (いずれも field-free、PROOF.md で証明)。AG(2,32)/PG(2,32) の上界 14 は
     K1410 の 15 を改善。AG/PG(2,27) の 12 は repo 新規。
2. **補題の field-freeness**: K1410 補題 A/B2/C と K1411/K1413 の D2/D4 は
   GF(q) 上の incidence 事実のみを使い、GF(p^e) にそのまま適用できる
   (PROOF.md §2–§3)。first-admissible-k 表: q=25,27 → 9, q=32 → 10。
3. **上界 witness 5 個** (C census と独立 Python verifier の両実装で
   cap+complete+方向被覆を検証済み・GATE-OK):
   - q25 k12: [28,106,120,160,197,271,287,386,415,478,584,623] (26/26 方向)
   - q27 k12: [129,187,190,227,240,282,295,309,449,463,489,615] (28/28 方向)
     — seed 26, restart 58 で発見。同セッションで k13 witness もあり (secondary)。
   - q27 k13 (secondary): [19,121,194,225,232,274,409,424,476,496,604,681,691]
   - q32 k14: [37,40,151,271,298,329,463,491,503,544,617,706,787,930] (33/33 方向)
     — seed 12, restart 135。最初に見つかった 14-cap は 31/33 方向だったが、
     継続走査で全方向被覆の 14-cap を取得し PG 側にも適用。
   - q32 k15 (secondary): [38,48,102,132,143,205,271,323,514,587,657,691,706,846,909]
4. **較正**: K1412 の素数 q=7/11/13 witness を完全再現。K1410 の AG(2,16)
   9-cap [0,1,16,17,36,40,70,133,138] が GF(16)=F2[t]/(t⁴+t+1) 自符号で
   cap+complete+全方向として再現 (encoding pinning)。
5. **ヒューリスティックな否定的探索 (非主張)**: 最終 binary による
   terminal-init SA: q25 k11 (seed 9/15 各 400×800k), q27 k11 (seed 11 200×800k,
   seed 13 400×800k), q32 k12 (150×800k), q32 k13 (150+200×800k) すべて NOTFOUND。
   存在否定ではない。中間ドラフトの「q27 k12 / q32 k14 NOTFOUND」は誤りで、
   継続走査が 12-cap (r=186) と 14-cap (r=18) を発見して反証済み (PROOF.md §4)。

## 事前登録する sha256 (主な kit 出力)

- out/results.json: 422e55c0eceef7ad73b5a48ddee4c896a5cbb9099dd0f8aa49ba33a38232c509
- out/verify_witnesses.json: 476a6669164e75078acc6d088c5a3ba7b1ba1fbcc5ec92e4f9484c010aed84ca
- out/lemma_bounds.json: b2796fd82e4deb06df12f0ef523407fbca171c08283abb014e5101a2cb794add
- MANIFEST-sha256.txt 自己 sha: a7ca46c7971311799145ce496812be8092d28e9ee40594ad4a12b965f1cf264b
  (64 エントリ + 自己。ホスト依存 binary gfcap* は対象外)
- SA 決定論: final_q27_k12.log (60 restart, witness r=58) と final_q32_k14.log
  (136 restart, witness r=135) は再実行で byte 一致を確認済み。
  fresh_run.sh 全体の fresh 再実行は kit push 後に行い completion log に記録する。

## 開示

- 本レーンの全実行は宣言前に scratch で行った (publish-then-execute の
  「宣言前 scratch 開示」形式)。宣言以降の再実行は kit の fresh_run.sh で行う。
- 実装中に検出・修正した 4 バグ (GF 加減算の mod-q 誤り、y=mx−b 誤り、
  SA UNATT 初期化 0、terminal-subset 二重計数) は PROOF.md と results.json
  に開示済み。CNT-drift audit (AUDIT-OK 全 run) も参照。
- ヒューリスティック探索は存在否定として扱わない。上界は witness、
  下界は補題のみに由来する。
- 11x11 盤・全局面は UNKNOWN のまま (verdict 不消費・bookkeeping のみ)。
