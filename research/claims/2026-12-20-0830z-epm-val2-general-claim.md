# 2026-12-20 0830z claim: GEN-EPM-COND — 偶数 s の 7 形式族 ep− 窓内分類の全称決定 (手証明 T1–T7) (fast lane s11)

## Status: CLOSED

本 claim と closure (K2710 item・kit・log) を同一コミットで出版する (claim→結果→閉鎖が単一アトミックコミット)。

## Scope

K2685 (QG・ep− 窓定義)・K2701 (座標-原子同一性)・K2704 (t₀ 縮退・値 2 族) に基づき、7 形式族 {+f_{s+1}, +2f_s, +f_s+g_s, +2, +g_{s+1}, +g4+f_{s−2}, +2g_s} の box (g₂+g_{s+2}) に対する ep− 窓内挙動を、偶数 s について手証明で全称決定する (T1–T7・系)。K2706 (GEN-2GS) の ep− 半分 (+2f_s) を T2 で解決し、ep+ 残存仮説 (+2g_s 条件付き) を T7 で否定する。有限実験 (genfs1 s≤16) は定理の有限側と自家検証のみに使用し、全称主張は手証明で支える。

## 手法

- 端点閉形式: t₀ 側は値 2 族 h(t₀) = 4sin²(π/(2s)) (K2704 機構)、F6 は h₆(t₀) = 2sin(π/(2s))(cos(3π/(2s))−sin(3π/(2s)))。t₂ 側は u = π/(4s+2)) の三角閉形式。
- 単調性: sin+cos ≥ 1 型の明示的界 (h₁′ ≥ 2s、h₂′ ≥ 3s、h₃′ ≥ s、h₄′ ≥ s、h₆′ ≥ 2s−6 (s≥4)、h₇′ < 0 (s≥12、境界 −9847/2352 < 0))。
- 端点符号: Taylor 片側界の集約 → 8 個の厳密分数 (157/50 < π < 22/7、BigInt 分数で機械検証)。
- 機械検証 3 層: genfs1.js (s∈[2,16] Sturm 完全分類・10¹⁵ bracket・値 2 族列挙、決定性 2 回)、proofcheck.js (s≤400 dense + B1–B9 ℚ 厳密)、exactbounds.js (8 分数)。

## Epistemic status

- [PROVED] T1–T7・系は全称定理 (手証明)。有限側 (T1 s∈{2,4}、T2 s=2、T3/T4 s≤8、T7 s≤10 の never) は genfs1.js の Sturm 完全分類で閉じる (有限全称)。
- 交叉順予想 (+2f_s < +f_{s+1} < +f_s+g_s < +2) は未証明 (s∈{10,12,14,16} で機械支持)。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py / build.py は repo checkout なしのため未実施 (慣例開示)。
- サンドボックスリセット (~0830z) 後の独立再実装による再現検証を実施 (README.md の provenance 参照)。

## Notes

- K2710 として出版 (K2708 = S14-PRESCAN・K2709 = S16-PRESCAN は並走セッションが使用済みのため空き番号を確認の上採番)。
- K2708 の +f14+1 cross ∈ (9, 9.05) は本項の T1 s=14 bracket (9.003430101766881…) と一致する独立検証。
- 0730z s=14 formscan claim (task 12、並走 OPEN) の 612 形式宇宙には本 7 形式が含まれ、着地すれば s=14 行の更なる独立検証になる。
