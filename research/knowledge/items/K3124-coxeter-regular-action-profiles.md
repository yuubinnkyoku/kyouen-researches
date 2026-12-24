---
id: K3124
title: "**Coxeter / Coxeter² / regular order-9 の 10 集合への作用プロファイル**: C13 (order12): lines 12²3, ds 12²6², tri 12²6²4²1, sixers 12⁶, skew 12¹⁸, sixerline 12³⁶ (orbit 数 3,4,7,6,13,18,31,13,36,36)。C12=C13² (square): orbit 数 5,8,13,12,25,36,61,25,72,72。**C14 (regular order9) は tri45 を除く全 sets で全 cycle 長9** (lines 9³, ds 9⁴, sixers 9⁸, int 9¹⁵, skew 9²⁴, pairs 9³⁹, flags 9¹⁵, sixerline/dsline 9⁴⁸); tri45 のみ 9⁴3³ (C14³=C11 が tri45 に9点固定)。**C13 と C14 は lines27 (3), ds36 (4), tri45 (7) で同じ orbit 数**。"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "cycle/orbit profiles of Coxeter C13, Coxeter^2 C12 and regular order-9 C14 on the 10 natural W(E6)-sets"
- "C14 acts with cycles of length 9 on every natural set except tri45 = 9^4 3^3"
- "C13 and C14 have the same number of orbits 3,4,7 on lines27, ds36, tri45"
- "C13 sixers cycle type 12^6; lines 12^2 3; C12 is the cyclewise square of C13"
relations:
- type: extends
  target: K3122
  note: "C13=Coxeter, C12=Coxeter², C14=regular order9 の作用プロファイル"
- type: related
  target: K3069
  note: "10 集合の 25 類 cycle types / orbit counts"
- type: related
  target: K3120
  note: "C12,C13,C14 の fixed-count rows (tri45=1 or 0)"
- type: related
  target: K3119
  note: "fixed-count では見えない Coxeter/regular の cycle 構造"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/coxeter_action_profiles.py
  role: solver
  note: "C13/C12/C14 の各 scheme の cycle type, orbit count, fixed points, length mult; C14 free except tri45; C12 square of C13 を検証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_action_profiles.json
  role: data
  note: "profiles (C13/C12/C14 ×10 schemes), C14_non9_sets, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/coxeter_action_profiles.log
  role: log
  note: "実行ログ: orbit counts/C14 non9/checks"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "COXPROF/* ゲート (追加予定)"
---

## 設定

K3122 で C13=Coxeter, C12=Coxeter², C14=regular order9 と同定した。
we6_set_census.json の 25 類×10 集合の cycle type から、この 3 類の
**巡回群作用の orbit 分解**を整理する。

## 結果 (coxeter_action_profiles.py)

| scheme | C13 (order12) cycle type / #orbits | C12 (order6) #orbits | C14 (order9) cycle type / #orbits |
|---|---|---:|---|
| lines27 | 12²3 / 3 | 5 | 9³ / 3 |
| ds36 | 12²6² / 4 | 8 | 9⁴ / 4 |
| tri45 | 12²6²4²1 / 7 | 13 | **9⁴3³** / 7 |
| sixers72 | 12⁶ / 6 | 12 | 9⁸ / 8 |
| int135 | 12^10 6²3 / 13 | 25 | 9¹⁵ / 15 |
| skew216 | 12¹⁸ / 18 | 36 | 9²⁴ / 24 |
| pairs351 | 12^28 6²3 / 31 | 61 | 9³⁹ / 39 |
| flags135 | 12^10 6²3 / 13 | 25 | 9¹⁵ / 15 |
| sixerline432 | 12³⁶ / 36 | 72 | 9⁴⁸ / 48 |
| dsline432 | 12³⁶ / 36 | 72 | 9⁴⁸ / 48 |

- **C14 は tri45 を除く全 9 sets で全 cycle 長9** (free action);
  tri45 のみ 9⁴3³ — C14³=C11 が tri45 に9点固定するため。
- **C13 と C14 は lines27 (3), ds36 (4), tri45 (7) で同じ orbit 数**。
- C12 の cycle type は C13 の cyclewise square と一致 (e.g. C13 lines 12²3 →
  C12 6⁴3)。
- C13 sixers=12⁶, sixerline=12³⁶; C14 lines=9³。
- 検証: C13 lines/sixers/sixerline/tri, C14 all-9-except-tri45, lines9³,
  C13/C14 same orbit counts, C12 orbits, C12=square — checks all True。
- 独立 DSH subagent 再計算は未依頼 (lead exact integer; K3069/K3122 と整合)。

## 検証

- ゲート `COXPROF/*` (run.py)、テスト `CoxeterActionProfilesTests`。

## 限界

- orbit 分解の表のみ; cyclic action の固定点/character は K3122 等。
- 独立検証は未依頼。
