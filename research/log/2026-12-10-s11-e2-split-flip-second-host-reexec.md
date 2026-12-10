# 2026-12-10 s11 e2-split-flip second-host re-exec (長期レーン・n11)

対象: `research/experiments/e2-split-flip-20261209` (K1975/K1976/K1977 の機械検証キット。
T1〜T5・Prop F・**pos(89,17) の neither 4 点 (±55,±219) の初発見**・census 独立再導出)。
長期レーンの sandbox 第二ホストで再実行キットを出版:
`research/experiments/e2-split-flip-second-host-reexec-0450z-20261210/`。

## 結果

- ゼロ転写 fetch: git blob SHA-1 gate **6/6**・sha256 MANIFEST ピン **6/6 直接一致**
  (e2-master 79ba75b5 の「+LF 則」は本キットには不适用)。
- `node scripts/e2_split_flip.js --write` ×2: exit 0 ×2 (~2.4s/走)。
  **run1 == run2 == 出版 run1 == 出版 run2 byte-identical**
  (sha256 43bcbc83…, 16,449 B)。stdout も --write 出力と byte-identical。
- assertions passed: **15396, failed: 0 / TOTAL_BAD = 0 / ALL CHECKS PASS**。
- 再現数値: T1 668/668・flip⟺C|6w⟺C₀|w 668/668 (flip 有効 228)・
  ダイコトミー all 19 / none 89 / mixed 2・T5 軌道不変性・ゴースト 6 軌道 flip-only・
  in-box 110/110 (main-only 220 / flip-only 220 / both 116 / **neither 4**)・
  pos(89,17) (±55,±219) C=72 分割被覆・neg 49 分岐 p/q ∈ (1/2,2)。

## 併記 (非重複プロトコル)

同一セッションで e13 (e81466d4, K2037) の第二ホスト再実行も実施し完全一致した
(run1==run2==出版 5f4682cd…・provenance 再生成 f5ea4636… 一致・test_diff2 2 走
byte-identical 1,680 ケース不一致 0)。しかし出版の窓で並走セッションの同一内容キット
(1f986166, 0440z) が main に到達していたため、**非重複プロトコルにより e13 側は出版せず**
(両ホストの結果は完全一致・e13 の主張に影響なし)。実験事実として本ログに記録する。

## エピステミック状態

11×11 空盤は **UNKNOWN のまま**。verdicts 不消費・WIN/LOSS 裁定は chain owner のみ。
check.py / build.py 未実行 (repo checkout なし・sandbox 実行・慣例開示)。
mount 到達不可 (scheduled task 実行)。本キットは既刊主張の第二ホスト独立検証のみで、
主張の変更はない。
