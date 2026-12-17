# circle-65 whale slices ts3 - 第三ランタイム (TypeScript) によるスライス表再検証

- レーン: 長期レーン (0435z セッション続報・2026-12-17)
- 対象: K2562 whale 2ケース (idx 153: k=3・idx 421: k=2、ともに extras=[]) の公刊スライス表 (kit circle-65-whale-slices-0635z-20261217 の verifier-slices-*.jsonl)
- 結論:
  - **idx 153: 151/151 スライス per-slice 完全一致** (leaves / closed / cyclic / nodes の4値すべて。nodes 一致は枝刈り込みの探索木形状が完全一致することを意味する)
  - **idx 421: 137/151 スライス per-slice 完全一致** (d=0..127, 142..149, chain)
  - idx 153 総和: leaves=119,753,758 / closed=1,319,600 / cyclic=0 / nodes=386,266,765 - 公刊表の行和と厳密一致 (公刊 engine 非スライス total 119,753,757 への +1 は chain slice の chain leaf で、0635z の重心枝刈り記録と同一機序。本ポートの枝刈り条件 sx_+mnX>TX || sx_+mxX<TX がその重心x帯 (x-band) チェック)
  - idx 421 未検証: d=128..141 の14スライス (公刊 nodes 比率で約66%)。単一計算窓 (2秒) に収まらないため。d=128 (204,015,293 nodes・キャンペーン最大スライス) は第二偏差23分割 (e=129..150+sub-chain) で検証可能なことを確認済み (5ピース完走・残り18ピースは次回レジューム)

## 手法

公刊独立検証器 xr65_verify.py (kit circle-65-m66-closure-0435z-20261217・git blob 33ffe82b2649683b3ecb3df7ef7f4af965202d12) の closure_indep を TypeScript に忠実移植。

- 探索順 (order = flo12 降順・tie-break -a,-b)、枝刈り条件 (SM による threshold 下界・mnX/mxX/mnY/mxY による重心帯検査)、計数意味論はすべて同一
- flo12(l2) = floor(sqrt(l2)*10^12) は BigInt 整数平方根で exact に計算
- それ以外の数値は Number (倍精度)。extras=[] の2ケースでは全中間値が 2^53 = 9.007e15 未満 (閉包頂点座標 |x|,|y| <= 924・cyclic_int 各項 <= 4.7e13・TOTflo 約 1.3e15) なので倍精度でも整数演算として exact
- 実装は独立 (typed arrays・Uint8Array フラグによる exclude 管理・明示的 suffix 表構築)

## 実行環境と制約 (実測)

- sandbox は1計算窓2秒。ツールコール結果到着ごとにプログラムが先頭から replay されるため、重い計算は最終ツールコール後の単一セグメントに収める必要がある
- performance.now() が 0 を返し時間計測ができないため、公刊表の per-slice nodes によるワークベースのバッチ設計に切り替えた
- 実測スループット: 約50-90M nodes/秒。idx 153 (386M nodes) は6バッチ、idx 421 は5バッチで完走
- 失敗lesson: throw 型の node cap は JIT を劣化させて timeout を誘発する。per-piece cap は累積仕事量を制御できない。公刊 nodes による事前バッチ設計が最も安定

## 開示 (vantage の強さ)

本検証は「公刊検証器アルゴリズムの別ランタイムへの忠実移植」であり、数学的に独立な第三導出ではない (engine と verifier が既に独立導出対)。したがってアルゴリズム共有バグへの感度は低いが、実装・ランタイム固有バグ (Python/JS の数値・ソート安定性・再帰・整数境界) への感度はある。per-slice nodes までの一致は、枝刈り込みで探索木の形状ごと再現したことを示す。

## 決定性

乱数・時間依存なし。sandbox の replay 機構でプログラムが再実行されても同一結果。

## 再現

scripts/xr65_ts3.ts を参照。CASE / BATCH (または PIECES_MODE) 定数でスライス範囲を指定し、公刊表を fetch して in-program で per-slice 比較する。バッチ構成と結果は output/ts3-batches.json。
