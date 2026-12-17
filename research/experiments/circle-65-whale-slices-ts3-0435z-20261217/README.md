# circle-65 whale slices ts3 - 第三ランタイム (TypeScript) によるスライス表再検証

- レーン: 長期レーン (0435z セッション続報・2026-12-17)
- 対象: K2562 whale 2ケース (idx 153: k=3・idx 421: k=2、ともに extras=[]) の公刊スライス表 (kit circle-65-whale-slices-0635z-20261217 の verifier-slices-*.jsonl)
- 結論:
  - **idx 153: 151/151 スライス per-slice 完全一致** (leaves / closed / cyclic / nodes の4値すべて。nodes 一致は枝刈り込みの探索木形状が完全一致することを意味する)
  - **idx 421: 151/151 スライス per-slice 完全一致** (146スライスは単窓直接実行、d=128..131・136 の5スライスは第二偏差分割+スパイン会計で検証)
  - idx 153 総和: leaves=119,753,758 / closed=1,319,600 / cyclic=0 / nodes=386,266,765 - 公刊表の行和と厳密一致 (公刊 engine 非スライス total 119,753,757 への +1 は chain slice の chain leaf で、0635z の重心枝刈り記録と同一機序)
  - idx 421 総和: leaves=566,827,279 / closed=6,691,460 / cyclic=0 / nodes=1,888,606,253 (公刊表行和・全行を本ポートで再現)

## 手法

公刊独立検証器 xr65_verify.py (kit circle-65-m66-closure-0435z-20261217・git blob 33ffe82b2649683b3ecb3df7f4af965202d12) の closure_indep を TypeScript に忠実移植。

- 探索順 (order = flo12 降順・tie-break -a,-b)、枝刈り条件 (SM による threshold 下界・mnX/mxX/mnY/mxY による重心帯検査)、計数意味論はすべて同一
- flo12(l2) = floor(sqrt(l2)*10^12) は BigInt 整数平方根で exact に計算
- それ以外の数値は Number (倍精度)。extras=[] の2ケースでは全中間値が 2^53 = 9.007e15 未満 (閉包頂点座標 |x|,|y| <= 924・cyclic_int 各項 <= 4.7e13・TOTflo 約 1.3e15) なので倍精度でも整数演算として exact
- 実装は独立 (typed arrays・Uint8Array フラグによる exclude 管理・明示的 suffix 表構築)

## 単窓超過スライスの第二偏差分割とスパイン会計

1計算窓 (2秒) を超えるスライスは、第2包含位置 e (prefix [1]*d+[0]+[1]*(e-d-1)+[0]) で分割し、各ピースを独立実行した。ピース和と公刊 whole-slice 値の比較にはスパイン会計が必要:

- whole-slice 探索の全除外スパイン A_i = (i, i-1) (i = d+1..151) の各ノードは threshold 下界と重心帯チェックの対象であり、A_p で初めて失敗するとそれ以降のピース (e >= p) と sub-chain 葉は whole-slice 木の外になる
- **スパイン枝刈り点 p は探索を実行する前に解析的に計算できる** (scripts/xr65_spine.ts)。実測: d=128/129/136 はスパイン生存 (全ピース和 + (150-d) ノードで一致)、d=130/131 は A_150 で x-band 重心チェックにより枝刈り (ピース e=d+1..149 和 + (p-d) ノードで一致)
- 枝刈りスパインの tail ピースは whole-slice 木の外の無効葉 (s_final < threshold・closed でない) を含みうる。d=130/131 では sub-chain 葉 1 個が該当 (これを無視すると +1 leaf の偽不一致になる)

## 実行環境と制約 (実測)

- sandbox は1計算窓2秒。ツールコール結果到着ごとにプログラムが先頭から replay されるため、重い計算は最終ツールコール後の単一セグメントに収める必要がある
- performance.now() が 0 を返し時間計測ができないため、公刊表の per-slice nodes によるワークベースのバッチ設計に切り替えた
- 実測スループット: 約50-90M nodes/秒。idx 421 (1,888.6M nodes) は直接6+9バッチ+分割13バッチで完走
- 失敗lesson: throw 型の node cap は JIT を劣化させて timeout を誘発する。per-piece cap は累積仕事量を制御できない。公刊 nodes による事前バッチ設計が最も安定

## 開示 (vantage の強さ)

本検証は「公刊検証器アルゴリズムの別ランタイムへの忠実移植」であり、数学的に独立な第三導出ではない (engine と verifier が既に独立導出対)。したがってアルゴリズム共有バグへの感度は低いが、実装・ランタイム固有バグ (Python/JS の数値・ソート安定性・再帰・整数境界) への感度はある。per-slice nodes までの一致は、枝刈り込みで探索木の形状ごと再現したことを示す。

## 決定性

乱数・時間依存なし。sandbox の replay 機構でプログラムが再実行されても同一結果。

## 再現

scripts/xr65_ts3.ts (スライス・ピース実行) と scripts/xr65_spine.ts (スパイン枝刈り点の解析予測) を参照。CASE / BATCH (または PIECES_MODE) 定数でスライス範囲を指定し、公刊表を fetch して in-program で per-slice 比較する。バッチ構成・全ピース数値・スパイン会計は output/ts3-batches.json。
