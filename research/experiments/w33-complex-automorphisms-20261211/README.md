# w33-complex-automorphisms-20261211 — 複体の自己同型群の全数 census（round 78）

各盤について 2 つの複体（Δ = 全 cap、M = 最大 cap が生成する部分複体）と、
その双対盤の複体について、自己同型群の位数を stabilizer chain で求め、
保存されていた群（rounds 56–64 の collineation 列挙）が Aut のどの部分群か、
また保存群で数えた軌道数が真の Aut の下でどう変わるかを照合する実験。

模型・cap 列挙・群要素は rounds 56–64（`cap-complex-equivariant-20261209`,
`cap-complex-dual-20261210`）から import し、再導出しない。

## 主要な結果（2026-12-12 完走）

- 8 盤（doily, GQ(2,4), W(3,3), H(3,4) とその双対）× 2 複体 = 16 系統すべてで
  |Aut(Δ)| = |Aut(M)|、かつ witness が互いの複体も保存する（Δ と M の Aut は同一群）。
- 保存群が Aut と異なるのは W(3,3) と dual(W(3,3)) のみ：保存群 PSp(4,3)
  （25920 元）は Aut（51840 元）の指数 2 部分群。余分な元は次数 6（点側）/
  次数 2（双対側）で、生成元の追加で閉じた群がちょうど 51840 元になる
  閉包証明書（certificate）付き。
- **訂正チャネル**：dual(W(3,3))/Δ では、保存群で数えた 4-cap 軌道数 5 と
  5-cap 軌道数 6 が、真の Aut の下では 4 と 5 に減る（`orbits_differ`）。
  rounds 61–74 の軌道数（保存群ベース）はこの 2 箇所で過大だった。
  W(3,3) 点側と他の全系統では軌道数は変わらない。
- dual(GQ(2,4)) と H(3,4) は f ベクトルが一致し、dual(H(3,4)) と GQ(2,4) も一致する
  （この 4 盤は双対関係で pairwise に同型の複体を与える）。

## 再現

```
python run.py            # 全 8 盤、所要約 2 分（test_auto.py は約 25 秒）
python test_auto.py      # 12 テスト
```

```
sha256  b8cbd34a12f4b7a6dbbe9ef0098ffab71d23a897bdd135064450e21b07eec411  output/automorphism-census.json
sha256  c463a3ce89a874d38fe15a5a7134b91dd22ff149e8f20d321121f62cb737cfda  output/run.log
```

## ファイル

- `boards.py` — 盤と 2 複体の定義（rounds 62–64 からの import）
- `auto.py` — stabilizer chain による |Aut|、orbit 計算、閉包
- `link.py`, `controls.py` — 規格化テスト用の補助
- `run.py` — round 78 ドライバ（全盤 census + 証明書 + 軌道訂正チャネル）
- `test_auto.py` — 12 テスト
- `output/automorphism-census.json` — 全結果（chain、証明書、軌道数の両版）
- `output/run.log` — 実行ログ
- `output/vertex-link-automorphisms.json` — W(3,3) の頂点リンクの自己同型（51840 と整合し、`link.py` の産物）
