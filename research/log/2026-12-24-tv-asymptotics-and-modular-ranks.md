# TV 漸近展開と incidence の modular ranks (新ゴール round 14 / 丸 348–350, 2026-12-24)

round 14 は (A) 配置点数分布の TV 距離の**厳密な 1/q 漸近展開** (K3088) と
(B) K3087 の SNF に対する **modular ranks** の追加 (同 K3087) を行った。

## K3088: TV to Haar の厳密漸近展開 (tv_asymptotics.py)

K3085 の分布 `P(X_S=k;q)=Σ_{j=0}^4 c_j(k)q^{-j}` から、各 k について最初の非零
c_j (j≥1) の符号を s_k とし

    TV_S(q)=Σ_{m=1}^4 D_m q^{-m},  D_m=(1/2)Σ_k s_k c_m(k).

- **TV の 4 次多項式は全 24 q (2..128) で stored TV と完全一致** (mismatches 0)。
- **D1 (leading constant)**:
  lines 1/16; ds 229/864; tri 79/864; sixers 895/3456; int/flags 43/288;
  skew 511/3456; pairs 5/32; sixerline/dsline 259/3456。
  (最大 ds≈.265, sixers≈.259; 最小 lines .0625, sixerline≈.0749)
- D2: lines 13/80; ds 3/32; tri 1/32; sixers 1/640; int/flags 1/32;
  skew 13/128; pairs 3/32; sixerline 1/128。
- D3/D4 は JSON (例 lines −7/432,−1/8; sixers −125/10368,−35/1728;
  pairs 121/864,0)。
- **q に依らない確率値**: **skew216 の X=1**, **pairs351 の X=6**
  (c1=c2=c3=c4=0; TV に寄与しない)。
- **c1=0 の値** (leading が q^{-2} 以下): lines {2,9}; tri {2,3,6}; int/flags {2,18};
  skew {18}; pairs {4,36}; sixerline {2,36}。
- flags=int, sixerline=dsline の対称性も継続。
- 独立 DSH subagent 再計算は未依頼 (分布は K3085 dist-verifier が検証済み;
  TV 多項式は 24 q で exact 一致することを script 内 check)。

## K3087 addendum: modular ranks (incidence_snf.py 拡張)

- p=2,3,5,7,11,13 の rank mod p を計算し JSON に追加。
  - L→DS: r2=6, r3=21; S→L: r2=26, r3=21; S→P: r2=20, r3=15;
    P→DS: **r2=0**, r3=15; others rank_Q for all p.
  - **P→DS overlap matrix は全エントリ偶数** (`all_entries_even=True`) → mod2 rank 0。
  - **rank drop rank_Q − rank_Fp = p で割り切れる invariant factors の数** が
    全 11 maps・6 primes で一致 (modular rank consistency)。
  - p=5,7,11,13 は全 map で rank_Q (torsion は 2,3 のみ)。
- gate `SNF/modular_ranks_2_3_5_7_11_13_and_even_P_to_DS` 追加; test 追加。

## 検証・数値

- **851 ゲート 0 失敗** (前回 847 + SNF modular 1 + TVASYM 3)、
  **528 テスト OK** (前回 524 + SNF modular 1 + TVASYM 3)。
- K3087/K3088 validation エラー 0。
- 新規 K: **K3088**; K3087 更新 (modular ranks)。
- 新規 script: `tv_asymptotics.py`; 更新: `incidence_snf.py`;
  出力: `output/tv_asymptotics.{json,log}`, `output/incidence_snf.{json,log}` 更新,
  `output/run_round14_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は前 round の DSH 資産
  (K3087 snf-verifier) を利用; K3088 は lead exact 計算。

## 残る問い・次の方向

1. **K3088 の独立検証** と constant-value の値の解釈 (skew X=1, pairs X=6 の確率)。
2. **torsion の構造的解釈** (K3087): E6 lattice / representation lattices。
3. **modular representation**: P→DS が mod2 で 0 になる幾何的理由 (all overlaps even)。
4. Hecke 代数全体・image 1+χ20 条件, 分布漸近の次項, g45/g20/40, F3 拡張,
   E7/E8, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `tv_asymptotics.py`, `incidence_snf.py` (updated)
- `output/tv_asymptotics.{json,log}`, `output/incidence_snf.{json,log}` (updated),
  `output/run_round14_checks.log`
- K: `research/knowledge/items/K3088-tv-haar-asymptotics.md`,
  `research/knowledge/items/K3087-incidence-snf-cokernel-torsion.md` (updated)
