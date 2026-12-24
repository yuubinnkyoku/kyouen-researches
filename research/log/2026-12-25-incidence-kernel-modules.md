# incidence atlas の kernel/cokernel の W(E6)-加群構造 (新ゴール round 56 / 丸 434–436, 2026-12-24)

round 56 は K3143 の incidence atlas と K3069 の character decomposition から、
各 B_S (27×|S|) の image/kernel/cokernel を W(E6)-加群として同定した (K3144)。

## K3144: incidence kernel modules (incidence_kernel_modules.py)

π_lines=1+χ6(row3)+χ20(row11) は multiplicity-free:
  rank21 → image=1+χ20, coker=χ6(row3);
  rank27 → image=π_lines, coker_Q=0。
kernel=π_S−image。

| S | image | kernel (rows:mult) | ker dim | coker_Q |
|---|---|---|---:|---|
| lines27 | 1+3+11 | 0 | 0 | 0 |
| ds36 | 1+11 | **row8 (15)** | 15 | **row3 (6)** |
| tri45 | 1+11 | **row13 (24)** | 24 | **row3 (6)** |
| sixers72 | 1+3+11 | **row8+row15 (15+30)** | 45 | 0 |
| int135 | 1+3+11 | **row11+row13+row20 (20+24+64)** | 108 | 0 |
| skew216 | 1+3+11 | **row8+row11+row15+row17+row20** | 189 | 0 |
| pairs351 | 1+3+11 | **1+row3+row8+3row11+row13+row15+row17+2row20** | 324 | 0 |
| flags135 | 1+3+11 | **row11+row13+row20** | 108 | 0 |
| sixerline432 | 1+3+11 | **row3+row6+row8+2row11+2row15+row17+2row20+row23** | 405 | 0 |
| dsline432 | 1+3+11 | same as sixerline432 | 405 | 0 |

- ds36: ker χ15(row8), coker χ6(row3) (integral torsion 2¹⁶ は K3143)。
- tri45: ker χ24(row13), coker χ6(row3) (SNF1²¹)。
- sixers72: ker χ15(row8)+χ30(row15); coker_Q 0 (torsion order4374)。
- flags135 = int135 kernel; sixerline432 = dsline432 kernel。
- 検証: all rank/kernel dims, ds36/tri45/sixers/int/skew/pairs kernel,
  flags=int, sixerline=dsline — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3069/K3142/K3143 と整合)。

## 検証・数値

- **980 ゲート 0 失敗** (前回 977 + KERMOD 3)、**657 テスト OK** (前回 654 + 3)。
- K3144 validation エラー 0。
- 新規 K: **K3144**。
- 新規 script: `incidence_kernel_modules.py`;
  出力: `output/incidence_kernel_modules.{json,log}`,
  `output/run_round56_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. integral torsion の W(E6)-加群構造 (ds36 2¹⁶, sixers72 order4374)。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `incidence_kernel_modules.py`
- `output/incidence_kernel_modules.{json,log}`, `output/run_round56_checks.log`
- K: `research/knowledge/items/K3144-incidence-kernel-w-module-structure.md`
