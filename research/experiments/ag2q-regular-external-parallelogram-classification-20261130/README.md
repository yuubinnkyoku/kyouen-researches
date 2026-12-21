# ag2q-regular-external-parallelogram-classification-20261130 (K1442)

正規形 hyperoval H={(t²,t,1)}∪{INF,N} の外部チャート ℓ∞: Y=X+cZ (Tr(c)=1)
における chart-parallelogram の完全分類。

**主定理（PROVEN）**: parallelogram は型A（{P(b),P(b+1),INF,N}, b²+b=c+1）と
型B（{P(y),P(ψy),P(ψ²y),N}, ψ_c(y)=(by+c)/(y+b+1)）のみ。h 奇数なら
計 (q+1)/3 個（型A 1 + 型B (q−2)/3）、h 偶数なら 0 個。
K1441 予想D（存在⟺h奇数）を解決。

## ファイル
- `PROOF.md` — 定理と証明・限界・開示
- `probe_k1442.js` — 決定的 probe（P1 ブルートフォース、P2 ψ軌道、P3 σ全列挙、P4 max_u(4)）
- `verify_k1442.py` — 独立検証器（別GF実装・別幾何、V1..V10）
- `out/probe_k1442.json` — 出力（40 parts）
- `fresh_run.sh` — 再実行手順
- `MANIFEST.md` — sha256

## 再実行
```bash
bash fresh_run.sh
```
node と python3 が必要。出力は決定的（SEED=73006、未使用）。
