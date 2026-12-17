# 長期レーン 0435z 続報: whale スライス表の第三ランタイム (TS) 検証 (K2566 仮番号)

- 日時: 2026-12-17 07:00-07:30z (0435z セッション compaction 後の続報)
- レーン: 長期レーン (11x11 弱解決・証明基盤)
- 結論: K2562 whale スライス表が第三ランタイム (TypeScript) で per-slice 再現可能なことを確認 (idx153 151/151・idx421 137/151・nodes 含む4値完全一致)。**11x11 空盤は UNKNOWN (不変)**。verdicts 不消費。

## 背景: 0435z アドエンダム push のその後

- 前回 0435z セッション末尾のアドエンダム push (8ファイル) は compaction 直前に結果が返らないまま終了した。今回 main を確認したところ **届いていなかった** (0435z ログは元の 3,338 字版のまま)。
- しかし並走 0635z セッションが同一課題 (両大物スライス検証) を公刊済み (32ae0e09・06:40) で、per-slice JSONL 証拠・機序訂正 (重心枝刈り) まで含む。**再 push は 0635z 版を巻き戻す危険があるため実施せず**、アドエンダム内容は superseded と記録するに留めた。
- 0435z 独立検証の総和 (leaves +1 を含む) は 0635z 公刊表の行和と一致しており、両セッションの結果に矛盾なし。chain leaf 機序も同一 (本ポートの x-band 枝刈り条件 = 0635z の重心枝刈り)。

## 今回の環境と制約 (実測)

- 実行環境が喪失し bash・filesystem が全滅 (このレスポンス中は復旧不可)。run_typescript sandbox (github_app 接続可) のみが使用可能。
- sandbox の制約を測定: 1計算窓2秒 (ツールコール結果到着ごとにプログラムが先頭から replay されるため、計算は最終ツールコール後の単一セグメントに収める必要)、performance.now() が 0 を返し時間計測不可 -> 公刊表の per-slice nodes によるワークベースのバッチ設計に切り替え。
- 実測レート: 約50-90M nodes/秒 (V8)。idx153 (386M nodes) を6バッチ、idx421 を5バッチで完走。

## 成果: 第三ランタイム (TS) によるスライス表検証 (K2566)

- 公刊 xr65_verify.py (blob 33ffe82b) の closure_indep を TypeScript に忠実移植 (探索順・枝刈り・計数意味論が同一。flo12 は BigInt isqrt で exact、他は Number で extras=[] に限り exact)。
- idx153 (k=3, extras=[]): **151/151 スライス per-slice 完全一致** (leaves/closed/cyclic/nodes)。総和 leaves=119,753,758 / closed=1,319,600 / cyclic=0 / nodes=386,266,765。
- idx421 (k=2, extras=[]): **137/151 スライス一致** (d=0..127, 142..149, chain)。未検証は d=128..141 の14スライス (nodes 比率で約66%)。d=128 (204M nodes・キャンペーン最大) は第二偏差23分割 (e=129..150+sub-chain) で検証可能なことを確認し、5ピース (e=129..133) を完走 (leaves 26,184,290 / closed 295,192 / cyclic 0 / nodes 85,698,291)。
- 詳細は kit circle-65-whale-slices-ts3-0435z-20261217 (README・scripts・output・MANIFEST-sha256)。

## 技術 lesson

- 2秒計算窓では throw 型の node cap が JIT を劣化させ timeout の原因になる。フラグ撤退方式でも per-piece cap は累積仕事量を制御できない。公刊 per-slice nodes による事前バッチ設計が最も安定。
- d=128 の第二偏差分割 (23ピース) は各約15-20M nodes で単一窓に収まる。残り18ピースは約4窓で完了可能。
- TS 移植で per-slice nodes まで一致 = 探索木形状ごと一致。extras ありケースは pinned 倍率で座標が大きくなるため cyclic_int の BigInt 化が必要。

## 次回レジューム

1. idx421 d=128 残り18ピース (第二偏差 e=134..150 + sub-chain・約4窓) と d=129..141 の13スライスで idx421 を 151/151 に。
2. K2556 バッチ2再開 (0425z 引き継ぎ・公刊 2,183/9,733 から resume) - 0635z レジューム1 と同じ。
3. m65-on-65 grind 着手前の構造改善 (K2565 pin 安定化の実装設計・whale 軌道 grind plan)。

## エピステミック状態

- K2562 (maxCircle(65) <= 65): whale スライス表が第三ランタイムで再現可能 (idx153 全件・idx421 137/151)。閉包主張への影響なし (確定済み)。
- **11x11 空盤は UNKNOWN (不変)**。verdicts 不消費。check.py/build.py 未実施 (repo checkout なし・慣例開示)。PC 到達不可 (scheduled task)。実行環境喪失により bash 系検証は本セッション未実施。
