---
id: K3092
title: "**mod-p fixed-point congruence と p-regular part**: 任意の permutation character で **π_S(g) ≡ π_S(g_{p'}) mod p** (g_{p'}=g^{p^a}, p^a∥ord(g))。10 自然 W(E6)-集合×25 類×p=2,3,5,7,11,13 で例外 0 を確認。よって **mod-p fingerprint row は p-regular part の類のみに依存** (fiber 数 6,12,23,25,25,25); distinct mod-p rows は **6,11,22,24,24,24**。p-regular 類間の衝突は p=3 で {C3,C4}, p=5,7,11,13 で {C12,C13}。**Z 上の fixed-count 行は 24 値** (C12,C13 のみ衝突; 10 π_S 全一致) だが、cycle type は 25 類を分離 (sixers の ct が C12,C13 を区別; K3069)。p=2 の mod2 row はちょうど 2-regular classes (6) を復元。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "for any permutation character pi_S(g) congruent to pi_S(g^{p^a}) mod p (p^a || ord(g))"
- "mod-p fixed-point fingerprint rows depend only on the p-regular part; distinct mod-p rows 6,11,22,24,24,24 for p=2,3,5,7,11,13"
- "p-regular class collisions: p=3 C3/C4; p=5,7,11,13 C12/C13"
- "over Z the 10 fixed-count rows have only 24 distinct values (C12=C13), although cycle types separate all 25 classes"
relations:
- type: extends
  target: K3091
  note: "mod p rank = #p-regular classes の背後にある fixed-point congruence を証明・検証"
- type: extends
  target: K3090
  note: "parity (mod2) 現象を p-group orbit argument で説明; mod2 rows depend only on 2-regular part"
- type: related
  target: K3089
  note: "25×10 fingerprint matrix; fixed-count rows は C12=C13 で 24 値"
- type: related
  target: K3069
  note: "cycle-type separation (sixers 25/25) と fixed-count fingerprint (24/25) の区別"
- type: related
  target: K3054
  note: "W(E6) の class orders (2^3·3^2·5) / trace_word から classpow を計算"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/modp_fixed_point_congruence.py
  role: solver
  note: "classpow(p-regular part) を作り、π_S(C)≡π_S(C_{p'}) mod p を全 10×25×6 で検証; mod-p row の fiber 一定性、distinct rows、p-regular collisions、Z 上の collision を計算"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/modp_fixed_point_congruence.json
  role: data
  note: "per_p (p_regular_class_count, num_fibers, distinct_mod_p_rows, p_regular_collisions, p_regular_part_map), over_Z_fixed_count_rows, sixers_cycle_type_distinct, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/modp_fixed_point_congruence.log
  role: log
  note: "実行ログ: p ごとの fibers/distinct/collisions, over Z, checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "MODCONG/* ゲート (追加予定)"
---

## 設定 / lemma

有限群 G の permutation character π_S、g∈G を g=su (s: p-element, u: p'-element,
su=us) と分解する。`u=g_{p'}=g^{p^a}` (p^a ∥ ord(g))。
Fix(g)=Fix(u)^s で、p-group s が Fix(u) に作用するので

    |Fix(g)| ≡ |Fix(u)| (mod p)     すなわち π_S(g) ≡ π_S(g_{p'}) (mod p).

これが任意の permutation character について成立する (elementary)。

W(E6) の 25 類・10 自然集合・p=2,3,5,7,11,13 で直接検証し、mod-p fingerprint
row が p-regular part のみに依存することを確認した。

## 結果 (modp_fixed_point_congruence.py)

- **congruence**: 全 10 schemes×25 classes×6 primes で
  `π_S(C) mod p == π_S(C_{p'}) mod p`、例外 **0**。
- よって mod-p fingerprint row は p-regular part の類 (fiber) 上で一定。
  fiber 数 = #p-regular classes:

| p | #p-regular classes (fibers) | distinct mod-p rows | p-regular collisions |
|---:|---:|---:|---|
| 2 | 6 | **6** | なし |
| 3 | 12 | **11** | **C3, C4** |
| 5 | 23 | **22** | **C12, C13** |
| 7 | 25 | **24** | **C12, C13** |
| 11 | 25 | **24** | **C12, C13** |
| 13 | 25 | **24** | **C12, C13** |

- **p=2**: mod2 row はちょうど 2-regular classes 6 個を復元
  (各 2-regular class に p-singular 類が付随; 例外なし)。
- **p=3**: p-regular classes 12 個のうち C3,C4 のみ mod3 row が一致。
- **p=5,7,11,13**: C12 と C13 の fingerprint が一致。
- **Z 上**: fixed-count 行 (π_S の 10-tuple) は **24 値**、衝突は **C12=C13** のみ。
  - C12 (order6, trace2, size720) と C13 (order12, trace0, size4320) は
    10 個の π_S が全て一致: lines0, ds0, tri1, sixers0, int0, skew0, pairs0,
    flags0, sixerline0, dsline0 (tri45=1 のみ).
  - しかし **cycle type は 25 類を分離** (sixers の ct が C12=[6^12], C13=[12^6] で
    異なる; K3069 の sixers 25/25 separation)。**fixed-count fingerprint の分離能
    (24/25) と cycle-type の分離能 (25/25) は別**。
- 検証: congruence, fibers 一定, distinct rows, p-regular collisions, Z collision,
  sixers ct 25 — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3090/K3091 の検証済み
  データと整合)。

## 検証

- ゲート `MODCONG/*` (run.py)、テスト `ModpFixedPointCongruenceTests`。
- `classpow` は trace_word + cycle type から; K3090/K3091 と整合。

## 限界

- p=2,3,5,7,11,13 のみ。p-regular part の計算は classpow (trace_word) に依存。
- C12/C13 が fixed-count で一致する理由 (彼らの permutation character 値は同じだが
  cycle type は違う) の表現論的解釈は未着手。
- 定理 (congruence) 自体は elementary; 本項目の新規部分は 10 集合での検証と
  p-regular part 分類・C12/C13 の指摘。
