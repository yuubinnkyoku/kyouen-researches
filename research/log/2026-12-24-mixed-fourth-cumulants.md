# mixed fourth cumulants の全正値性 (新ゴール round 44 / 丸 408–410, 2026-12-24)

round 44 は K3121 の mixed third cumulants を mixed fourth cumulants (715 通り)
に拡張し、Haar・q=2 両方で全て厳密に正であることを確認した (K3123)。

## K3123: fourth cumulants (fourth_cumulants.py)

- 全 **715** mixed fourth cumulants
  `κ(X_a,X_b,X_c,X_d)=Σ_{π partitions} (|π|−1)!(−1)^{|π|−1}∏_{B∈π}E[∏_{i∈B}X_i]`
  を exact Fraction で計算 (S≤T≤U≤V; Haar/q2)。
- **Haar**: 715 positive, 0 zero, 0 negative; **min=57, max=811530**。
- **q=2**: 715 positive, 0 zero, 0 negative; **min=1561/256≈6.0977,
  max=3248251/128≈25377**。
- single κ4 (S^4) は K3121 の Haar κ4 と一致。
- K3121 (third) と合わせて、**1–4 次の全 joint cumulants (single/mixed) が
  Haar/q2 で正**。
- 検証: counts715 both, all positive both, no zero/negative, single κ4 expected
  — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3121/K3085 と整合)。

## 検証・数値

- **941 ゲート 0 失敗** (前回 938 + CUMUL4 3)、**618 テスト OK** (前回 615 + 3)。
- K3123 validation エラー 0。
- 新規 K: **K3123**。
- 新規 script: `fourth_cumulants.py`;
  出力: `output/fourth_cumulants.{json,log}`, `output/run_round44_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. 1–4 次 cumulants 全正値性の一般証明; 5 次以上。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `fourth_cumulants.py`
- `output/fourth_cumulants.{json,log}`, `output/run_round44_checks.log`
- K: `research/knowledge/items/K3123-mixed-fourth-cumulants-positivity.md`
