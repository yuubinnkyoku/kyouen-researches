# K1486 kit — ag2q-mono-hyperoval-even-h-orbit-structure-20261130

- 目的: 偶数 h (4..30) の translation 2^i 六変換軌道構造の検証と
  member 総数公式 N(h) = 3 + 6(φ(h)/2 − 1) の確定。
- ファイル:
  - probe_k1486.ts — 軌道 merge/disjoint/size 判定 (反復拡張 Euclid)
  - verify_k1486.ts — 独立実装 (再帰拡張 Euclid・六変換直接適用・2 べき要素精確性)
  - out/probe_k1486.txt / out/verify_k1486.txt — 出力 (2 走 byte 同一 / ALL_OK)
  - PROOF.md / fresh_run.sh
- 結果: probe 70 group checks・verify 120 checks ALL_OK、h=4..30 全偶数で
  0 fails。h=12 で census 9 指数 (orbit(32) 由来 6 指数) の予測を生成。
- 関連: K1485 (軌道帰属)・K1481–K1484 (h≤10 センサス)。
