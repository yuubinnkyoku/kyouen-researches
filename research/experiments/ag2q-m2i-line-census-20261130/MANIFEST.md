# MANIFEST: ag2q-m2i-line-census-20261130 (K1460)

- `PROOF.md` — 補題F (φ_u の一律繊維)・定理M (完全直線センサス: 交点数は
  0/1/2/2^g のみで 3..2^g−1 点直線は不存在)・定理T 第2証明・g=1 の
  0/2 点性 (secant = C(q+2,2))・K1459 PROOF §11(b) 誤記の訂正・開発バグ開示。
- `probe_k1460.py` — 主実装 5/5 PASS。2走 byte 同一
  (out sha256 `27df301a6e0c0c3f85b28e149afd0128544a8d770c784bfe850f0891dcfd105b`)。
- `verify_k1460.py` — 独立実装 4/4 ALL_OK (探索第 2 既約多項式・log/exp 表・
  全射影直線正規化列挙によるセンサス)。2走 byte 同一
  (out sha256 `07af803b775e291d4ac0e41c313da1c5546899de66595738100a1de3519763f2`)。
- `fresh_run.sh` — 両スクリプトの再生成と sha 表示 (~5s)。
- `out/probe_k1460.json`, `out/verify_k1460.json` — 実行ログ。

再現: `sh fresh_run.sh` (Python 3 のみ、依存なし)。
