# C12/C13 separation gap — fixed counts は一致するが cycle types は異なる (新ゴール round 19 / 丸 358–360, 2026-12-24)

round 19 は K3092 で残った「C12=C13 の fixed-count 一致」を詳しく調べた (K3093)。
10 個の π_S は C12,C13 で全て一致するが、**全 10 schemes の cycle type は両者を区別**し、
character column 差 δ は全 multiplicity vector と直交する。

## K3093: C12/C13 separation gap (c12_c13_separation.py)

- **π_S(C12)=π_S(C13) が全 10 schemes** (共通値: tri45=1, 他0)。
- **cycle type は全 10 schemes で C12≠C13**:
  lines [6⁴3] vs [12²3]; sixers [6¹²] vs [12⁶]; tri [6⁴3⁴2⁴1] vs [12²6²4²1]; 等。
  ⇒ **cycle-type 分離 (25/25) は fixed-count 分離 (24/25) より強い**。
  C12/C13 は「全 fixed-count が一致するのに cycle type が違う」唯一のペア。
- **δ_i=χ_i(C12)−χ_i(C13)**:
  - **gcd(δ)=2** (全 25 成分偶数; K3090 parity と整合)。
  - **18/25 成分が非零** (±2 が多く、row18 のみ −4); 0 は7成分。
  - **全 10 multiplicity vector m_S と直交**: Σ_i m_S[i]δ_i=0 (各 S で0)。
    δ は m_S の張る 7 次元空間の直交補空間 (dim18) に属する。
- **対照: mod3 collision C3/C4** (K3092):
  - π_S(C3)−π_S(C4) は ds,tri,int,pairs,flags で **12**、他0
    ⇒ mod2,3,4,6,12 で一致 (exact equality ではない: π 差12)。
  - character column 差 χ(C3)−χ(C4) の gcd は **4** (3ではない)
    ⇒ mod3 collision は column mod3 ではなく fixed-count 差が12の倍数による。
  - C12=C13 (exact equality, δ even) とは別種。
- 検証: π equal, 10 ct differ, δ gcd2, orthogonality 0, nonzero18, C3/C4 diff
  pattern, column gcd4, mult rank7/dim18 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3090-3092 データと整合)。

## 検証・数値

- **866 ゲート 0 失敗** (前回 863 + C12C13 3)、**543 テスト OK** (前回 540 + 3)。
- K3093 validation エラー 0。
- 新規 K: **K3093**。
- 新規 script: `c12_c13_separation.py`;
  出力: `output/c12_c13_separation.{json,log}`, `output/run_round19_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **C12/C13 の表現論的・幾何的理由**: なぜ全 10 π_S が一致するか; δ の直交補空間
   の意味; 2-regular part と同じ? (C12,C13 の 2'-part は同じか要確認)。
2. **C3/C4 の mod3 collision** の一般パターン; decomposition matrix。
3. torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数, 分布漸近。
4. g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `c12_c13_separation.py`
- `output/c12_c13_separation.{json,log}`, `output/run_round19_checks.log`
- K: `research/knowledge/items/K3093-c12-c13-separation-gap.md`
