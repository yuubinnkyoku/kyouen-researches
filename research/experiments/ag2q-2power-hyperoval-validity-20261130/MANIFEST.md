# MANIFEST: ag2q-2power-hyperoval-validity-20261130 (K1459)

- `PROOF.md` — 定理V (M_{2^i} hyperoval ⟺ gcd(i,h)=1)・定理T
  (共線3点組 = q(q−1)(2^g−2)/6)・系L (ν=0 直線族) の証明、K1458 観察表の
  全行の説明、K1458 item 本文の誤記 (q16d8) の erratum、開発バグ開示。
- `probe_k1459.py` — 主実装。固定既約多項式表 + carry-less q×q 乗法表、
  全 C(q+2,3) 列挙。9/9 PASS。2走 byte 同一
  (out sha256 `89194ebfd81efcedfdc96be40f10dcde8e1d9810bae7b822a1831ad12f7fcc58`)。
- `verify_k1459.py` — 独立実装。探索第 2 既約多項式 + log/exp 表 + 探索原始元、
  行列式を使わない直線交点計数。8/8 ALL_OK。2走 byte 同一
  (out sha256 `805503740520e8b9acb4a48a31a0746f64e16753013d922a546f27e20132dc11`)。
- `fresh_run.sh` — 両スクリプトの再生成と sha 表示。
- `out/probe_k1459.json`, `out/verify_k1459.json` — 実行ログ。

再現: `sh fresh_run.sh` (Python 3 のみ、依存なし。probe ~40s・verify ~60s)。
