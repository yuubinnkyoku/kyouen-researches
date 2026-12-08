---
id: K1851
title: K_circ(2,2,4) = 8・K_circ(2,3,5) = 12・K_circ(2,4,6) = 16（いずれも予算等号・独立検証済み witness）— m = b+2 例外帯の予算−1 は b ≤ 4 には拡張しない（例外帯の下端は b=5）・(2,6,8) ∈ [22,24] は未決定
kind: theorem
status: proved
topics: [circle-4, 3d-box, column-bounds, exact-search, budget-theorem, exception-band, witness, decide]
aliases: [m=b+2 band lower edge, small-box budget equality, (2,2,4)=8, (2,3,5)=12, (2,4,6)=16]
relations:
- type: depends_on
  target: K1755
  note: 予算定理（上界）。(2,2,4)・(2,3,5)・(2,4,6) はすべて regime 2（b+2 ≤ m ≤ 3b+1）で予算 = m+3b−2 = 8, 12, 16
- type: related
  target: K1757
  note: (2,5,7) = 19 = 予算 20 − 1。m=b+2 例外帯の最初の実例。本項は b=2,3,4 では予算等号であることを示し、例外帯の下端が b=5 であることを確定
- type: related
  target: K1848
  note: (2,3,5)・(2,4,6) は K1848 の較正セル（予算+1 が計数のみで禁止・計数限界 = 予算）。本項はその真値を決定し、計数のタイトさと一致
- type: related
  target: K1850
  note: K1850 により対和条件からはこれらのセルでも予算−1 は導けないことが確定済み。本項は幾何（decide + witness）で値を確定
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_2_4_8b.json
  role: witness
  note: (2,2,4) 8 点 witness（decide T=8 の解 #1・catalog-free Fraction 検査 C(8,4)=70 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_3_5_12.json
  role: witness
  note: (2,3,5) 12 点 witness（decide T=12 の解 #1・C(12,4)=495 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_4_6_16.json
  role: witness
  note: (2,4,6) 16 点 witness（decide T=16 の解 #1・C(16,4)=1,820 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_greedy_2_2_4_T7.json
  role: data
  note: 7 点 witness（4b−1 側）の検査記録。7・11・15 点 witness も存在するが予算等号により下界としては不要
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/greedy_2_6_8_T23.json
  role: data
  note: (2,6,8) greedy 100,000 restarts で 23 点（予算−1）未発見・best 22。b=6 の例外帯所属は未確定
---

## 定理

**K_circ(2,2,4) = 8・K_circ(2,3,5) = 12・K_circ(2,4,6) = 16（proved）。**
いずれも予算（K1755・regime 2: m+3b−2 = 4b）に等しい。

**証明**: 下界は witness（各 1 点・catalog-free Fraction 幾何の全 4-subset
検査で 0 違反・witness_check.py は JS ツールチェーンとコード非共有）。
上界は K1755 予算定理。∎

decide による追証（上界側とは独立な確認）:
- (2,2,4) T=8: SYM_REDUCE decide で 8 解（yielded=13・processed=4 時点。
  値は witness + 予算で確定済みのため完走不要）。
- (2,3,5) T=12: 32 解（yielded=31・processed=9 時点）。
- (2,4,6) T=16: **完走**（15/15 orbit representative・26 解・
  kept=29 arrangements）。0 解なら予算−1 だったが解あり → 予算等号。

## m = b+2 例外帯の構造

| b | m=b+2 セル | 予算 4b | 真値 | 判定 |
|---|---|---|---|---|
| 2 | (2,2,4) | 8 | **8** | 予算等号（本項） |
| 3 | (2,3,5) | 12 | **12** | 予算等号（本項） |
| 4 | (2,4,6) | 16 | **16** | 予算等号（本項・decide 完走） |
| 5 | (2,5,7) | 20 | **19** | 予算−1（K1757） |
| 6 | (2,6,8) | 24 | ∈ [22, 24] | 未決定（greedy 100k で 23 未発見・best 22） |
| 7 | (2,7,9) | 28 | 27 予想 | T28_279 decide 進行中（下界 27 は round15 witness） |

**結論**: m=b+2 例外帯の予算−1 は **b ≤ 4 には拡張しない**。
例外帯の下端は b=5。b=2,3,4 の m=b+2 セルは予算等号（修正予想
「m ≥ b+3 等号」の側と同じ挙動）。したがって「m=b+2 一律予算−1」型の
帯定理は偽であり、b ≥ 5 を条件とするか幾何的な発現条件を特定する
必要がある。(2,6,8) の決定（T=24 decide・または 23 witness）が
例外帯の b=6 での帰属を確定する次の一手。

## 方法メモ

- カタログ: box_catalog.js で (2,2,4) n=16 quads=76・(2,3,5) n=30
  quads=409・(2,4,6) n=48 quads=1522・(2,6,8) n=96 quads=10352 を生成。
- witness: greedy_2bm_T2.js（7・11・15 点は数秒で到達）。decide:
  decide_2bm_v5.js SYM_REDUCE=1。検証: witness_check.py
  （3D 共円・共線の Fraction 厳密検査・カタログ非依存）。
- (2,3,5)・(2,4,6) は K1848 の較正セル（計数限界 = 予算）でもあり、
  計数のタイトさが真値と一致した初の decided 実例。
