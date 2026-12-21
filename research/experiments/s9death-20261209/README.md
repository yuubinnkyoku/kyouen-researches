# s9death-20261209 — size-9 死滅の理論化（K1941実験キット）

B(2,2,m) の σ=9 極大安全集合の m ≥ 13 全滅（s(2,2,m) ≥ 10）の理論化:

- **定理1（紙証明・新規）**: D類[1,3,3,2] は m=14 で不可能。予算上限14=m により両非満杯列
  （k=1・k=2）に零ロスが強制され、和恒等式 3B+w=91+6a（k=1列）と 4B=91+5w（k=2列）の
  連立から 19w=91+24a → a ≡ 16 (mod 19) ∉ [0,14)。
- **定理2（紙証明・新規）**: C類[2,2,2,3] の実効上限は14（K1931予算上限16より鋭い）。
  安全性（Ey0∧Ey1・Ex0∧Ex1 禁止）が(c)スロットの活動性を結合し、m ≥ 15 で
  col0→Ey1=Ex1=1→col1→Ex0=1→安全性矛盾。
- **系**: s(2,2,15)≥10・s(2,2,16)≥10 が紙証明に昇格（走査から独立）。
- **構造解剖（機械）**: m=12 全224証人の機関別ブロック分解。全224がちょうどy辺1+x辺1、
  D類k=2列は176/176で純粋(b)被覆、0/224がm=13に延伸不能、44基底は平行移動sporadic。

## ファイル

- `scripts/analyze_s9_death.js` — 機関別ブロック分解（(b)/(c1)/(c2)専用点の集計）
- `scripts/cluster_s9_D.js` — 平行移動正規化クラスタリング
- `scripts/verify_edge_claims.js` — エッジ構造（6列対共有パターン）の検証
- `scripts/m13_extension.js` — m=13 延伸不能の検証（高さ12のブロック可否）
- `scripts/verify_death_theorems.js` — 定理1・2の機械検証（V1〜V6・ALL_CHECKS_PASS）
- `output/s22m_12_s9_dump.json` — m=12 σ=9 全224証人ダンプ（sconstruct_22m.js --dump再走）
- `output/analysis_blocking.json` — クラス別ブロック機統計
- `output/cluster_D_1332.json` / `output/cluster_C_2223.json` — 平行移動クラスタ
- `output/edge_claims.json` — エッジパターン集計
- `output/m13_extension.json` — 延伸不能集計（0/224）
- `output/death_theorems_verify.json` — 定理検証（ALL_PASS: true）

## 再現

```
node scripts/analyze_s9_death.js output/s22m_12_s9_dump.json
node scripts/cluster_s9_D.js output/s22m_12_s9_dump.json 1,3,3,2
node scripts/verify_edge_claims.js output/s22m_12_s9_dump.json
node scripts/m13_extension.js output/s22m_12_s9_dump.json
node scripts/verify_death_theorems.js output/s22m_12_s9_dump.json
```

ダンプ自体は `node scripts/sconstruct_22m.js search 12 9 --dump --out output/s22m_12_s9_dump.json`
（K1940キットのsconstruct_22m.js・健全な予算枝刈り付き・total_maximal=224は出版値と一致）
で再生成できる。

## エピステミック状態

定理1・2は紙証明（K1930の3型分類とK1931予算補題に依存）。構造解剖はm=12有限事実。
check.py/build.py 未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
