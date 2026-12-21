# K1439: hyperoval 切断の統一閾値 u(S)=|H∩ℓ∞| とシャープネス (T6/T7)

K1437 T2 (u=|H∩ℓ∞| 補題・仮定 t ≥ q/2+2) の精密化。

- **T6 [PROVEN・全称]**: u(S) = hinf は t ≥ (q+2−hinf)/2 + 1 で成立。
  hinf=0 では t ≥ q/2+2 (T2 を回収)、**hinf=2 では t ≥ q/2+1 (T2 を 1 改善)**。
- **T7 [PROVEN・構成]**: t₀ = (q+2−hinf)/2 で u(S) ≥ hinf+1 が常に構成可能
  → 閾値は改善不能。K1438 T5 (hinf=0) を回収し **hinf=2 側 (K1438 残務 2) を閉鎖**。

実験: q=8/q=16 × (regular, monomial σ=8, Lunelli-Sce) × (secant hinf=2,
external hinf=0) 計 8 パート、H∖ℓ∞ の全部分集合 (計 1,312,234 subset)
を完全列挙。T6 違反ゼロ・T7 witness 全パートで u ≥ hinf+1。
LS は非正則 (円錐最大交点 8 < 17) で統計も regular と異なる独立確認。

- `probe_k1439.js` — 主実装 (Node・決定的・乱数不使用)
- `verify_k1439.py` — 独立検証器 (Python・別アルゴリズム: 方向別 secant
  バケット二重点検査・別 GF 実装・円錐テスト独立実装)
- `PROOF.md` — T6/T7 証明・帰結・限界・開示
- `out/probe_k1439.json` — 公式出力 (3 走 byte 一致)
- `fresh_run.sh` — 約 55 秒で全再現 (probe + verifier + 決定性双対)

実行: `bash fresh_run.sh`
