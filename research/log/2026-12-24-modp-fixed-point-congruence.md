# mod-p fixed-point congruence と p-regular part (新ゴール round 18 / 丸 356–358, 2026-12-24)

round 18 は permutation character の **mod-p fixed-point congruence**
`π_S(g) ≡ π_S(g_{p'}) mod p` を証明・検証し、10 自然 W(E6)-集合の mod-p
fingerprint が p-regular part のみに依存することを示した (K3092)。
K3090/K3091 の parity / p-regular class 現象の統一的説明。

## K3092: mod-p fixed-point congruence (modp_fixed_point_congruence.py)

- Lemma: g=su (s p-element, u p'-element, commute) ⇒ Fix(g)=Fix(u)^s;
  p-group s の作用で |Fix(g)|≡|Fix(u)| mod p。
  すなわち any permutation character で `π_S(g)≡π_S(g_{p'}) mod p`
  (g_{p'}=g^{p^a}, p^a∥ord(g))。
- W(E6) の 25 類 × 10 集合 × p=2,3,5,7,11,13 で **例外 0**。
- mod-p fingerprint row は p-regular part の類 (fiber) 上で一定;
  fiber 数 = #p-regular classes; distinct rows:

| p | fibers | distinct mod-p rows | p-regular collisions |
|---:|---:|---:|---|
| 2 | 6 | **6** | なし |
| 3 | 12 | **11** | C3, C4 |
| 5 | 23 | **22** | C12, C13 |
| 7 | 25 | **24** | C12, C13 |
| 11 | 25 | **24** | C12, C13 |
| 13 | 25 | **24** | C12, C13 |

- p=2: mod2 row はちょうど 2-regular classes 6 個を復元。
- **Z 上**: fixed-count 行 (10 π_S tuple) は **24 値**; 衝突は **C12=C13** のみ。
  - C12 (order6, trace2, size720) と C13 (order12, trace0, size4320) は
    10 π_S 全一致 (tri45=1 のみ、他0)。
  - しかし cycle type は 25 類分離 (sixers: C12=[6^12], C13=[12^6] で異なる;
    K3069 の sixers 25/25 separation)。**fixed-count fingerprint (24/25) と
    cycle-type separation (25/25) は別**。
- 検証: congruence 0 exceptions, fibers constant, distinct rows, p-regular
  collisions, Z 24/C12C13, sixers ct 25 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact; K3090/K3091 検証済みデータと整合)。

## 検証・数値

- **863 ゲート 0 失敗** (前回 860 + MODCONG 3)、**540 テスト OK** (前回 537 + 3)。
- K3092 validation エラー 0。
- 新規 K: **K3092**。
- 新規 script: `modp_fixed_point_congruence.py`;
  出力: `output/modp_fixed_point_congruence.{json,log}`,
  `output/run_round18_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **C12=C13 の fixed-count 一致の表現論的解釈** (cycle type は違うが 10 π_S が同じ)。
2. p-regular part の fiber 構造と K3091 の left nullspace / decomposition matrix。
3. torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数, 分布漸近。
4. g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `modp_fixed_point_congruence.py`
- `output/modp_fixed_point_congruence.{json,log}`, `output/run_round18_checks.log`
- K: `research/knowledge/items/K3092-modp-fixed-point-congruence-p-regular-parts.md`
