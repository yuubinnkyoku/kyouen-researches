# 120 個の k-subset scheme characters が生成する格子 (新ゴール round 25 / 丸 370–372, 2026-12-24)

round 25 は K3094 の 120 個の k-subset scheme characters を全 25 既約に分解し、
それらが Z^25 character lattice の **index 2 部分格子** を張ることを見つけた (K3100)。

## K3100: subset scheme lattice (subset_scheme_lattice.py)

- 10 schemes × k=1..12 = **120 個の F_{S,k}** を 25 既約に分解; 25×120 行列。
- **rank = 25**; support union = **全 25 既約**。
- **SNF = [1²⁴, 2]** → **index 2** 部分格子 (coker torsion Z/2)。
  - rank mod2 = **24** (nullity1); rank mod3,5,7 = 25。
- **唯一の mod2 relation**:
  R = {2,3,4,5,6,7,8,10,11,12,13,14,15,16,17,21,24} (17 irreps;
  degrees 6,6,10,15,15,15,15,20,20,24,24,30,30,60,60,80,90);
  `Σ_{i∈R} m_i(F) ≡ 0 (mod 2)` が全 120 F で成立。
- **basic 7-dim span に入る F は 120 中 11 個のみ**:
  k=1 の 10 basic π_S + **lines27 k=2**。
  lines27 の 2-subset scheme = 135 intersecting pairs + 216 skew pairs = pairs351
  (= int135+skew216; K3089) なので basic span 内。
  残り 109 個は basic span の外で rank を 25 まで拡大。
- 検証: rank25, SNF [1²⁴,2], mod p ranks, support all25, mod2 relation,
  in-basic-span 11 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3094/K3096 と整合)。

## 検証・数値

- **884 ゲート 0 失敗** (前回 881 + SSUBLAT 3)、**561 テスト OK** (前回 558 + 3)。
- K3100 validation エラー 0。
- 新規 K: **K3100**。
- 新規 script: `subset_scheme_lattice.py`;
  出力: `output/subset_scheme_lattice.{json,log}`, `output/run_round25_checks.log`。
- 注: 当初 K3099 として commit/push したが、他レーンが
  `K3099-twin-quadratic-characterization.md` を追加したため、統合時に
  **K3100 へ再採番** (自分のファイル・参照のみ更新; 他レーンの K3099 は変更せず)。
- opencode deepseek/muse は free usage limit 継続。

## 残る問い・次の方向

1. **唯一の mod2 relation R (17 irreps) の意味**; index2 torsion の generator。
2. **multi-subset / ordered tuple** schemes を含めた場合の格子; full power set の格子。
3. g の意味/37 の起源, C12/C13 の理由, torsion (Z/2)² の W-加群解釈, K3088 独立検証,
   Hecke 代数, 分布漸近, g45/g20/40, F3 拡張, E7/E8, Gassmann/分離能,
   zeta pullback, twist/H¹。

## ファイル

- `subset_scheme_lattice.py`
- `output/subset_scheme_lattice.{json,log}`, `output/run_round25_checks.log`
- K: `research/knowledge/items/K3100-subset-scheme-character-lattice-index2.md`
