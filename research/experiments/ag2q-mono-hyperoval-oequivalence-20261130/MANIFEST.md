# K1485 kit — ag2q-mono-hyperoval-oequivalence-20261130

- 目的: K1481–K1484 センサス member の既知構成 (translation/Segre/Glynn/CN3)
  への Theorem 2.13 六変換による完全帰属と、census == 閉包 の精確一致の検証。
- ファイル:
  - probe_k1485.ts — seed 構成・六変換閉包・census 比較・軌道分割 (拡張 Euclid)
  - verify_k1485.ts — 独立実装 (brute-force 逆元・seed×六変換の直接照合)
  - out/probe_k1485.txt — probe 出力 (2 走 byte 同一確認済)
  - out/verify_k1485.txt — verify 出力 (12 checks ALL_OK errors=0)
  - PROOF.md — 主張・出典・軌道分割・開発バグ開示
  - fresh_run.sh — 再実行手順
- 結果: probe 6 checks / verify 12 checks ALL_OK、全 q で
  census == 六変換閉包 (missing=[] extra=[])。
- 依存: Theorem 2.13 (六単項 o-polynomial の projective equivalence) は
  Brown 講義ノート経由の外部定理として引用 (本 kit では証明しない)。
