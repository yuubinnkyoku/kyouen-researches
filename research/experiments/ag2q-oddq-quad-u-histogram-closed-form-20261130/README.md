# K1446: 奇標数 4-arc u-ヒストグラム閉形式

research/experiments/ag2q-oddq-quad-u-histogram-closed-form-20261130/

## 内容

PG(2,q) 奇 q の各 4-arc（完全四角形）について、S-回避直線の u-ヒストグラム
{u=4: 3, u=5: 3(q−3), u=6: (q−3)²} の全称証明と、
N_quad(q)（順序付き経路 = 円錐経路の2独立導出）、T4/T5/T6 閉形式、
標数2との二分法（u=4 は奇標数のみ、各 arc ちょうど3本）。
K1445 対照定理の PG(2,5)=46,500 / PG(2,7)=703,836 と厳密一致。

## ファイル

- PROOF.md: 補題O1/O2/U・定理F/G・系H・二分法の導出と開示
- probe_k1446.js: 決定的 probe（フェーズ p1..p6 + merge、LCG seed 固定、30 checks）
- verify_k1446.py: 完全独立検証器（11 checks、q=3,5 全 (S,ℓ) brute force を含む）
- out/probe_k1446.json, out/verify_k1446.json: 公式出力（各2走 byte 同一）
- fresh_run.sh: FRESH-RUN 再現スクリプト
- MANIFEST.md: sha256 表

## 実行

```sh
for ph in p1 p2 p3 p4 p5 p6; do node probe_k1446.js $ph; done
node probe_k1446.js merge
python3 verify_k1446.py
```

## スコープ

定理F/G/H は奇標数の全称主張。標準 11×11 空盤・19 roots・二石root {60,27}・
第三手 {100,108}・S2・全 closure class は全時点 UNKNOWN・verdict 不消費
（本成果は有限幾何 bookkeeping のみ）。
