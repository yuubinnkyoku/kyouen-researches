# K1453 kit: 五角形の対角線共点定理 (pentagon diagonal lines concurrent at conic nucleus)

- PROOF.md: 定理P・補題N1/N2/N3/D'・系H (hyperoval 5-subset の閉形式)・系D6 の完全証明と開発バグ7件の開示
- probe_pentagon.py: 主実装 (18 checks PASS・2走 byte 同一 out sha256 6bef7e97738c5b71b815e64f3dc5486051f1b27063e49c0e28a7ead19cd136da)
- verify_pentagon.py: 独立実装 (log表GF・別既約多項式・pencil conic・10 checks ALL_OK・out sha256 7ee2abb63c0d8ac8b5bfa42304434bb6ca8e68b4cb0e2be92ed67a93c13547ce)
- fresh_run.sh: 両スクリプトの連続実行
- out/probe_pentagon.json / out/probe_pentagon.sha: probe 実行ログ
- out/verify_pentagon.json / out/verify_pentagon.sha: verify 実行ログ

再現: sh fresh_run.sh (Python 3 標準ライブラリのみ・決定的・約3分)

訂正 (2026-11-30): 本 kit に対応する knowledge item は id 番号の衝突
(並走実行の K1453 monomial item) により **K1454** として出版
(items/K1454-pentagon-diagonal-nucleus-concurrency.md)。
