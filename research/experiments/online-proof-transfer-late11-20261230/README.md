# K8038オンライン証明移送の端から端の負の実測

K8038 の9凍結11×11後期prefix（合法4–10点）に、指定3開始状態からseed20261231で追加生成した9凍結prefix（9–15点）を追加。全prefixをscripts/benchmark.pyに固定する。全95,670禁止四点を整数円直線係数で再生成、全局面の正確な残余辺を構築。各prefix・各方式で新規共通memoと合法性cacheを開始し、全子を行優先番号順に訪問。

* baseline_all: 全子を共有memoの通常短絡P/Nで判定。
* online_all: 未分類子のみ直接P/N、同じ共有memoで証明を抽出し、一石交換整列によるK8038移送を未分類兄弟に一括適用。受理時のみ分類。
* baseline_stop / online_stop: 親の勝敗に必要な範囲（子Pが判明したら停止、P親は全子必要）。既知のP子を直接得たら転用せず直ちに終了。N子から転用する場合は同じN証明のためP子は判明しない。

oracleを事前には用いない。全方式の初回実行後、独立完全SGで分類済み子と親結果を照合しすべて一致。計測はoracleなしで31回、方式順を交互反転、各回新規memo。共通幾何準備は時間から除外。全子判定はP親で必要だがN親では過剰になりうるので短絡比較を重視する。計測値はtiny Python suiteのもの。最適化済みDFPNとは異なる。

## 主suite

全子 baseline→online: 分類72→72、直接fresh72→46、直接solve呼出527→420、unique expansions337→282、hits190→138。証明抽出448cache hits/0 expansions；38証明266 nodes、整列3357辺変換、507合法性mask、161 transfer nodes。
親短絡: 分類36→44（転用により余剰分類）、fresh36→23、calls263→209、expansions191→158、hits72→51。証明抽出109hits/0 expansions、15証明66 nodes、整列1615辺、203 masks、66 transfer nodes。P親2例の短絡：fresh12→5、expansions33→15。N親7例：fresh24→18、expansions158→143。

独立再実行の31回中央値は全子1.928→7.138ms（3.70倍）、短絡1.141→3.111ms（2.73倍）。別ランでは3.37倍・2.56倍で、いずれも遅い。

## 拡張suite

全子111→78 fresh、989→897 expansions。短絡47→34 fresh、461→424 expansions。独立再実行中央値は全子9.419→29.788ms（3.16倍）、短絡4.741→14.058ms（2.97倍）。同じ傾向。K8038の成功ペア率、fresh削減率、実際のexpansions削減率、全時間短縮は別。

## 選択適用の費用条件

未分類兄弟U、現在memo M、成功移送T、更新memo M'、直接費用C、証明抽出・整列・検査費用Hとすると、転用が有利なのは C(U|M)−C(U∖T|M')>H の場合だけ。独立冷cacheの各子費用の和では共有TTと短絡を反映できない。N親でP子を得たら既に終わる。成功率とmarginal costの保守的予測でgateを作り、棄却時は直接判定に戻るのが妥当。予測gateの妥当性は計算の正しさと別であり、性能向上の実測はまだない。今回の証明抽出だけでなく整列＋検査だけでも基準直接solveの時間を上回る。既存証明や十分に高価な兄弟へ適用すれば償却可能かもしれないが未検証。無条件有効化を推奨しない。

再現:
python3 scripts/benchmark.py > output/audit.json
python3 scripts/benchmark.py --extended > output/extended-audit.json

全11×11空盤・初期保存子の勝敗探索は行っていない。
