# e2-split-flip second-host re-exec (0450z)

date: 2026-12-10
lane: 長期レーン (n11, sandbox second host)
status: 完了 (2 回実行・byte-identical, TOTAL_BAD=0)

## 対象キット

`research/experiments/e2-split-flip-20261209` (K1975/K1976/K1977 の機械検証キット:
E2 分岐の s± 因数分解定理族 T1〜T5・neither-side 分類・flip 特徴付け Prop F・
**pos(89,17) の neither 4 点 (±55,±219) の初発見**・census 独立再導出)。

## 結果

別ホスト (sandbox・repo checkout なし) でゼロ転写 fetch → ピン検証 → 2 回実行:

- **run1 == run2 == 出版 run1 == 出版 run2 byte-identical**
  (sha256 `43bcbc8330453c95ec97ae72c2c5f157f0c55079111ea701f8bd56b4d6e8b1ba`,
  16,449 B, exit 0 ×2, ~2.4s/走, stdout == --write 出力)。
- **assertions passed: 15396, failed: 0 / TOTAL_BAD = 0 / ALL CHECKS PASS**。
- 主要数値すべて再現: T1 精確恒等式 668/668・flip⟺C|6w⟺C₀|w 668/668
  (flip 有効 228)・ダイコトミー all 19 / none 89 / mixed 2
  (neg(5,4) 36/76, pos(37,1) 8/12)・T5 neither 軌道定数 (±6 歩・対角合同厳密)・
  in-box 総計 main-only 220 / flip-only 220 / both 116 / **NEITHER 4**
  (pos(89,17) (±55,±219), C=72=2³·3² の分割被覆)。

## 手順 (session-log.md 参照)

1. キット 6 ファイル (スクリプト 1・入力 3・出版 run1/run2) を GitHub コネクタ経由で
   ゼロ転写 fetch (tool-result JSON から byte-exact 抽出)。
   **git blob SHA-1 gate 6/6・sha256 MANIFEST ピン 6/6 直接一致**
   (e2-master 79ba75b5 キットの「+LF 則」は本キットには適用しない)。
2. `node scripts/e2_split_flip.js --write runN.log` ×2 → 出版 blob と byte-identical。
3. 決定論は構造的 (Date/乱数なし・MR 底固定・探索順固定・BigInt のみ)。

## 開示

- 本キットは sandbox 実行のため check.py / build.py は未実行 (repo checkout なし・慣例開示)。
- mount 到達不可 (scheduled task 実行)。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
- 11×11 空盤は **UNKNOWN のまま**。本キットは既刊主張の第二ホスト独立検証のみで、
  主張の変更はない。
- 同一セッションで e13 キットの第二ホスト再実行も実施したが、出版の窓で並走セッションの
  同一内容キット (1f986166, 0440z) を検知したため非重複プロトコルにより出版せず
  (両ホストの結果は完全一致・実験事実として knowledge に記録)。

## ファイル

- `scripts/` — 元キットのピン済みコピー 4 件 (sha256 は元キット MANIFEST と同一)。
- `output/run1.log`, `output/run2.log` — 本ホストの再実行出力。
- `session-log.md` — 詳細プロトコル・fetch-back 記録。
