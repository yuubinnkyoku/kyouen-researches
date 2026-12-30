# 2026-12-30 16:30Z 高速レーン: K8149 id 二重使用の監査完結と改番実行

## セッション経緯

K8154 セッション (1230z ログ) が K8149 の二重使用を観測し、関係両レーンのファイルを
変更せず記録して修正を次回実行に委ねていた。1400z レーン (K8159) が「所在確認」を
残課題としていたため、本レーンで監査を完結させ、repo 規約の再採番運用に従って解消した。

## 監査結果

- 衝突の所在: `research/knowledge/items/K8149-caps-root-structure2.md` (caps レーン・
  1415z・初回コミット 12:27:36Z c0eca789) と `K8149-carrier-joker-profile-products.md`
  (carrier レーン・初回コミット 11:35:57Z 50114202) が同一 id を使用。
- 全参照 (code search・9 ファイル) の分析:
  - K8150-carrier-nested-graph-expressivity の relations (target K8149) は carrier 側を指す
    (note「carrierと外点一個の二層profile表現の表現力」)。→ 先出版 carrier が K8149 保持を支持。
  - 1150z ログの「K8149-K8150 (carrier-joker)」も carrier 側。
  - 1230z (K8154)・1250z (K8156)・1400z (K8159) ログは監査履歴 (不改変)。
  - caps-offset-universal-20261230 README の「K8148/K8149-collision レーン」は caps 側の
    言及 → 本コミットで K8161 表記に更新 (自レーンのキット README)。
  - 1415z ログは caps item 自身のセッションログ (履歴・不改変)。
- K8161 は全 repo 検索 0 件で空き (K8160 は 1600z レーン使用済み)。

## 実行内容 (本コミット)

1. `K8161-caps-root-structure2.md` 新設: id・見出しを K8161 に変更し、本文頭に改番記録を
   追記。数学的内容は無変更 (Lemma R 全称・Lemma V jk=6..38 機械証明帯・スコープ宣言)。
2. 旧 `K8149-caps-root-structure2.md` を削除 (別コミット)。items 総数は不変。
3. caps-offset-universal README のスコープ注記を K8161 表記に更新。

## エピステミック状態 (不変)

11×11 空盤 **UNKNOWN**。verdicts 不消費・WIN/LOSS 判定は chain-owner 専権・
check.py/build.py 未実行 (scheduled task・PC 到達不可)。

## 次回確認事項

- check.py 実行時に knowledge items の ID 重複が 0 になっていることを確認
  (本レーンでは実行環境的に不可)。
- 1415z レーンの残課題 (Lemma V の jk=39,40 拡張・反転区間根数 1 の全称化) は
  K8161 として継続。
