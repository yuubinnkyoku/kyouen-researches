# K1440 完了: regular secant chart の max_u(t) 閉形式 (T1/T2/C1)

- 日時: 2026-11-30 (UTC)
- 宣言: `research/log/2026-11-30-ag2q-maxu-closed-form-K1440-declaration.md`
  (commit ffe84fa9, HEAD pin 0e4b4a41, 事前登録表つき)
- kit: `research/experiments/ag2q-regular-secant-maxu-closed-form-20261130/`
  (commit b9f38437, 8 file)
- knowledge item: `research/knowledge/items/K1440-maxu-closed-form-regular-secant.md`
- K1439 item 更新: scope・残務 (regular secant 場合の閉鎖を反映)
- 方式: publish-then-execute・branch/PR なし・GitHub API 出版のみ

## fetch-back 検証

- kit 8 ファイルを commit pin b9f38437 の raw URL で取得し sha256 を
  MANIFEST.md 表・ローカル公式出力と照合: **8/8 byte-exact**
  (probe c5aab2d6…, verify 60e77067…, PROOF 13ba51be…, README b907e0ad…,
  MANIFEST 1f59cb14…, fresh_run 908fb05c…, probe json 6a694ca3…,
  verify json b2f5b330…)。

## 結果 (宣言との照合・偏差ゼロ)

- **T1 [PROVEN 全称]**: 還元 u(S) = q+2 − |T+T| (正規形パラメータ)。
  幾何 native の u との一致を q=4/8/16 の全非空部分集合
  15/255/65,535 で機械検査 (0 不一致)、q=32 は t ≤ 7 の最大 witness で検査。
- **T2 [PROVEN 全称]**: min|T+T| = 2^⌈log₂ t⌉ (Kneser 帰納法 + 構成)。
  h=2,3,4 全列挙・h=5 t ≤ 8 で全セル一致、構成は F₂^4/F₂^5 の全 t で達成。
- **C1 [PROVEN 全称]**: max_u(t) = q+2 − 2^⌈log₂ t⌉。
  q=4: 5,4,2,2 / q=8: 9,8,6,6,2,2,2,2 /
  q=16: 17,16,14,14,10,10,10,10,2…,2 / q=32 (t≤7): 33,32,30,30,26,26,26。
  系 C2 (u>2 ⟺ t ≤ q/2)・C3 (t₀ で max q/2+2, q=16 witness の 10 は最大値)。
- 外部バッテリ [EXHAUSTIVE]: external chart・monomial σ=8・Lunelli-Sce の
  max_u 表を取得。**LS secant は t=7,8 で 6 (regular は 10) — 閉形式は
  hyperoval 依存**という新規観測。external は q 依存のパターン相違
  (q=16 は min(q+1,2(t₀+1−t))、q=4/8 は不可) を記録 (K1439 観測と整合)。
- 較正: K1439 出版 probe (1a644a7d…) の 8 パート max_u 表を完全再現
  (verifier V7)。
- 独立 Python verifier (桁ごと多項式環 GF・別ジオメトリ実装・frozenset
  sumset): **36 checks ALL_OK / fail 0**。probe 2 走・verifier 2 走 byte 一致。
  fresh_run.sh FRESH-RUN OK (約 17 秒)。
- 開発バグ 2 件 (probe 正規形検査の normPoint 誤比較、verifier 比較リストの
  q4-external 重複登録) は宣言前に検出・修正済み、PROOF.md 開示の通り。
  いずれも公式出力には無影響 (修正後の全再実行で確定)。

## 残務の更新

- **K1439 残務 (a)「t ≤ t₀ での max_u(t) の一般式」は regular × secant
  chart 場合で閉鎖** (C1)。K1439 item の scope・残務を更新済み。
- 継続・新規: (a') external chart (hinf=0) の一般式 (q 依存性の理論化)、
  (a'') 非正則 hyperoval の secant chart 一般式 (LS は t=7,8 で 6)、
  (b) K1439 残務 (b) q ≥ 32 非正則 hyperoval witness 検証、
  (c) K1439 残務 (c) monomial 分類の一般 q 版、
  (d) T2 等号達成集合の分類、
  (e) max_u 表の (hyperoval, chart) 分類不変量としての利用。

## 11×11 関連

- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。
