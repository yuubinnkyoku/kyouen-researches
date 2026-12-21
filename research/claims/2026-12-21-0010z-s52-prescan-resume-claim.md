# 2026-12-21 0010z s52-prescan resume claim (fast lane s11)

status: CLOSED (2026-12-21 0150z 実行完了・takeover 先で確定・K2754 に昇格)

1815z セッションが s=52 (k=26) 全窓 q0 rank prescan を claim (8342627c・
18:09:47Z) したが、以後 ~6 時間 kit・出力・addendum いずれも出版されず
main に s52 関連コミットがない (search_code: prescan52 は claim のみ)。
本セッションが takeover して 1815z claim の事前登録予測をそのまま実行する。
予測変更なし・追加予測なし (audited: 1815z claim は kit 出版前なので
re-parse 対象はなく、予測は atlas k=26 行・K2736 定理由来で全て確認済み)。

scope (1815z claim から一字変更なし):
- k=26 両窓 (ep− (cot(π/100), cot(π/101)) 39 spot・ep+ (cot(π/99), cot(π/100))
  41 spot・B ≤ 20 既約) の C(106,5) = 91,982,720 完全列挙
- q0count 窓内定数性 (ep− 9202 = 4·C(25,3)+2 / ep+ 2)・達成値 2k²−5 = 1347 不変
- MIN-FAMILY (K2714 R2) ep− −f48+f52 / ep+ +g48−g52 (minCount 4・形式一意)
- atlas k=26 行 (K2728 FAMDEBUT predictions.json・12:10Z 事前登録) との
  out-of-sample 突合 (常時 below 752/747・条件付き 11/4 形式の形式名と below 数)
- 単原子達成則 (K2736) 有限検証: ep− G {+2g_2r: r ≤ 25} ∪ {+2f52}・
  ep+ F {+2g_2r: r ≤ 24} ∪ {+2f50, +2f52}・n=26・+2f52 常達成
- watch: famF ep− 不在 (k-ladder 初候補)・famH 両窓復帰 (−f10+g16 27/39・
  −f10+g34 17/39 ep−・−f10+g34 13/41 NONMONO ep+)・famC +g50+1 NONMO 4 窓連続

実行形態 (開示): prescan52.js は prescan50.js (K2740 kit・sha256 検証付き再取得)
から adapt52.js (occurrence-count assert 付き変換・full diff レビュー) で生成。
SPOTSLICE + append-only JSONL + MERGE モード (K2730/K2735/K2739/K2740 と同一)。
両窓逐次実行 (2000z s54 claim と同じ・1820z 並列 4 倍競合の教訓)。
決定性: 全 spot 2 回実行・elapsedMs 正規化 byte 一致。独立実装 xcheck52.js
(再帰組合列挙 + model.js box5) 4 spot・singleprobe 6 spot・compare52.js
(atlas k=26 below 分類の独立再計算)・gapforms52.js (never/sometimes-below
未達成形式の特定・atlas neverU 584/599 と achieved-never 584/596 の差の実体)。

K 番号: 本タスクの新規 K item は K2752 を使用予定 (push 直前に空き再確認)。
1815z claim の K2741 は witness-above (1805z) が使用済みのため再採番。

並走: 2350z epplus-band claim (K2750/K2749 OPEN 項目・b5d53ecc) は無関係。
長期レーン (2330z class-34934・2215z class-9478 resume) も無関係・ファイル重複なし。
2000z s54 (k=27) claim も停滞しているが本セッションは k=26 を担当
(k=27 は後続セッションがレジューム可・重複なし)。
11×11 空盤 UNKNOWN 不変・verdicts 不消費。

## Status: CLOSED (2026-12-21 0010z resume claim 実行完了・takeover 先で確定)

本 claim の scope を変更なく実行した (takeover 実行・予測変更・追加予測なし)。
結果: 事前登録予測全項目的中・allOK true。成果は K2754 に昇格。

- q0count: ep− 9202 = 4·C(25,3)+2 (39/39)・ep+ 2 (41/41) — 窓内定数
- 達成 distinct = 1347 = 2k²−5 全 80 spot 不変・universeMiss 0 (5724 形式宇宙)
- MIN-FAMILY: 全 80 spot minCount 4・ep− −f48+f52・ep+ +g48−g52 (形式一意)
- atlas k=26 行 out-of-sample 検証成立 (5 点目): always 752/747・
  conditional 11/4 (形式名・below 数全件一致)・never 584/596・
  pinRank 575/18 = 757・633/20 = 751 (compare52 全件一致)
- ep− 同時 cross 復活 (+3 = {+f50+1, +g16+f40, +g34+f40}・+2 = {+g8+f44, −f10+g34}・
  +2 = {+g12+f42, +g42+f44} — 3 組の同時 bracket 予測どおり)
- famF ep− 不在 (atlas k=20..30 範囲で初・atlas 予測どおり)・famH 両窓復帰
  (atlas 予測どおり)・famC +g50+1 NONMO 4 点連続
- always 増分 +59/+61 — 初の逆行トレンド確定 (ep− 減速・ep+ 加速・予測どおり)
- 単原子達成則 n=26 全 80 spot・singleprobe 6 spot lawMatch (ep− G / ep+ F)
- 未達成宇宙形式: ep− never-below 0・sometimes {+2f50, +21, +f50+g50}・
  ep+ never-below {+21, +f48+g48, +f50+g50}・sometimes {+2g50}
  (atlas neverU/condU との差 0/3・3/1 を完全説明)

kit: research/experiments/s52-prescan-0010z-20261221/ (sha256 manifest 付き)。
K item: K2754。session log: research/log/2026-12-21-s52-prescan-0010z.md。

開示:
- 本 claim 記載の「C(106,5) = 91,982,720」は算術誤記 (正しく
  C(106,5) = 101,340,876・1815z claim の「C(104,5)」も点数・値とも誤記)。
  ランタイム (totalSubsets guard) は最初から正確で予測・結果に無影響。
- 0048Z に prescan52.js/xcheck52.js の MIN-FAMILY クロスチェック用 min 原子
  index 誤り (g48/f50 解釈ずれ) を発見・修正 (列挙自体は正しい・修正後
  sha256 115976a3…)。0103Z 環境リセットを跨いだ決定的再生成で byte 同一を
  確認して実行 (determinism.txt 開示)。
