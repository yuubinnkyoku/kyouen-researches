# 2d colfull8 mirror-slope 1555z — 第三者検証キット 1730z（1400z長期レーン）

2026-12-12 1730z（1400z長期レーン・compaction後継続）。1555zレーンの出版キット
`2d-colfull8-mirror-slope-1555z-20261212`（colfull8 mirror-slope pruning・現K2211・
旧K2208は2026-12-12T17:07Zに1705zレーンがK2211へ再採番）を第三者検証した。
検証は2コンテナで実施（~17:12Z のコンテナリセットを挟む。リセット前後に同じ
battery を再実行し、両方 BATTERY_OK）。

## 判定: 全軸 PASS・0 BAD（XCHECK_C8_OK）

## 検証軸と結果

- **X1 輸送ピン（2コンテナ）**: 親キット22ファイルの sha256 が MANIFEST-sha256
  と全て一致（リセット前 17:0xZ とリセット後再取得 17:1xZ の両方で 22/22 OK）。
- **X2 battery 再実行（2コンテナ）**: 出版 `scripts/battery.sh` を出版
  scripts（sha256一致）でそのまま再実行 → **BATTERY_OK・13/13 MATCH**
  （差分6面×2モードの colfull8==colfull6 全フィールド一致 + (7,12)@21 sym
  482,487n 出版値一致）。transcript: `output/xcheck_battery_rerun.txt`。
- **X2b 出版出力との比較**: 当方 colfull8 battery 出力12面が親キットの
  `d_*.json` と ms 以外全フィールド完全一致（`scripts/cmp_battery.py`）。
  当コンテナは出版コンテナ（(7,10)@17 colprof5 とCPU分割）より
  (5,11)@15 noflip で 5,112ms → 1,651ms（~3.1x）高速。
- **X3 コードレビュー（colfull6.js vs colfull8.js 全差分）**:
  - 発火位置同一性: F-mask（Case A・候補が第2単点）と slope collision
    （Case B・候補がペア完成点）はともに禁止4点組の最後の点が置かれた瞬間に
    発火し、colfull6 トリガーと同一の DFS 位置。三つ組内のチェック順
    （F→pairCollision→okPoint）は受理/棄却判定には影響しない（各位置の
    論理積が同一）。
  - F のスナップショット/復元は三つ組候補単位で完全（addSingleF(p) の
    巻き戻し込み。q/r 失敗時・再帰後に F.set(sv)）。
  - Case A/B の網羅: pair→single 順（addSingleF）と single→pair 順
    （activatePairs）の両方向の F 寄与追加を確認。c3 は常に x+1..a-1 で
    「最後に置かれる単点の列 > ペア列・他単点列」と整合。
  - 同列2単点の slope 衝突はスキップ（[2,2] は補題Sの和衝突で先行棄却）・
    [3,1] は存在しない（縦線は他列の点を含まない）——いずれも colfull6 と
    同一の議論で正しい。
  - **seed モードは非バグと実証**: 三つ組シャッフルは配列順序のみで
    三つ組内部の昇順 (i<j<k) は保存されるため pairIdx は常に定義。
    実測 (5,10)@15 noflip seed=777 で fRej=303,952・pRej=43,705 が
    seed=0 出版値と完全一致（`output/seed_mode_check.txt`）。
- **X4 K2170 変換の独立数学検証（第3実装・エンジンコード非共有）**:
  生の4×4行列式（x²+y², x, y, 1 を第4行の3×3小行列式展開・整数厳密）による
  共円判定と、README 変換式による共線判定の同値性を、(3,6)・(5,10)・(7,13)
  の**全 [2,1,1] 四点組 3,041,460 個**（3,240 + 270,000 + 2,768,220）で
  検査 → **不一致 0**（`scripts/indep_k2170.py`・`output/indep_k2170.txt`）。
- **X4b エンジン事前計算の直接照合**: colfull8.js に1行（precompute 直後に
  globalThis への stash・探索部は未到達の deadline 1ms で TIMEOUT）を挿入した
  probe（sha256 0e3097dda494a46b…・挿入位置は `const triples = [];` の直前・
  precompute コードは不改変）で forbid/slopeN/slopeD を抽出し、(7,13) の
  **212,940 forbid エントリと 212,940 個の既約 slope 分数**を独立計算
  （Python Fraction）と全数照合 → **bad_mask=0・bad_slope=0**
  （`scripts/probe_mask_check.js`・`scripts/cross_check_mask.py`・
  `output/mask_cross_check.txt`）。マスクダンプ（各~4MB・非出版）:
  indep_forbid_7x13.txt sha256 b3cfd7fb87acaaf5…・
  engine_mask_7x13.txt sha256 4e9b66d90e1ccff8…。
- **X5 (7,13)@21 sym 本番再実行**: colfull8 をフルCPU（バックグラウンド単独・
  137,025ms）で再実行 → **UNSAT・nodes 2,354,704・sumPruned 602,807,064・
  symPruned 140・checks 13,147,567,051・forbidOrs 1,001,821,548・
  fRej 48,402,375・pRej 5,409,145・slopeChecks 158,478,085・quads内訳
  (kept 8,481/drop4 5,005/drop22 6,888/drop211 17,317)** —— 出版
  `v8s_7x13_21.json` と ms 以外の全27フィールド完全一致
  （`output/x5_7x13_21_sym.json`・`output/x5_7x13_compare.txt`）。
  ms 137,025 vs 出版 291,212（出版側はCPU分割条件・参考値）。

## 所見（非阻害・記録）

1. slope 衝突キー `slopeN*64 + slopeD` の単射性は slopeD ≤ a−1 ≤ 63、すなわち
   **a ≤ 64 で保証**。出版使用範囲（a ≤ 7）では問題なし。将来 a > 64 の盤面で
   colfull8 を使う場合はキー幅の拡張が必要（b ≤ 31 は README 既述の通り）。
2. colfull8 の補助カウンタ（fRej/pRej/forbidOrs/slopeChecks）は colfull6 に
   対応する概念がなく、battery は nodes/sumPruned/symPruned/status/witness
   の一致を検証する（README の設計どおり・今回 X5 で全フィールド一致も確認）。

## 再現手順

```sh
# 親キットを取得し sha256 照合（X1）
sha256sum -c MANIFEST-sha256
sh scripts/battery.sh                       # X2: BATTERY_OK 期待
python3 scripts/cmp_battery.py              # X2b: 出版 d_*.json との比較
python3 scripts/indep_k2170.py               # X4: INDEP_K2170_ALL_OK 期待
# X4b: colfull8.js の「const triples = [];」直前に
#   globalThis.__c8probe = { forbid, slopeN, slopeD, P, pairIdx, n, a, b };
# を挿入した probe で node scripts/probe_mask_check.js → engine_mask_7x13.txt
# indep_k2170.py のダンプ(indep_forbid_7x13.txt)と
#   python3 scripts/cross_check_mask.py <indep> <engine>  # MASK_CROSS_OK 期待
node scripts/colfull8.js 7 13 900 out.json sym  # X5: 2,354,704n UNSAT 期待
```

## エピステミック状態

- tree-preserving（探索木の colfull6 との完全一致）は同一コンテナ battery
  13/13（2コンテナ）＋出版出力12面一致＋(7,13) 全再実行＋コードレビューの
  4重確認。設計上の発火位置同一性は紙議論（全称機械証明ではない）。
- K2211 の verdict 値は colfull6 出版 run と同一（本検証は速度改善実装の
  健全性確認であって新規 verdict の証拠ではない）。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・慣例開示）。
  パソコン到達不可（scheduled task 実行）。
