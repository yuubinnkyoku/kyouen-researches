# w53: P3 無秩序安定化群の半直積構造（K1526）

## 主張（全称証明 + 機械検証）

P3 代表ペア (e2, e2+p0) の無秩序安定化群は Stab_unord ≅ (F_q,+)³ ⋊ C₂（位数 2q³）。
swap 元 t0 = l_{−I} κ(0,−1,0) は位数 2 で、共役作用は閉形式
φ(c,c0,x3) = (c, c−c0, x3+c−2c0)（全標数）。全 q³ 個の swap 元が同一の φ を誘導（S3 可換性から）。

詳細は w53-PROOF.md・item K1526。

## ファイル

- `w53.js`: 検証器。`node w53.js [q ...]`（デフォルト q=2,3,4,5,7,8,9,11,13）。
  A1: conj_t0=φ 全要素 / A2: 全swap元が同一φ（swap性も全数確認）/ B: φ(gh)=φ(g)φ(h) 全ペア（q⁶）/
  C: φ²=id / D: coset 構造（t²∈S3・swap·S3⊆swap）。
- `w53-PROOF.md`: 全称証明（成分比較・全標数）。
- `outputs/w53_q{2,3,4,5,7,8,9,11,13}.txt`: 実行結果。全 ALL PASS。

## 再現

```
node w53.js          # 全9値・q=13で約14s（B全ペア4,826,809を含む）
```

実行環境: upgraded sandbox・Node v22.23.5（2026-12-02）。

## 開示

- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108} の全 closure class は全時点 UNKNOWN・
  verdict 不消費・k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行裁定は chain owner 待ち。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506/K1525 と同じ慣例的開示）。
