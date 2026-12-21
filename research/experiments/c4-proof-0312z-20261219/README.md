# c4-proof-0312z-20261219 — 定理 C4（k=4 failure）の全称機械証明

高速レーン 0312z（2026-12-19）。前段 k4-prelim-0130z（K2649）の予想 C4 を
全称機械証明により定理へ昇格。k=4 の W(t), D(t) の完全な区分多項式地図
（31 ピース・30 無理境界・有理ブレークポイント 0）を確定し、
failure 領域が (1, β₄] ∪ [γ₄, δ₄]（ℝ 上は閉・境界で tie）であることを
全称で証明。K2649 の float 2 点（β₄・σ₄）を訂正。

## 内容

- `proof.md` — 定理の主張（ℝ 版・ℚ 版・整数判定式）・境界表・証明構造・
  エピステミック状態
- `scripts/poly.py` — 分数係数多項式機械（Sturm 根分離・c3-proof kit と同一・無変更）
- `scripts/c4core.py` — 証明コア（符号つき 14 点モデル・22 点全集合の
  5 点部分集合全列挙・原子・拡張パス）
- `scripts/c4run.py` — ウォークドライバー（主張発見 → walk-state.json）
- `scripts/c4verify.py` — 拡張パス検証（gap 根排除つき・verify-report.json）
- `scripts/calibrate.py` — モデル brute vs 整数 T4a brute の calibration（33 点）
- `scripts/k4map_shim.py` — K2649 k4map の isfail/WD 再利用 shim
- `scripts/bndcheck.py` — 境界同定の独立監査（7 構造境界の因子分解・
  zone 内根・K2649 交差多項式一致・BNDCHECK OK）
- `outputs/walk-state.json` — 31 ピース・30 境界の機械可読主張
- `outputs/walk-log.txt` — ウォークログ
- `outputs/verify-report.json` — 検証報告（全 assertion PASS・決定的）
- `outputs/verify-report.txt` — 人間可読検証報告
- `outputs/calibrate-log.txt` — 33/33 のログ
- `outputs/bndcheck-log.txt` — 独立監査ログ（BNDCHECK OK）

## 再現

```sh
python3 scripts/c4run.py       # 50.8 秒 → walk-state.json
python3 scripts/c4verify.py    # 33.5 秒 → verify-report.json
python3 scripts/calibrate.py   # 数秒（33/33）
python3 scripts/bndcheck.py    # 数秒（BNDCHECK OK）
```

標準ライブラリのみ（Python 3・fractions/itertools/json）。

## 結果の要約

- failure (D = W) ⟺ t ∈ (1, β₄] ∪ [γ₄, δ₄]（ℝ 上は閉区間・境界点は tie）。
  β₄ = 1.1388902644450947…（9t⁶−53t⁴+59t²−7 の (1,2) 唯一根）、
  γ₄ = 2.039507733308…（5t⁴−22t²+5 の正根）、
  δ₄ = 2.135779205070…（t⁴−5t²+2 の (2,3) 唯一根）。
  有理 t では境界は無理数なので ℚ 版は (1, β₄) ∪ (γ₄, δ₄) となり、
  K2649 の整数判定式 (P > 0 ∧ Q < 0) ∨ (Q > 0 ∧ R < 0) と厳密に同値。
- failure 上の値: (1, β₄) と (γ₄, σ₄) で W = D = 2|x₄|、(σ₄, δ₄) で
  W = D = 2x₃（σ₄ = 2.0765213965723364… は |x₃| = |x₄| 交代点・7t⁶−35t⁴+21t²−1
  の (2,3) 唯一根）。勝者 {0, ±x₂, ±x₄}（区間 1）・{0, ±x₃, ±x₄}（区間 2）。
- W/D 完全地図: 31 ピース・境界 30 個はすべて無理数（Sturm 認証・有理根 0）。
  構造境界: √3・1+√2・2+√3 が k=3 と共通の境界として再出現
  （rung パラメータ多項式の因子構造に由来）。
- K2649 訂正: β₄ float 1.138890264606 → 1.1388902644450947、
  σ₄ float ≈2.0768 → 2.0765213965723364（多項式定義は不変）。
- 検証: calibrate 33/33・Farey sweep 1074 点 0 不一致（piece map vs brute vs
  整数判定式の三重一致）・決定性（fresh 2 回 byte 一致）・OVERLAPS 監査空・
  bndcheck 独立監査 OK。

## ステータス

- すべての検証は厳密（整数/Fraction・決定的・byte-identical 再実行）。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費・11×11 空盤 UNKNOWN 不変・Lean 形式化は未実施。
