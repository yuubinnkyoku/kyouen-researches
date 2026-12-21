# round 81 — 欠損セルの軌道と augmentation 加群

K2099 の再現コード。前 round の `w33-purity-defect-20261211`（round 80）と
`cap-complex-equivariant-20261209`（round 63）を import して使う。

## 何を計算するか

1. `Δ \ M` のセルを collineation 群の軌道に分ける（4 盤）。単一サイズの 3 盤は 1 軌道、
   `H(3,4)` だけ次数 4 が 3 軌道。
2. 各欠損セルの境界の類を `H_{k−1}(M)` で数える（mod 2、`B_{k−1}(M)` で剰余）。
   doily 20/20、`GQ(2,4)` 216/216 が相異なり、`W(3,3)` は 1 個に潰れる。
3. `W(3,3)` で `ψ(g) = 3 − #fix(g)` を 20 共役類すべてで確認する。`ψ` は K1965 の
   cap 数え上げ公式（境界行列なし）で計算する。

## 走らせ方

```sh
python run.py              # output/augment.json を書く（約 1 分）
python run.py /tmp/x.json  # 別の場所に書く（検証はこちらを使う）
python -m unittest test_augment
```

`run.py` は引数で出力先を受ける。検証が artifact を上書きしないようにするためで、
`import run` を名前で行うのも避けている（上流モジュールが別実験のディレクトリを
`sys.path` に足すので、`run` は `h34-saturation-20261208/run.py` に解決される）。

## 数字の出どころ

`output/augment.json` の sha256 は
`48af6dc92608e5c6fd496cae0a564101c65289013cf57a600e3ff15a6a864b45`（2 回の実行で byte 一致）。
