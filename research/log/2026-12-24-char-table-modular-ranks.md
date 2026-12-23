# W(E6) 指標表の mod p rank と parity (新ゴール round 17 / 丸 354–356, 2026-12-24)

round 17 は 25×25 通常指標表の mod p rank を計算し、Brauer 理論の
rank_Fp = #p-regular classes を W(E6) で確認、K3090 の parity 現象と接続した (K3091)。

## K3091: char table modular ranks (char_table_modular_ranks.py)

| p | rank_Fp(C) | p-regular classes | left nullity | all-divisible schemes |
|---:|---:|---:|---:|---|
| 2 | **6** | 6 | 19 | sixers72, sixerline432, dsline432 |
| 3 | **12** | 12 | 13 | なし |
| 5 | **23** | 23 | 2 | なし |
| 7 | 25 | 25 | 0 | なし |
| 11 | 25 | 25 | 0 | なし |
| 13 | 25 | 25 | 0 | なし |

- rank_Fp(C) = #(order が p で割れない類) が全 6 primes で成立; row rank=col rank。
- order histogram {1:1,2:4,3:3,4:4,5:1,6:7,8:1,9:1,10:1,12:2}; 2-regular 6,
  3-regular 12, 5-regular 23。
- **全固定点数が p で割れる scheme** は p=2 でちょうど K3090 の 3 本
  (sixers72, sixerline432, dsline432); p=3,5,7,11,13 では無し。
- 各 scheme の重複度ベクトル mod p が C の left nullspace に入る ⟺ 全固定点数が
  p で割れる、を 10 schemes×6 primes で確認。
- p=2 の left nullity 19 が K3090 の parity 現象 ((Z/2)² torsion) の背景。
- 検証: rank=p-regular, expected ranks/nullities, all-divisible schemes,
  multiplicity-nullspace equivalence — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3090 の
  fingerprint-verifier 検証済みデータと整合)。

## 検証・数値

- **860 ゲート 0 失敗** (前回 857 + MODRANK 3)、**537 テスト OK** (前回 534 + 3)。
- K3091 validation エラー 0。
- 新規 K: **K3091**。
- 新規 script: `char_table_modular_ranks.py`;
  出力: `output/char_table_modular_ranks.{json,log}`, `output/run_round17_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **mod2 nullspace の明示形 / decomposition matrix**: left nullspace dim19 の basis や
   p=2 の Brauer 既約指標との関係; all-even の幾何的理由 (sixers: ±root 対)。
2. torsion (Z/2)² の W-加群解釈 (K3090) と K3087 の torsion との統一。
3. Hecke 代数全体・image 1+χ20 条件; 分布漸近の次項; g45/g20/40。
4. F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `char_table_modular_ranks.py`
- `output/char_table_modular_ranks.{json,log}`, `output/run_round17_checks.log`
- K: `research/knowledge/items/K3091-char-table-modular-ranks-brauer.md`
