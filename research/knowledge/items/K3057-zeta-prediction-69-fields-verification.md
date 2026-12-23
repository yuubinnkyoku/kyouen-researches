---
id: K3057
title: "**zeta 予言の全 69 field・2484 行検証** (直接数え上げ d≤8 と整合): 69 field (q=2^d, d=1..64 + d=72,90,120,180,360) × 36 軌道 = 2484 行で、(i) class(g^d) の power map 一致、(ii) #X=q²+1+q·t_d の zeta 予言、(iii) 直線数 π=1+χ₆+χ₂₀ が保存値と全一致 (不一致 0)。**直接数え上げは q=2..256 の 8 field・288 行** (q=2 は本計算で PG(3,2) 15 点・35 直線を直接評価; 直線は F2[t] 制限多項式で判定)。q≥512 と 5 追加 field は formula-only (整合のみ, 独立でない 2196 行)。n27=#{order|d} の予言も全 69 field 一致; q=2..64 の 6 点カウントからの Newton 再構成も 36/36 一致。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "zeta prediction verified on 69 fields x 36 orbits = 2484 rows with 0 mismatches"
- "direct point counts q=2..256 (8 fields, 288 rows); q>=512 and 5 gcd-extra fields are formula-generated consistency checks"
- "direct q=2 line count must use the restriction polynomial over F2[t]; checking the three F2 points alone gives false positives (35 vs 15 for C16)"
- "n27 = number of orbits with order(g) | d matches all 69 fields; six point counts reconstruct chi_C for all 36 reps"
relations:
- type: extends
  target: K3054
  note: "L_C の zeta 予言 (N_d=q²+1+q·t_d, 直線数 π, n27) を全 tower データで検証"
- type: extends
  target: K3056
  note: "6 点カウントからの Newton 再構成 36/36 一致および q=2 direct counts"
- type: related
  target: K3015
  note: "直線数 L_d(c)=Σ_{ℓ|d}ℓc_ℓ(c) の gcd 型公式と π=1+χ6+χ20 の一致 (全 69 field)"
- type: related
  target: K3006
  note: "n27 (全 27 直線有理な軌道数) の order|d 予言と tower_summary の一致"
- type: related
  target: K3003
  note: "class(g^d) の power map 予言 (gcd(d,order)) を全 2484 行で確認"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/zeta_weil_polynomials.py
  role: solver
  note: "69 field の rows を読み、class/point/line の 3 比較 + direct/formula 分類 + q=2 直接点・直線カウント + n27 予言 + Newton 再構成"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.json
  role: data
  note: "tower_verification (n_fields 69, n_rows 2484, direct 8/288, formula_only 61/2196, mismatches 0), n27_check, point_count_reconstruction, checks 18 all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/zeta_weil_polynomials.log
  role: log
  note: "実行ログ: tower fields 69 rows 2484 | class mism 0 point mism 0 line mism 0; direct 8/288 mism 0, formula_only 61/2196 mism 0; q=2 direct mism 0; n27 mism []"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "ZETA/tower_69_fields..., ZETA/chi_from_six_point_counts..., ZETA/q2_direct... ゲート"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/opencode_zeta_ds_answer.md
  role: verifier
  note: "deepseek 独立計算: 69 fields x 36 reps で point/class/zeta mismatch 0, n27 0, Newton 0/36 (31 checks pass); q=2 は per-rep raw が無いため f2_class_keys t1 を使用"
---

## 設定

K3054/K3055 の zeta 予言を、tower の全データと照合する。
データ: q=2..2^64 の 64 field (d=1..64) + gcd 追加 5 field (d=72,90,120,180,360)
= **69 field**、各 36 F2 軌道 = **2484 行** (q=2 は f2 orbits から構築)。

各行で検証した 3 量:
1. class(g^d): F2 クラス C から gcd(d,order(C)) の power map で予言。
2. #X(F_{2^d}) = q²+1+q·t_d, t_d = 1+χ6(class(g^d)) (zeta の trace 予言)。
3. 有理直線数 = π(class(g^d)) = 1+χ6+χ20 (K3025)。

## 結果 (zeta_weil_polynomials.py)

- **全 69 field・2484 行で class / point / line の不一致 0**
  (比較数 2484×3 = 7452)。
- **直接数え上げ field は d≤8 (q=2..256) の 8 field・288 行**:
  - q=2: 36 軌道の代表三次形式を **PG(3,2) の 15 点・35 直線で直接評価**。
    点カウント・直線数とも 36/36 で予言と一致 (不一致 0)。
    - **注意 (方法)**: F2 上の直線は 3 点しか持たず、非零な binary cubic は
      3 点すべてで 0 になりうる (例 x y (x+y))。3 点だけの判定では C16 で
      35 本 (全直線) と誤カウントした。正しくは直線への制限を F2[t] の
      多項式として計算し、恒等的に零かを判定する (本 script はこちら)。
  - q=4..256 (d=2..8): tower の各 census script による直接点カウント
    (q=32/64/128/256 は C++ エンジン、q=4/8/16 は全点評価)。288 行中 0 不一致。
- **formula-only field は 61 field・2196 行** (d=9..64 の 56 field + 追加 5 field):
  保存 n_points は N=q²+1+q·t から生成されているため、不一致 0 は
  **power-map 合成・gcd 周期性・データ整合の確認**であり、zeta 公式の独立検証ではない。
  内訳: 直接 8 field/288 行、formula-only 61 field/2196 行、合計 69/2484。
- **n27 予言**: 各 field で「all 27 lines rational な軌道数」=
  #{rep : order(class(g)) | d}。69 field すべてで保存値 (tower_summary の
  `n_27_line_orbits` 64 件 + 追加 5 field の n_27_line_orbits) と一致
  (mismatches [])。q=2 で 0, d=360 で 36 など。
- **Newton 再構成**: q=2..64 (d=1..6, 全て直接 field) の 6 点カウントから
  χ_C を 36 形すべて復元 (K3056); 不一致 0/36。
- **独立計算**: opencode deepseek-v4.1-flash-free が 69 fields×36 reps で
  point/class/zeta 0 mismatch, n27 0, Newton 0/36, 31 checks all pass を報告。
  (deepseek は q=2 の per-rep raw が無いため f2_class_keys の t1 を使用;
  lead は PG(3,2) 直接評価で t1 を独立確認。)

## 検証

- ゲート `ZETA/tower_69_fields_2484_rows_...`、`ZETA/chi_from_six_point_counts_...`、
  `ZETA/q2_direct_...`、テスト `ZetaWeilPolynomialTests`。
- opencode deepseek: 独立計算で全 31 checks pass; opencode muse: 理論・文献レビュー。

## 限界

- 直接検証は characteristic 2, q≤256 のみ。q≥512 と 5 追加 field は formula-only
  で、独立な点カウントではない (muse の批判どおり「69 field 独立実験」ではない)。
- 直線数は q=2 のみ本計算の直接評価; q=4..256 の line は tower の保存値
  (K3015 の gcd 公式/π と一致)。直線の直接列挙は q=4,8,16 等の一部。
- odd q の点カウントは本プロジェクトでは未計算 (P_C(q) 公式は K3060)。
