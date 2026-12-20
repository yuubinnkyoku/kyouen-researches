# Claim: 2145z fjepminus — F_j ep− 生涯構造・死の閉形式・transit の正体 (open problem 3, fast lane s11)

## Status: OPEN → CLOSED (2026-12-20T21:55Z)

成果確定。2 コミット構成 (kit + claim OPEN 76ef4788 → K2749 + K2748
relation + log 追補⑤ + 本クローズ)。

## 確定した成果

**定理（COMPUTED・恒等式は PROVED）**: F_j の ep− 生涯は
- ep+ と同じエピソード梯子構造（debut cluster → s-ladder → linger）を
  持ち、linger member は r = j+2（ep+ の r=j+1 の1つ上）。
- **F_j ep− は死ぬ**: 死の閉形式 k_death(j) ~ π(4j²+13j+8)/4+3/4
  [ASYMPTOTIC]・実測 12/12 ±0.5（j=1..12: 20, 40, 66, 98, 137, 181, 232,
  290, 353, 423, 500, 582・j=9..12 は予言→走査で的中）。
  死後は全家走査で条件付き member ゼロ（j=3: k=67..300・j=5: k=138..300）。
  ep+ r=j+1 の永久性（K2748 PROVED）と対照的。
- **transit の正体**: ep+ s=2 エピソード終端+1 = ep− linger 開始が
  j=1..12 で 12/12 CONTIGUOUS。root が共有境界 π/(4k−4) を ep+ 窓から
  ep− 窓へ横切る。追補④の k_off(j,2) と k_death は同一 member (r=j+2)
  の root の両窓端交叉 — s=2 member の生涯が「ep+ エピソード →
  transit → ep− linger → 死」と1本で繋がった。
- **恒等式 [PROVED・機械照合]**: ep− θ_lo について
  h_r(θ_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)−sin((4j+5)u/2)−cos(2u)−sin(2u)+sin(3u/2)−cos(3u/2)
  （u = π/(4k−3)・1.44e-15）。共有境界 π/(4k−4) では両 box が 2cos w
  に一致し ep− θ_hi 値 = ep+ θ_lo 値（4.44e-16・同一評価点）。

## エピステミック状態

恒等式は PROVED。死・transit・死後の空は有限走査検証（12/12・全家
スポットチェック）で普遍証明ではない。k_death は2次漸近。右腕 member
(r≈k−c) は観察のみ。j=0 は異常構造（open）。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・repo checkout なし。

## Artifacts

- research/experiments/fjladder-2125z-20261220/ (fjepminus.js, fjepminus2.js, outputs×2, README addendum 5)
- research/knowledge/items/K2749-fjepminus.md (新規・status: computed)
- research/knowledge/items/K2748-fjladder.md (related relation → K2749・未解決③クローズ)
- research/log/2026-12-20-fjladder-2125z.md (追補⑤)
