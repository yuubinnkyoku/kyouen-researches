---
id: K1417
title: "AG(2,17) に完全 8-cap は存在しない (9<=min<=10, PG(2,17)>=9)・q>=23 の検証済み上界と leaf-count 三重検証"
date: 2026-11-29
type: finite-geometry
status: phase-1-complete
experiment: research/experiments/ag2q17-q19-k8-exhaustion-census-20261129/
declaration: 6d8497ab
kit: 6be12838
---

# K1417: AG(2,17) k=8 不存在と q>=23 検証済み境界 (phase 1)

宣言 `6d8497ab` の計画のうち、takeover レーンが scratch から再実行して確定した部分。
(K1412 の q17/19 open bounds を q17 側で前進させ、宣言 item 4・5 を完結。)

## 確定した主張

1. **[EXHAUSTIVE]** AG(2,17) に完全 8-cap は存在しない — 三角形正規化網羅
   (K1412 ecc, byte-identical 再利用, zig cc 0.13.0) が 335,351,688 leaves を
   完走し complete=0。k<=6 は補題 A, k=7 は補題 C (K1410/K1412) で既に排除済み。
   よって **9 <= min complete cap AG(2,17) <= 10** (上界は K1412 検証済み greedy k=10 終端)。
   宣言レーンの事前登録 scratch・独立 capcount census 値と leaves が一致で相互裏付け。
2. **[PROVEN, 上の exhaustion に基づく]** PG(2,17) に完全 8-arc は存在しない —
   8-arc が交わる直線は C(8,2)+8*(17+2-8)=28+88=116 本 < 307 = q^2+q+1 なので
   外部直線が存在し、D1 (K1411) で AG(2,17) の完全 8-cap に還元されて矛盾。
   **min complete arc PG(2,17) >= 9** (上界開放)。
3. **[VERIFIED WITNESS]** q>=23 の検証済み境界 (独立 verifier PASS・閉形式恒等式整合):
   - AG(2,23) 9 <= min <= 12; PG(2,23) 9 <= min arc <= 12 (witness 12, 24/24 方向, D2)
   - AG(2,29) 10 <= min <= 14; PG(2,29) >= 10 (witness 14 は 29/30 方向 — PG 上界は主張しない)
   - **AG(2,31) 10 <= min <= 14; PG(2,31) 10 <= min arc <= 14** (witness 14, 32/32 方向 —
     宣言事前登録の k=15 を改善)
   - AG(2,37) 10 <= min <= 16; PG(2,37) 10 <= min arc <= 16 (witness 16, 38/38 方向)
   下界は補題表 (first-admissible 17:8, 19:8, 23:9, 29:10, 31:10, 37:10, K1412 と一致)、
   PG 側は met-lines 外部直線論法 + D1。
4. **[VERIFIED]** K1412 leaf counts (q11 k6=39,216, q13 k7=1,429,940) は 3 独立実装
   (出版 ecc・新規 leafcount.c・新規 leafcount.py, 異なる走査方式) で完全一致。

## 未確定 (phase 2, 過大主張しない)

- AG(2,19) k=8 (宣言 item 2), AG(2,17) 固定三角形 census d=3..8 (宣言 item 3),
  ecc q17 k8 run2 決定性二重走, AG(2,17) の完全 9-cap witness (あれば min=9 厳密確定),
  PG(2,29) の上界。greedy/SA の否定結果は存在証明でない。
- 実行環境障害で phase 2 は未実施 (README/STATUS/results.json の pending に開示済み)。

## 備考

- 11x11 空盤・19 central-reply roots・二石 root・第三手・S2・全 closure class は
  全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
- K1418 (偶数標数方向被覆) は本項目と主題非重複。
