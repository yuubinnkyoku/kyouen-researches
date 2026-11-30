# K1441 完了: external chart の max_u(t) — 平行四辺形構造 (L1) と予想群 (B/B′/D)

- 日時: 2026-11-30 (UTC)
- 宣言: `research/log/2026-11-30-ag2q-external-maxu-K1441-declaration.md`
  (commit a911d7fd, HEAD pin a7451bf3, 事前登録表・事前実行の開示つき)
- kit: `research/experiments/ag2q-external-chart-maxu-conjecture-20261130/`
  (commit 3949602c, 8 file)
- knowledge item: `research/knowledge/items/K1441-external-chart-maxu.md`
- K1440 item 更新: scope・残務 (external chart 進捗の反映)
- 方式: publish-then-execute・branch/PR なし・GitHub API 出版のみ

## fetch-back 検証

- kit 8 ファイルを commit pin 3949602c の raw URL で取得し sha256 を
  MANIFEST.md 表・ローカル公式出力と照合: **8/8 byte-exact**
  (probe 754d0599…, verify d4d3cd9e…, PROOF.md, README, MANIFEST,
  fresh_run.sh, probe json 5d089b03…, verify json d7c79370…)。

## 結果 (宣言の事前登録表と照合・偏差ゼロ)

- **L1 [PROVEN 全称]**: |S|=4 で決定方向数 3 ⟺ チャート平行四辺形。
  証明: 同方向ペアは点を共有できず、方向分割は K₄ の辺の 1-因子分解。
  K₄ の完全マッチングは {ab|cd, ac|bd, ad|bc} の一意分解。
  これより max_u(4) = q−2。全 6 パート・全 4 部分集合で機械検証
  (不一致 0)。
- **予想 B [CONJECTURED]**: 平行四辺形を含まない regular external で
  max_u(t) = max(0, min(q+1, q+4−2t)) (min 決定方向数 = 2t−3)。
  q=4 (全 2⁶ sweep)・q=16 regular (全 2¹⁸)・q=16 monomial σ=8 (全 2¹⁸)
  で全セル一致 [EXHAUSTIVE]。
- **予想 B′**: 平行四辺形を含む構成の t=4 値は q−2
  (q=8: 3 個・6、q=32: 11 個・30、LS q=16: 8 個・14)。
  q=8・LS は t ≥ 5 で 2t−3 則に復帰。
- **予想 D [CONJECTURED]**: regular external の平行四辺形存在 ⟺
  h = log₂q が奇数 (h=1,3,5: あり / h=2,4: なし)。
- **q=32 追加逸脱 [EXHAUSTIVE t ≤ 8]**: min 決定方向数 =
  0,1,3,3,7,9,9,11 (t=1..8)。t=7,8 は 2t−3 則 (11,13) より小さい —
  則は regular でも普遍でない (新規観測)。
- **LS の external line は複数軌道**: 独立検証器が別 external line を
  選んだとき平行四辺形数 8 → 14、max_u 表も変化。regular は不変。
- external max_u 表 (公式): q=4: 5,4,2,0,0,0 / q=8: 9,8,6,6,2,0… /
  q=16 regular・monomial8: 17,16,14,12,10,8,6,4,2,0… /
  LS: 17,16,14,14,10,8,6,4,2,0… / q=32 (t≤8): 33,32,30,30,26,24,24,22。
- 独立 Python verifier (桁ごと多項式環 GF・別ジオメトリ・probe チャート
  固定): **16 checks ALL_OK / fail 0**。q=32 t ≤ 6 全列挙 + t=7,8
  witness 再検証 (開示済み)。probe 2 走・verifier 2 走 byte 一致。
  fresh_run.sh FRESH-RUN OK (probe 約 3 秒 + verifier 約 8 秒)。
- 較正: K1440 出版 external 表 5 パートの完全再現 (verifier 較正)。
- 開発バグ 2 件を開示・修正済み: (1) probe 初版が n=34>32 で bitmask
  32 ビットラップ → index 配列 + 2 語 bitset に修正、(2) verifier の
  自前 external line 探索が LS で別軌道を選び W1 FAIL → probe の
  chartLine 出力・固定に修正 (これが LS 軌道観察につながった)。
  いずれも修正後の全再実行で確定しており公式出力は最終版のみ。

## 残務の更新

- **K1440 残務 (a′)「external chart の一般式」は一部前進**:
  平行四辺形構造 (L1) で t=4 を特徴づけ、2t−3 則 (B) と h 奇偶 (D) を
  予想化。K1440 item の scope・残務を更新済み。
- 継続・新規: 予想 B の一般証明、予想 D の証明、q=32 t=7,8 追加
  詰め込み構造の解明と t ≥ 9 延長、LS 第 2 軌道の全表、
  external line 軌道の一般分類、K1439 残務 (b) q ≥ 32 非正則
  hyperoval witness 検証・(c) monomial 分類の一般 q 版。

## 11×11 関連

- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。
