# W(3,q) blocking set: SA/LNS チャネルによる K1490 pencil 族の独立検証 (2026-12-01)

独立実装（Node.js・交代形式 B(x,y)=x0y1−x1y0+x2y3−x3y2・first-nonzero=1 正規化・K1489 互換ラベリング）
による、K1490「pencil 構成 τ(W(3,q))≤q²+q−1」の検証キット。証明は行わない。
検証チャネルは3つ:

1. **モデル整合**: q=3/5/7 で GQ パラメータ（点数=直線数=(q+1)(q²+1)・直線長 q+1・次数 q+1・
   q=7 は srg(400,56,6,8) の抽出検査）を満たすこと、
   および明示共役行列 AB による交代形式違いモデル B がモデル A と同型であることを線形写像で確認（`models_check.json`）。
2. **既知 witness の互換性**: q=3 厳密 DFS（τ=11 を node 数 1,398,101/58,036 で再現）、
   q=5 出版 witness（K1487 の 29 点 indices）が本ラベリングで blocking かつ histogram {1:145,2:5,3:5,4:1} に完全一致（`w5_witness_check.json`）。
3. **pencil 族の独立列挙・検証**（`pencil.js`）: 族のインスタンス数が q=3: 2,880 / q=5: 140,400 / q=7: 2,822,400 と
   K1490（Python 実装）と厳密一致。q=3/q=5 は全インスタンスの blocking・size を検証済み。
   q=7 は k=1 部分族 156,800 インスタンス全件 blocking・size 55 を検証、全インスタンスのメンバーシップ判定は
   両 SA witness で実施（いずれも族内 k=3・histogram クラス {1:392,6:8}=K1490 出版 witness と同一）。

## ヒューリスティックな副産物（証明ではない）

- **SA（k 固定焼きなまし・mulberry32 シード決定論的）が構造的事前知識なしに
  最小サイズの blocking set を再発見**: q=3 k=11（0.005s）、q=5 k=29（13.2s, seed 4242）、q=7 k=55（13.1s seed 101・23.1s seed 404）。
  発見 witness は q=3・q=5・q=7 すべて pencil 族メンバー（`pencil_q{3,5,7}_membership.json`）。
  これは「W(3,q) の最小 blocking set = pencil 族」という分類予想への独立チャネルからの裏付けとなる観察。
- **q=7 の 54/53 点での SA 失敗**: k=54 は seed 101 で約 83 秒で
  best 未カバー 19、k=53 は 24 で失敗。k=55 も 6 シードは 83 秒予算内に到達できず（best 6..15）、SA の確率性を確認（`sa_q7_k54_seed101.json`, `sa_q7_k53_seed101.json`, `sa_q7_k55_seed202.json` 等）。
- **LNS（destroy+厳密修復）の 55→54 縮小失敗**: pencil 族 witness から始めた 201 回の
  r∈[3,9] destroy・厳密 hitting-set 修復（K=54 以下を要求）が全て失敗（`lns_q7_shrink_seed101.json`）。
  これらは τ(W(3,7))=55 のヒューリスティック支持であり、K=54 非存在の証明ではない。

## 再現

```
bash run_all.sh          # すべての outputs/*.json を再生成（q=7 pencil 検証に ~100 秒）
```

## 開示

- 実行環境リセットを2回経験した。点順序（first-nonzero=1 正規化の遭遇順）はリセット前後で変わったため、
  witness の index 表現は現行コード（本キット）のものを正とし、リセット前の membership 結合値は再実行で置き換えた。
- pencil 構成の M_i = T_i^⊥ は W-line ではなく射影直線（PG(3,q) の直線）として実装している。
  q=3 の全インスタンス blocking 検証はこれで全数一致した。
- q=7 の族全件 blocking 検証（2,822,400 件）は並走レーンが Python で実施済み（K1490・q7_allk_verify.py）。
  本キットの q=7 は k=1 全件（156,800）+ 全 witness membership に限定した。全件の重複実行はしていない。
- check.py / build.py は repo 全体が sandbox に無く未実行（先行 item と同じ開示）。
