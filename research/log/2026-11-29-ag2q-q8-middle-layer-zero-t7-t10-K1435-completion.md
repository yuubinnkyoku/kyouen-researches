# K1435 完了: AG(2,8) t=7..10 中間層ゼロ census (2026-11-29)

- 宣言: `research/log/2026-11-29-ag2q-q8-middle-layer-zero-t7-t10-K1435-declaration.md` (commit `031bf0d5`、HEAD pin `1792f057`)
- kit: `research/experiments/ag2q-evenchar-q8-middle-layer-zero-t7-t10-20261129/` (commit `3b55367e`、fetch-back 12/12 byte-exact)
- 実行: publish-then-execute 完了・宣言偏差ゼロ (事前登録表の全セルがそのまま確定)。

## 確定した主結果

1. **T1 [EXHAUSTIVE q=8 + 計数証明]**: AG(2,8) のサイズ t∈{7,8,9,10} の cap はすべて
   ただ一つの hyperoval のアフィン部分に含まれる (中間層ゼロ)。
   全数 1,666,560 / 584,640 / 125,440 / 12,544 が K1434 出版 hyperoval class 計数
   (アフィン8点 20,160・アフィン10点 12,544) からの二項予測
   20,160·C(8,t)+12,544·C(10,t) と厳密一致。包含一意性は |H₁∩H₂|≤6<7 (Bézout)。
   conic(t)+NC_t^hyp(t) とも一致 (t=7..9)。**K1429 resume (a)「中間層ゼロの一般偶数q化」
   の q=8 側を t=6 (K1429) から t=10 まで拡張確定**。K1434 限界欄「AG(2,8) の全 t-cap
   総数 (t≥7) は未列挙」は閉鎖。
2. **T2 [EXHAUSTIVE]**: hyperoval 包含 t-set (6≤t≤10) の u は全数で u(S)=|H∩ℓ∞|∈{0,2}。
   u2 = C(8,t)×20,160・u0 = C(10,t)×12,544 (+t=6 の完全 6-arc 959,616)。
   t≥6 で u=1・u≥3 は全数ゼロ・サイズ 7 の完全 cap は存在しない。
   t=8 で完全⟺u=2 (K1423 T3/K1421 系E の全数再確認)。
3. **census [EXHAUSTIVE]**: サイズ別全数 1..10 = 64 / 2,016 / 37,632 / 404,544 / 2,145,024 /
   4,158,336 / 1,666,560 / 584,640 / 125,440 / 12,544 (総 9,136,800 = K1423 出版値)。
   サイズ 3..7 の階とサイズ 5 の u-hist {0:338,688, 1:677,376, 2:1,128,960}
   (u=1 の初出現階) は新規データ。

## 検証

- impl A (Node, 2×32bit mask 増分 DFS・9,136,801 node・0.7s) と impl C (Python 完全独立:
  共線判定で線構築・単一 int mask・葉で u/完全性を非増分再計算・19s) が全
  totals/joint/node 数で完全一致。
- verify_k1435.py **65 checks ALL=PASS** (V1 実装間一致・V2 事前登録表・V3 出版値較正
  (K1423 総数/完全分布・K1429 t=6・K1423 size8/9)・V4 サイズ 1..4 組合せ恒等式 (DFS 非依存)・
  V5 中間層ゼロ (K1434 出版 census を sha256 pin fetch から導出)・V6 u=|H∩ℓ∞| 全セル二項恒等式)。
- 決定性: 各 impl 2走 byte-identical。fresh_run.sh FRESH-RUN OK (~25s)。
- 開発バグ 2件は宣言どおり事前開示 (到達性枝刈りによるサイズ 3..8 計数破壊・
  完全性判定の `0xffffffff` 恒偽比較)。いずれも宣言前に修正済み。

## レジューム (次回実行時に最新main再取得・hourly並走注意)

高速レーン次候補:
- (a) T1/T2 の一般偶数q化の証明狙い (q=8 全数は強い支持。q=4 は t=6 で既に分解済み
  (K1429/K1434)・q=16 は不正則 hyperoval で別枠。q=16 の「regular part に対する
  同型の対応」は K1434 addendum の q=16 census lane と接続可能)。
- (b) サイズ 5 の u=1 層 677,376 の構造 (u=1 は t≤5 にしか現れない・hyperoval class
  構造との直交は未説明)。
- (c) K1432 resume (d) NC_t(q) t≠6 奇数qレーン・K1430 二分法の奇数q中間など在庫どおり。

標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果も有限幾何 bookkeeping のみ)。
