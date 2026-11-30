# K1452 kit: delta(S) closed forms universal proof

- PROOF.md: 定理A (δ 閉形式 3 カテゴリ)・補題V 全称証明・定理C (像の二分法・
  トレース補題)・定理E (1直線あたり計数の全称証明・補題W/Y/X)・系F (K1451 §4 の
  全称昇格)・開発バグ開示。
- probe_delta_forms.py: 記号恒等式 (S1–S5) + h=1..6 全数値検証 (N1–N5)。
  125/125 PASS。out/probe_delta_forms.json。2走 byte 同一。
- verify_delta_forms.py: 独立実装 (別既約多項式・log 表演算・ガウス消去による
  対角点・別ペアの δ)・GF(4)^4 / GF(8)^3 全点評価による恒等式検査。
  15/15 ALL_OK。out/verify_delta_forms.json。2走 byte 同一。
- fresh_run.sh: 両スクリプトを 2 走実行し byte 同一性を確認。

すべて決定的・乱数不使用。再現: `bash fresh_run.sh` (要 Python 3・依存なし)。
