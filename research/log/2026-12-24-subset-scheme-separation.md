# k-subset schemes と C12/C13 ギャップの解消 (新ゴール round 20 / 丸 360–362, 2026-12-24)

round 20 は 10 自然 W(E6)-集合の **k-subset schemes** を導入し、fixed-count では
分離できない C12/C13 を長さ>1 の cycle を読む k-subset 固定点数が分離することを
示した (K3094)。K3093 の「分離ギャップ」を埋める方向。

## K3094: k-subset schemes (subset_scheme_separation.py)

- 基本 W-set S の g-cycle 長 L に対し、g-不変 k-subset の数は
  **F_{S,k}(C)=[t^k]∏(1+t^L)**。k=1 は基本 π_S に一致。
- k=1..12 (max cycle length=12) を 10 schemes 全 25 類で計算:
  - k=1 は basic fingerprint (**24 distinct**, 唯一の衝突 C12=C13)。
  - **単一 F_{S,k}** の distinct は全 scheme で ≤22 (max: tri k=5 と int/flags k=9 で22)。
  - **basic fingerprint + F_{S,k} が 25 類分離 ⟺ F_{S,k}(C12)≠F_{S,k}(C13)**;
    最小 k と値 (F_k(C12),F_k(C13)):

| S | min k | (F_k(C12),F_k(C13)) | all-k union distinct |
|---|---:|---|---:|
| lines27 | 6 | (4,0) | 20 |
| ds36 | 3 | (4,0) | 24 |
| tri45 | **2** | (4,0) | 24 |
| sixers72 | 6 | (12,0) | **25** |
| int135 | 3 | (5,1) | 23 |
| skew216 | 6 | (36,0) | 23 |
| pairs351 | 3 | (5,1) | 20 |
| flags135 | 3 | (5,1) | 23 |
| sixerline432 | 6 | (72,0) | 20 |
| dsline432 | 6 | (72,0) | 20 |

  - **全 k=1..12 の union distinct = S の cycle-type 分離能**
    (K3069 distinct_counts: 20,24,24,25,23,23,20,23,20,20) と完全一致;
    ∏(1+t^L) の全係数が cycle 長多重集合を決めるため。sixers72 のみ25。
  - **power set scheme** (固定点数 2^{#cycles}): distinct 9..23; 全 scheme で
    C12/C13 を分離。
- 検証: basic24, min_k, basic+min_k, all-k=cycle-type, only sixers25,
  power_set C12/C13, single Fk≤22 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3093 と整合)。

## 検証・数値

- **869 ゲート 0 失敗** (前回 866 + SUBSET 3)、**546 テスト OK** (前回 543 + 3)。
  (最初の gate 実行で per_scheme dict の key 順序により 1 失敗 → 明示 dict 比較に修正。)
- K3094 validation エラー 0。
- 新規 K: **K3094**。
- 新規 script: `subset_scheme_separation.py`;
  出力: `output/subset_scheme_separation.{json,log}`, `output/run_round20_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **C12/C13 の表現論的理由** の続き; k-subset family でできた分離の最小 k の意味。
2. **multi-subset / ordered tuple schemes** (fixed counts of multiset subsets) の分離能。
3. torsion (Z/2)² の W-加群解釈, K3088 独立検証, Hecke 代数, 分布漸近。
4. g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `subset_scheme_separation.py`
- `output/subset_scheme_separation.{json,log}`, `output/run_round20_checks.log`
- K: `research/knowledge/items/K3094-subset-scheme-separation.md`
