# K1441 宣言: external chart の max_u(t) — 予想 B (平行四辺形自由則)・L1 平行四辺形補題・完全列挙

- 日時: 2026-11-30 (UTC)
- 宣言時 main HEAD: a7451bf3 (再取得済み・パス非重複)。
  競合・同時書き込みがあれば本宣言は無効として次回に回す。
- K番号: K1441 は仮番号 (衝突時は統合時に再採番)。
- 方式: publish-then-execute・branch/PR なし・高速レーン・GitHub API 出版のみ。
- **開示**: 官方出力は宣言前に取得済み (K1437〜K1440 と同じ開示型)。
  全工程決定的・乱数不使用。SEED=73005 は規約継続の名目のみ (未使用)。

## 主張 (事前登録)

1. **L1 [PROVEN・全称]**: external chart で |S|=4 のとき決定方向数 = 3
   ⟺ S はチャート平行四辺形 (K₄ の 1-因子分解の一意性による)。
   このとき max_u(4) = q−2。
2. **予想 B [CONJECTURED]**: 平行四辺形を含まない regular external chart で
   max_u(t) = max(0, min(q+1, q+4−2t)) (= min 決定方向数 2t−3)。
   q=4, q=16 regular, q=16 monomial σ=8 の全数列挙で全セル一致。
3. **予想 B′ [CONJECTURED]**: 平行四辺形を含む構成は t=4 で max_u = q−2。
   q=8 regular (3 個), q=32 regular (11 個), LS q=16 (8 個)。
4. **予想 D [CONJECTURED]**: regular external の平行四辺形存在 ⟺ h 奇数
   (h=1,3,5: あり / h=2,4: なし)。
5. **[EXHAUSTIVE] 表** (下記)・**q=32 は t=7,8 でも 2t−3 則から逸脱**
   (決定方向数 9, 11) — regular でも則は普遍でない。

## 事前登録表 (宣言前に測定済みの公式値)

- max_u 表 (external):
  - q=4 regular: 5, 4, 2, 0, 0, 0 (予想 B 一致・平行四辺形 0)
  - q=8 regular: 9, 8, 6, **6**, 2, 0, 0, 0, 0, 0 (t=4 のみ逸脱・平行四辺形 3)
  - q=16 regular: 17, 16, 14, 12, 10, 8, 6, 4, 2, 0, …, 0 (予想 B 一致・0 個)
  - q=16 monomial σ=8: q=16 regular と全表一致 (0 個)
  - q=16 LS (probe チャート): 17, 16, 14, **14**, 10, 8, 6, 4, 2, 0… (8 個)
  - q=32 regular (t ≤ 8, C(34,8) まで全列挙):
    33, 32, 30, **30**, 26, 24, **24**, **22** (t=4,7,8 逸脱・平行四辺形 11)
- L1 等価性: 全 6 パートの全 4 部分集合で determined==3 ⟺ parallelogram
  の不一致 0 (q=32 は t ≤ 6 分)。
- 観察: LS の external line は複数軌道で平行四辺形数 8 → 14 に変化
  (独立検証器の別チャート選択で発見・max_u 表も変化)。
  regular は外部チャートによらず同一表。
- 独立 Python verifier (別 GF・別ジオメトリ・probe のチャート固定):
  **16 checks、予想 ALL_OK true / fail 0**
  (q=32 の t=7,8 は全列挙 probe のみ・witness 再検証は verifier、開示)。
- 出力 sha256 (2 走 byte 一致確認済み):
  - out/probe_k1441.json: 5d089b03ad7791598f4f68116e975c30ee6e8bbce228edb8e4dc9cee72e9d5e0
  - out/verify_k1441.json: d7c79370d3aac7830f1626f89df0f82f270299acde111e9499802d1aaadf2292

## 実行順序 (開示)

1. 宣言 (本log) を出版。
2. kit (probe_k1441.js + verify_k1441.py + PROOF.md + README.md + MANIFEST.md +
   fresh_run.sh + out/ 公式出力) を出版し fetch-back byte 照合。
3. 完了log + K1441 item + K1440 item 更新 (external 残務の進捗反映) を出版。

## VOID 条項

- 並走 session との push 競合・取得失敗時は無理に押し進めず記録して次回へ。
- 有限表は K1440 出版 probe に依存する較正 (W5) を除き self-contained。

## 11×11 関連

- 標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何の
  bookkeeping のみ)。
