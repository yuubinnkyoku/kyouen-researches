# Coxeter / Coxeter² / regular order-9 の作用プロファイル (新ゴール round 45 / 丸 410–412, 2026-12-24)

round 45 は K3122 の C13=Coxeter, C12=Coxeter², C14=regular order9 の
10 集合への cyclic action / orbit 分解を整理した (K3124)。

## K3124: Coxeter action profiles (coxeter_action_profiles.py)

- **C13 (order12)**: lines 12²3 → orbit3; ds 12²6²→4; tri 12²6²4²1→7;
  sixers 12⁶→6; int 12^10 6²3→13; skew 12¹⁸→18; pairs 12^28 6²3→31;
  flags 同13; sixerline/dsline 12³⁶→36。
- **C12=C13²**: orbit counts 5,8,13,12,25,36,61,25,72,72;
  cycle type は C13 の cyclewise square と一致。
- **C14 (regular order9)**: **tri45 を除く全9 sets で全 cycle 長9**:
  lines 9³ (3), ds 9⁴ (4), sixers 9⁸ (8), int 9¹⁵ (15), skew 9²⁴ (24),
  pairs 9³⁹ (39), flags 9¹⁵ (15), sixerline/dsline 9⁴⁸ (48)。
  **tri45 のみ 9⁴3³** (orbit7) — C14³=C11 が tri45 に9点固定 (3-cycles 3本)。
- **C13 と C14 は lines27 (3), ds36 (4), tri45 (7) で同じ orbit 数**。
- 検証: C13 lines/sixers/sixerline/tri, C14 all-9-except-tri45, lines9³,
  same orbit counts, C12 orbits, C12=square — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3122 と整合)。

## 検証・数値

- **944 ゲート 0 失敗** (前回 941 + COXPROF 3)、**621 テスト OK** (前回 618 + 3)。
- K3124 validation エラー 0。
- 新規 K: **K3124**。
- 新規 script: `coxeter_action_profiles.py`;
  出力: `output/coxeter_action_profiles.{json,log}`,
  `output/run_round45_checks.log`。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. C14 regular 要素 / Coxeter orbit 分解の幾何的応用。
2. 11 incidence maps が生成する Hecke 部分代数; 中心 idempotents の V 上行列。
3. exterior/symmetric lattice 不変性の理由, g の意味/37 の起源, C12/C13 の理由。
4. torsion (Z/2)² の W-加群解釈, K3088 独立検証, 分布漸近, g45/g20/40,
   F3 拡張, E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `coxeter_action_profiles.py`
- `output/coxeter_action_profiles.{json,log}`, `output/run_round45_checks.log`
- K: `research/knowledge/items/K3124-coxeter-regular-action-profiles.md`
