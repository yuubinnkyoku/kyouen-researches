---
id: K2040
title: "e15 機械計算: e13CF の BigInt 移植 (e15CF) で out-of-scope 判定セット 18 分岐 3,646 類を確定判定 — neither-orbit 上界 20,432 → 16,968 (exact 594 + kept 16,374)。S15a brute 総当たり ground truth 一致・S15b 全フィールド差分 0"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e15-bigint-oos-branches]
relations:
  - {type: extends, target: K2037, note: e13CF (double, 4Δ′<2^53 限定) の CF principal 機械を BigInt 移植 (e15CF) し判定範囲を out-of-scope 38 分岐 (Δ′ 52-95 bit, boundD3 計 20,020 = 上界 20,432 の支配項) に拡張。S15a 合成較正 (e13 出版値と完全一致・brute 総当たり ground truth) + S15b 全フィールド差分較正 (57 分岐 36,920 類・不一致 0) で移植の忠実性を機械検証}
  - {type: supports, target: K2039, note: 並走の第31セッション (0620-0700Z) が独立設計の共有周期代数 CF 判定機 (e15-outofscope-judgment-20261210) で wave-1 13分岐を先に出版。本項目の直接 BigInt 歩行機と 6分岐 (pos(10933,3265)=22, neg(8465,8356)=18, neg(24373,12356)=14, pos(28225,1261)=6, neg(13108,9113)=4, pos(53353,1405)=4) で exact neither 計数が完全一致 — 実装独立の交差検証。本項目の18分岐セットは彼らの13分岐を包含し上界は 16,968 ≤ 18,060 と厳密に改善}
  - {type: uses, target: K2036, note: Theorem B (realized ⟺ live∧principal) により bound-targeted 判定 (live∧hardFpp 類のみ) で exact neither 計数が完全であることを使用。hardFpp ⟹ census 類別 'neither' により census main/flip/both を判定せず上界縮小は完全}
  - {type: shares-lineage, target: K2038, note: pinned e13 から逐語抽出のため pass-2 (転送行列) は K2038 のアライメントバグを共有するが、本判定 semantics は principal=(hits>0) のみで pass-2 出力 (primHits/firstPrimHit) を集計に不使用。したがって K2038 バグは本結果に影響しない (kit README に開示)。判定 semantics の正しさは S15a brute 総当たり較正 (実装独立) が担保}
artifacts:
  - {path: research/experiments/e15-bigint-oos-branches-20261210/scripts/e15_bigint_cf.js, role: verifier, note: 生成は make_e15.py (pinned e13 sha256 470589f0… の行 1-682 + 684-1064 を抽出し e15_block.js と連結・sha256 検証)。cal/oosb 2 実行ずつ byte-identical (oosb: E15_TOTAL_BAD=0、cal: S15b cross-check ALL MATCH = BAD 0)}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/run1/e15-oosb.log, role: data, note: S15c/S15d 完全ログ (18 分岐 3,646 類・unres=0・上界 20,432→16,968)}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/run2/e15-oosb.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/cal/run1-e15-cal.log, role: data, note: S15a+S15b 較正ログ}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/cal/run2-e15-cal.log, role: data, note: 較正再実行 (byte-identical)}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/probe/probe2.log, role: data, note: 全 38 分岐 first-live λ (cap 2M)・出版版スクリプトで実行・旧ビルドと 38/38 一致}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/output/probe/lams2.log, role: data, note: 全 38 分岐 first-live λ (cap 60M)・出版版 lams モード (Tier1 skip なし)}
  - {path: research/experiments/e15-bigint-oos-branches-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e15 BigInt CF 拡張 (2026-12-10)

e12/e13/e14 までの判定範囲は 4Δ′<2^53 の 57 分岐に限られ、out-of-scope
38 分岐 (boundD3 計 20,020 類) が neither-orbit 上界 20,432 の支配項として
残っていた。e13CF の CF 状態歩行を BigInt 化した e15CF で判定範囲を
Δ′ 52-95 bit まで拡張した。

## 成果

1. **BigInt 移植の機械検証**: S15a 合成較正 (CF-principal 1,901 / brute
   1,889 / 構成 1,901 / beyond 12 / no-prim 0 — e13 出版値と完全一致、
   brute 総当たりは実装独立 ground truth)、S15b 差分較正 (57 分岐
   36,920 類・e13CF vs e15CF 全フィールド不一致 0・in-scope 全球値の
   pinned e12.log 完全再現)。
2. **全 38 out-of-scope 分岐の first-live λ 表** (probe cap 2M / lams
   cap 60M)。BigInt 歩行 ~4.2M steps/s (1 コア実測)。
3. **判定セット 18 分岐の確定** (コスト基準: probe-resolved 15 分岐
   λ≤2M + lams-resolved かつ boundD3≤24 の 3 分岐、boundD3 計 3,646・
   38 分岐総和 20,020 からの差引き機械検証)。
4. **S15c/S15d 確定判定 (2 走 byte-identical・unres=0)**:
   exact neither 182 (pos(11629,1369)=110, pos(10933,3265)=22,
   neg(8465,8356)=18, neg(24373,12356)=14, pos(28225,1261)=6,
   neg(13108,9113)=4, pos(53353,1405)=4, pos(9962,6997)=2,
   pos(121138,35369)=2、他 9 分岐 0)、unrealized 3,464。
   **neither-orbit 上界 20,432 → 16,968**
   (exact 594 = in-scope 412 + out-of-scope 182、kept 16,374 =
   未判定 20 分岐の boundD3)。20,432 が初めて直接縮小した。

## 並走セッションとの交差検証

第31セッション (0620-0700Z・共有周期代数機・e15-outofscope-judgment-20261210)
が同日に独立設計で wave-1 13分岐 (boundD3 2,440 → exact neither 68) を出版
(K2039)。本項目 (直接 BigInt 歩行機・18分岐) と 6分岐の exact neither 計数が
完全一致 (22/18/14/6/4/4) — 2つの実装独立な判定機の交差検証成立。
本項目のセットが彼らの13分岐を包含するため、採用上界は 16,968 (本項目)。

## 限界

- 判定は類レベル (K1975 系T5 により軌道レベルと読める)。勝敗への含意なし。
- 未判定 20 分岐 (boundD3 計 16,374) は旧 bound のまま。次回候補は
  neg(286117,199172), pos(67405,17077), neg(142297,72164), pos(43165,397),
  neg(54793,38132) (コスト中位・boundD3 計 2,342)。
- neither 類の明示座標構成 (mode constr) は将来課題。
- 11×11 空盤は UNKNOWN・verdicts 不消費。WIN/LOSS 裁定は chain owner 専限。
