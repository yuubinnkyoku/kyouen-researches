# c3-proof-0110z-20261219 — 定理 C3（k=3 failure）の全称機械証明

高速レーン 0110z（2026-12-19）。前段 k3-prelim-0010z の予想 C3 を
全称機械証明により定理へ昇格。さらに k=3 の W(t), D(t) の完全な
区分多項式地図（14 区分・13 無理境界）を確定し、前段の float 地図の
2.414977 境界がアーティファクトだったことを訂正。

## 内容

- `proof.md` — 定理の主張・主張表・境界認証・証明構造（Step 0–8）・エピステミック状態
- `scripts/poly.py` — 分数係数多項式機械（Sturm 根分離・k3-prelim kit と同一・無変更）
- `scripts/c3core.py` — 証明コア（符号つき 14 点モデル・2002 部分集合ビットマスク検査・原子・セル構成・発見）
- `scripts/c3run.py` — ドライバー（主張発見 → 境界認証 → 全検証 → 最終認証）
- `scripts/indep.py` — 独立整合チェック（ランダム有理 249 点・seed 20261219）
- `outputs/c3run_report.json` — 実行報告（主張・zone・違反 0・有理 BP 0・sweep 0 不一致）
- `outputs/run-log.txt` — 全実行ログ（決定的・末尾 PROOF COMPLETE）
- `outputs/indep_check.json` — 独立チェック結果（249/249・0 bad）

## 再現

```sh
python3 scripts/c3run.py   # 8.3 秒・PROOF COMPLETE
python3 scripts/indep.py   # 249 点・0 bad
```

標準ライブラリのみ（Python 3・fractions/itertools/json）。

## 結果の要約

- failure (D = W) ⟺ t = A/B ∈ (α, β)、α = 1.342923082…（quintic
  t⁵+6t⁴+2t³−20t²+t+6 の唯一根）、β = √(1+2√3/3) = 1.467889825…。
  failure 上 W = D = 2max(x₂, |x₃|)。全有理 t > 1（= 全 k=3 ユニット）で成立。
- W(t), D(t) の完全地図: 14 区分（表は proof.md）。境界 13 個はすべて
  無理数（Sturm 認証・有理根なし）。有理ブレークポイントは 0 個。
- 前段 float 地図の訂正: 2.414977 境界は x₁+x₃^s と真の D 多項式の差
  4t(t²−2t−1)²（1+√2 に二重根）による相対誤差アーティファクト。

## ステータス

- すべての検証は厳密（整数/Fraction・決定的・byte-identical 再実行）。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費・11×11 空盤 UNKNOWN 不変・Lean 形式化は未実施。
