# eisenstein-hexpatch-20261212 — 六角形 Eisenstein パッチ（D6 対称）

K2181（菱形パッチ）の次の一手として、盤の切り取り方を六角形に変えた実験。
点集合は軸座標 (i, j) の `max(|i|,|j|,|i+j|) ≤ R`（R=0:1点, R=1:7点, R=2:19点, R=3:37点）。
対称群は位数 12 の D6（60°回転と反射で生成）。

## 結果

| R | 点数 | 禁止四点 | 勝者 | g(空盤) | K | s |
|---:|---:|---:|---|---:|---:|---:|
| 0 | 1 | 0 | 先手 | 1 | 1 | 1 |
| 1 | 7 | 15 | 後手 | 0 | 4 | 4 |
| 2 | 19 | 324 | 先手 | 3 | 8 | 5 |
| 3 | 37 | 3,096 | — | — | 11 | 6 |

- R=2 の勝ち初手は**中心 (0,0) のみ**（完全計算による）。
- R=1 は中心を含む禁止四点が無く（禁止は外周6点の4点組15個のみ）、K=s=4。
- R=3 の K=11 は Go 分枝限定で完全証明（5,354,546 ノード）、s=6 は
  サイズ3,4,5の完全排除＋サイズ6証人で確定。
- R≤2 は全安全局面の Grundy まで計算（R=2 は 17,864 安全局面）。

## ファイル

- `geom_hex.py` — 六角形パッチの点集合・二次判定の import・D6 群
  （判定本体は `../eisenstein-lattice-20261212/geom.py` から import し再導出しない）
- `engine.py` — 安全集合列挙・Grundy DP・軌道数・Python 分枝限定・最小極大探索
- `solver/bnb.go`, `solver/go.mod` — Go 分枝限定（R=3 の K 確定用）
- `solver/instance_r3.json` — run_all.py が生成する R=3 インスタンス
- `run_all.py` — 決定的ドライバ（Python B&B のノード上限到達も含め全て記録）
- `test_hex.py` — 7 テスト
- `output/results.json` — 全結果

## 再現

```
python test_hex.py
python run_all.py        # Go があれば Go B&B も実行される（無ければ Python のみで K は下界まで）
```

```
sha256  f5fa94724fc2710eecc50ad852b17ca607d5486f2a585f8e2968e81ca3a6ea6f  output/results.json
```

所要は数分（R=3 の Python B&B がノード上限 3,000,001 で止まるまで約50秒を含む）。
