---
id: K3077
title: "**配置点数の完全分布**: 10 自然 W(E6)-集合の X_S=π_S(Frobenius) について、全値 k の確率 P(X_S=k;q)=Σ_{C:π_S(C)=k}|C|P_C(q)/(51840q⁴) を u=1/q の 4 次多項式として厳密計算。support 数 = lines 9, ds 10, tri 12, sixers 7, int 12, skew 9, pairs 11, flags 12, sixerline 8, dsline 8; **P(X=0)**: q=2 vs Haar = 19/45 vs 371/810 (lines), 121/192 vs 1183/2592 (ds), 289/720 vs 19/45 (tri), 9079/11520 vs 34469/51840 (sixers), 449/720 vs 271/405 (int/flags), 1631/2304 vs 6385/10368 (skew), 121/288 vs 143/324 (pairs), 4787/5760 vs 43049/51840 (sixerline/dsline). TV distance q=2: lines .062, sixerline .030, ds .174 等; q=128 では全 < .003。**Haar 3次/4次モーメント**: lines (15,116), ds (16,152), tri (17,198), sixers (55,1345), int (173,10043), skew (474,56546), pairs (2252,411921), sixerline (3066,825516)。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "exact distributions of X_S = #S(F_q) over all smooth cubic surfaces over F_q for 10 natural W(E6)-sets"
- "support sizes 9,10,12,7,12,9,11,12,8,8 for lines, ds, tri, sixers, int, skew, pairs, flags, sixerline, dsline"
- "P(X=0) polynomials; TV distance to Haar at q=2..128; Haar moments E[X^3], E[X^4]"
- "flags135 and int135 have same distribution; sixerline432 and dsline432 have same distribution"
relations:
- type: extends
  target: K3070
  note: "平均・2次モーメントを全次数・全分布に拡張; Haar moments 1,2 は K3070 と一致"
- type: extends
  target: K3065
  note: "4 集合の配置点数統計を 10 集合の完全分布に拡張"
- type: related
  target: K3069
  note: "π_S(C) と char 分解; support は 10 集合の fixed counts"
- type: related
  target: K3073
  note: "base-change mean M_d は分布の first moment の d 版; 本項目は q ごとの全分布"
- type: related
  target: K3059
  note: "trace moments E[t^k] の配置点数分布版"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/config_point_distributions.py
  role: solver
  note: "全値 k の確率多項式 (u⁰..u⁴), support, P(X=0), q=2 vs 36-orbit census, Haar/q2 moments 1..4, TV 24 q を Fraction で計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_point_distributions.json
  role: data
  note: "per_scheme 10 (values, distribution_coeffs, haar_probabilities, q2_probabilities, zero_prob_coeffs, moments_1_to_4, tv_to_haar), checks, q2 support"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/config_point_distributions.log
  role: log
  note: "実行ログ: support, P0(q2)/P0(Haar), TV(q2,q4,q8,q128), m3H,m4H"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "CFGDIST/* 3 ゲート (実装済み)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_config_point_distributions.py
  role: verifier
  note: "DSH subagent dist-verifier の独立再計算 script"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_dist_verify_result.json
  role: verifier
  note: "dist-verifier の独立検証結果: PASS; 1212/1212 leaf values match"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/subagent_dist_verify_report.md
  role: verifier
  note: "dist-verifier 最終レポート: all eight items PASS; 2352 probabilities nonnegative, 240 TV, 40 Haar moments, 40 q2 moments, symmetry exact"
---

## 設定

10 自然集合 S について、X_S=π_S(C) の**全分布**を求める。各値 k に対し

    P(X_S=k; q) = Σ_{C: π_S(C)=k} |C| P_C(q) / (51840 q⁴) = Σ_{j=0}^4 c_j(k) u^j.

P_C は 4 次なので各確率は u=1/q の 4 次多項式; 全 k の和は 1。q=2 は 36-orbit
census (322560 forms) と一致。Haar 分布は c_0(k)=Σ_{C:π=k}|C|/51840。
TV 距離 = (1/2)Σ_k |P_q(k)−P_∞(k)| を 24 q で計算。

## 結果 (config_point_distributions.py)

### support と P(X=0)

