# K1447: 標数2 4-arc u-ヒストグラム閉形式・両標数二分法完成

research/experiments/ag2q-evenq-quad-u-histogram-closed-form-20261130/

## 内容

標数2の各 4-arc について S-回避直線の u-ヒストグラム
{u=3: 1 (対角線), u=4: 0, u=5: 3(q−2), u=6: (q−2)(q−4)} の全称証明。
T3(q) = N_quad(q)（u=3 対 = 四角形とその対角線の対）。K1446 (奇標数) と合わせ、
(4-arc, 直線) の u-計数が両標数で完全に閉じた二分法表を確定
（T3 は奇標数でのみ 0、T4 は偶標数でのみ 0）。

## ファイル

- PROOF.md: 定理F2・系H2・二分法表の導入と開示
- probe_k1447.js: 決定的 probe (フェーズ p1..p4 + merge、13 checks)
- verify_k1447.py: 完全独立検証器 (6 checks、q=4 全 (S,ℓ) brute force)
- out/probe_k1447.json, out/verify_k1447.json: 公式出力 (各2走 byte 同一)
- fresh_run.sh / MANIFEST.md

## 実行

```sh
for ph in p1 p2 p3 p4; do node probe_k1447.js $ph; done
node probe_k1447.js merge
python3 verify_k1447.py
```

## スコープ

標数2の全称定理。チャート集計 (K1444 残務) は別問題として未着手。
標準 11×11 空盤・19 roots・二石root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。
