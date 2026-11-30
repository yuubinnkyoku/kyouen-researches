# K1439 完了: 統一閾値 u(S)=hinf (T6) と構成的シャープネス (T7)

- 日時: 2026-11-29 (UTC)
- 宣言: `research/log/2026-11-29-ag2q-hinf-unified-threshold-K1439-declaration.md` (commit fe3d932a, HEAD pin 9d7b9b1a, 事前登録表つき)
- kit: `research/experiments/ag2q-hinf-unified-threshold-sharpness-20261129/`
  - part1 (probe_k1439.js): commit 098ef653
  - part2 (verify_k1439.py, PROOF.md, README.md, MANIFEST.md, fresh_run.sh, out/probe_k1439.json, out/fresh_probe_stdout.txt, out/fresh_verify.log): commit 84df915e
- knowledge item: `research/knowledge/items/K1439-unified-threshold-sharpness.md`
- 方式: publish-then-execute・branch/PR なし・実行順序の開示は宣言の通り

## fetch-back 検証

- 計 9 ファイル (part1 + part2) を commit pin (098ef653 / 84df915e) の
  raw URL で取得し sha256 を MANIFEST.md 表およびローカル公式出力と照合:
  **9/9 byte-exact** (probe b1b0113f…, verify f5a186ee…, PROOF 2edac249…,
  README 28a726aa…, MANIFEST dcd0831f…, fresh_run 89e4d361…,
  probe json 1a644a7d…, stdout 1c6b21eb…, verify log 0a7efad7…)。

## 結果 (宣言との照合・偏差ゼロ)

- **T6 [PROVEN 全称]**: u(S) = hinf は t ≥ (q+2−hinf)/2 + 1 で十分。
  hinf=2 では t ≥ q/2+1 (K1437 T2 を 1 改善)、hinf=0 では t ≥ q/2+2 (T2 を回収)。
- **T7 [PROVEN 構成]**: t₀ = (q+2−hinf)/2 で各 secant から 1 点選ぶ cap は
  u ≥ hinf+1。閾値は改善不能。K1438 T5 = T7 の hinf=0 側。
- 有限検証 [EXHAUSTIVE]: 8 パート (q=8 regular / q=16 regular・monomial σ=8・
  Lunelli-Sce × secant/external) で H∖ℓ∞ の全部分集合 1,312,234 個を完全列挙。
  T6 違反 0、t=t₀ 違反は宣言の事前登録表と完全一致
  (70 / 198 / 2790 / 8432 / 2790 / 8432 / 3462 / 8264)、witness 全パート成立。
- LS は非正則 (円錐最大交点 8 < 17・機械証明) で統計も regular と異なる
  独立確認。monomial σ=8 は regular と統計完全一致 (Frobenius³ 同値性と整合)。
- 独立 Python verifier (別アルゴリズム・別 GF 実装・円錐テスト独立実装):
  **89/89 ALL_OK**。probe 3 走・verifier 2 走 byte 一致。
  fresh_run.sh で約 55 秒全再現。
- 開発バグ 2 件は宣言・PROOF.md §開示の通り (monomial 形誤実装 → 12 候補機械
  検査で修正、T7 witness の非正規化 line key → u=q+1 不可能値で発覚し修正)。
  いずれも公式出力 (sweep histogram) には無影響。

## 残務の更新

- **K1438 残務 2「hinf=2 の場合の対応する最適性」は T6+T7 (hinf=2) で閉鎖**。
  K1438 item を更新済み。K1438 残務 1 (t ≤ t₀ での max u の一般式) は継続。
- 新規残務: (a) t ≤ t₀ での max_u(t) の一般式 (q=16 hinf=0 で
  max_u = min(q+1, 2(t₀+1−t)) が t≥3 で観測されるが q=8 t=4 でずれ、未主張)、
  (b) q ≥ 32 の非正則 hyperoval (Subiaco/Adelaide 等) に対する witness
  検証 (T6/T7 は全称証明なので不要だが数値的裏付けとして未実施)、
  (c) q=16 monomial 候補 24 個すべて円錐テスト regular という観察の一般 q 版
  (Glynn の monomial hyperoval 分類との関係)。

## 11×11 関連

- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。