| scheme | support size | P(X=0) at q=2 | P(X=0) Haar |
|---|---:|---:|---:|
| lines27 | 9 | 19/45 ≈ .422 | 371/810 ≈ .458 |
| ds36 | 10 | 121/192 ≈ .630 | 1183/2592 ≈ .456 |
| tri45 | 12 | 289/720 ≈ .401 | 19/45 ≈ .422 |
| sixers72 | 7 | 9079/11520 ≈ .788 | 34469/51840 ≈ .665 |
| int135 | 12 | 449/720 ≈ .624 | 271/405 ≈ .669 |
| skew216 | 9 | 1631/2304 ≈ .708 | 6385/10368 ≈ .616 |
| pairs351 | 11 | 121/288 ≈ .420 | 143/324 ≈ .441 |
| flags135 | 12 | 449/720 | 271/405 (= int135) |
| sixerline432 | 8 | 4787/5760 ≈ .831 | 43049/51840 ≈ .830 |
| dsline432 | 8 | 4787/5760 | 43049/51840 (= sixerline432) |

- **support 値**: lines {0,1,2,3,5,7,9,15,27}; sixers {0,2,4,6,12,30,72};
  tri/int/flags 12 値; 等 (full は JSON)。
- P(X=0) は q=2 と Haar で符号が変わるものも (lines/tri/int/flags/pairs は
  q=2 の方が低い; ds/sixers/skew/sixerline は高い)。

### TV distance to Haar

| scheme | q=2 | q=4 | q=8 | q=128 |
|---|---:|---:|---:|---:|
| lines27 | .0620 | .0250 | .0103 | .0005 |
| ds36 | .1738 | .0743 | .0349 | .0021 |
| tri45 | .0442 | .0241 | .0119 | .0007 |
| sixers72 | .1271 | .0646 | .0324 | .0020 |
| int135 / flags135 | .0809 | .0396 | .0192 | .0012 |
| skew216 | .0965 | .0426 | .0200 | .0012 |
| pairs351 | .1191 | .0471 | .0213 | .0012 |
| sixerline432 / dsline432 | .0301 | .0182 | .0094 | .0006 |

- q=2 で最も Haar に近いのは sixerline432 (.030), 最も遠いのは ds36 (.174);
  q=128 では全 TV < 0.003。TV は 24 q すべて JSON に保存。

### モーメント (Haar; E[X^k], k=1..4)

| scheme | E[X] | E[X²] | E[X³] | E[X⁴] |
|---|---:|---:|---:|---:|
| lines27 | 1 | 3 | 15 | 116 |
| ds36 | 1 | 3 | 16 | 152 |
| tri45 | 1 | 3 | 17 | 198 |
| sixers72 | 1 | 5 | 55 | 1345 |
| int135 | 1 | 8 | 173 | 10043 |
| skew216 | 1 | 10 | 474 | 56546 |
| pairs351 | 2 | 32 | 2252 | 411921 |
| flags135 | 1 | 8 | 173 | 10043 |
| sixerline432 | 1 | 26 | 3066 | 825516 |
| dsline432 | 1 | 26 | 3066 | 825516 |

- q=2 の moments 1..4 も JSON に保存; E[X],E[X²] は K3070 と一致。
- 全 k・全係数分布 (distribution_coeffs) は JSON に保存。
- 検証: 全確率の係数和 = [1,0,0,0,0]; 24 q で非負・和 1;
  q=2 分布は 36-orbit census と一致 (0 mismatch); flags=int, sixerline=dsline。
- **独立 DSH subagent dist-verifier が再計算** (`verify_config_point_distributions.py`,
  `output/subagent_dist_verify_result.json`, `output/subagent_dist_verify_report.md`):
  **PASS — all eight claimed items verified, no discrepancies**。
  10/10 coefficient arrays sum to [1,0,0,0,0]; 24 q の 2,352 probabilities all
  nonnegative; 240/240 scheme-q distributions sum to 1; q=2 36-orbit census 全一致;
  240 TV 値・40 Haar moments・40 q2 moments 一致; q=128 max TV = ds36 0.00207646;
  symmetry exact (raw cycle-type dicts identical too); 1,212/1,212 leaf values matched。

## 検証

- ゲート `CFGDIST/*` (run.py)、テスト `ConfigPointDistributionsTests`。
- 全 10 scheme の support・分布係数・P0・TV・moments を check。
- 分布は K3069 の π_S と K3070 の P_C 重みから直接; q=2 は f2 orbit と照合。

## 限界

- q は 24 値 (2..128) のみ TV を保存; 分布多項式自体は全 q を決める。
- 有限 q の分布は form-weighted (stack) 確率; 同型類一様分布ではない。
- 高次モーメントは k=4 まで; 分布から任意次数は計算可能。
- Haar 分布は 25 類の class-size 重み; 有限 q 分布は P_C(q) 重み。
- **補足**: q=128 の最大 TV は ds36 で 0.002076 (全 scheme < 0.003);
  P(X=0) は q=2 で Haar より高い scheme と低い scheme が混在
  (lines/tri/int/flags/pairs は q=2 が低い; ds/sixers/skew/sixerline は高い)。
