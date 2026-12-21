# two-color-sim-20261212 — 二色 Sim（パートザン版共円ゲーム）

各プレイヤーが自分の色の石だけを置き、自分の色の中に禁止四点組
（同一円または同一直線上の4点）を完成させた側が負ける二色版。
盤が埋まってどちらも完成させなければ引き分け。

## 結果（厳密 retrograde）

| 盤 | 結果 | 状態数 | 辺数 |
|---|---|---:|---:|
| 2×2 | 引き分け | 35 | 52 |
| 3×3 | 引き分け | 5,702 | 18,697 |
| 4×4 | 後手必勝 | 2,790,043 | 20,650,824 |

4×4 の後手必勝は 180° 回転ミラー戦略の定理（K 項目参照）の計算確認でもある
（残存引き分け状態は 0 で、全到達状態が決着する）。

## ファイル

- `solver/main.go`, `solver/go.mod` — Go 製 3値 retrograde ソルバー
  （可達グラフ BFS＋前任者再生成による伝播、完成手はダミー終端への辺）
- `brute.py` — 独立実装の Python retrograde（Laplace 行列式）と BFS 数え上げ
- `run_all.py` — Go（n=2,3,4）と Python（n=2,3 完全解、n=4 は状態数照合）の照合ドライバ
- `test_brute.py` — 5 テスト（行列式の恒等式、2×2/3×3 引き分け、ミラー戦略のシミュレーション）
- `output/results.json` — 全結果

## 再現

```
python test_brute.py
python run_all.py        # Go ツールチェインが必要（PATH 上の go）
```

```
sha256  4e781b59ee5f73abf6b0cc88555caeeba849cae38b488385c957dd94a8e84a72  output/results.json
sha256  fa1d7a4ec940a07591b999e3237d411bdc29d56911b866d8e28b664f3e1155cb  output/hex.json
sha256  a3f91dc6a087873fa2175ebc4f982484b22e1e51cd836bdee5d5b9caa301c284  output/hex_r2.json
sha256  387073956068d68473b6957e60351f0ca6b6cc2b8909913ce4b6125cacb18d07  output/hex_r2_identity.json
```
