# K1440 kit: regular secant chart の max_u(t) 閉形式

- 目的: K1439 残務「t ≤ t₀ での u(S) の最大値 max_u(t) の一般式」のうち
  regular (conic ∪ nucleus) hyperoval × secant chart (hinf=2) を閉鎖する。
- 主張:
  - T1 [PROVEN]: 還元 u(S) = q+2 − |T+T| (正規形 (t²,t,1)、パラメータ集合 T)。
  - T2 [PROVEN]: F₂^h で min|T+T| = 2^⌈log₂ t⌉ (Kneser 帰納法 + 構成)。
  - C1 [PROVEN]: max_u(t) = q+2 − 2^⌈log₂ t⌉ (1 ≤ t ≤ q)。
- 有限検証 [EXHAUSTIVE]: q=4,8,16 secant 全部分集合、q=32 secant t ≤ 7、
  T2 は h=2,3,4 全列挙 + h=5 t ≤ 8、外部バッテリとして external chart・
  monomial σ=8・Lunelli-Sce の max_u 表 (K1439 出版 8 パートの較正含む)。
- 再現: `sh fresh_run.sh` (要 node, python3, curl)。
  probe 約 6.5 秒・verifier 約 10 秒・決定性 (2 走 byte 比較)。
- 開示: 宣言 log に記載の通り、公式出力は宣言前に取得済み (決定的・
  乱数不使用・SEED=73004 は規約継続の名目のみ)。開発バグ 2 件は PROOF.md
  §開発バグ開示の通り。

## ファイル

| file | role |
|---|---|
| probe_k1440.js | 決定的 probe (全列挙・還元検査・sumset 探索) |
| verify_k1440.py | 独立 Python 検証器 (別 GF・別ジオメトリ実装・36 checks) |
| PROOF.md | T1/T2/C1 証明・帰結・限界・バグ開示 |
| out/probe_k1440.json | 公式 probe 出力 (2 走 byte 一致) |
| out/verify_k1440.json | verifier 出力 (ALL_OK true, 36/36) |
| fresh_run.sh | 全再現スクリプト |
| MANIFEST.md | sha256 表 |
