
# Claim 0405z 2026-12-21: BAD_c/BAD_s 拡張精度スキャン（DD certified）と発火構造

- status: CLOSED (2026-12-21 0405z 同セッション末)
- session: fast lane, 0405z 2026-12-21 (単独セッション・famladder 系)
- scope: **K2758 次課題2・3** — BAD_c/BAD_s/window-cover の double-double（~106 bit）拡張精度スキャン
  j ≤ 10⁷（倍精度限界 j ~ 2×10⁶ の先へ）。全イベント（発火・near-miss・cover FAIL・UNDECIDED）は
  60 桁区間演算（decimal・Machin π）で厳密検証。DD 演算の certified 誤差境界を定式化し、
  |margin| > threshold は決定的判定・それ未満は UNDECIDED として列挙→厳密検証。
  併せて発火 j の Diophantine 構造（x_lo = α*j + c₀ の inhomogeneous 近似・連分数）分析。
- 開始時 HEAD: 401a1c72bf6be4cba413460e9e9fd6a18ba5901c
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。

- 結果: DD certified スキャン j ≤ 2×10⁷（UNDECIDED 0・決定性 2 回結果行 byte 一致）。
  BAD_c 3件不変・**BAD_s 初反例 j = 2781506**（60桁厳密・s_max 形式の初反例・
  witness (12193534, 6096767)・s = 3315261 = sForm+1）。window-cover/birth-cover
  全域成立（birth-cover min 1.246e-16・4桁タイト化・監視継続）。発火の
  Diophantine 構造（γ ≈ 0.9399・発火バンド・対数則 0.39）を同定・独立候補
  ルートで交叉検証。出版: research/experiments/badscan-dd-0405z-20261221/ +
  K2759 + K2758 追補5。
