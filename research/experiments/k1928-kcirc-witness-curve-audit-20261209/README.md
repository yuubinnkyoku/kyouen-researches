# K1928 実験キット: K_circ証人の曲線安全性監査 — 曲線容量の2全称列 + census-free確定7箱

対応item: `research/knowledge/items/K1928-3d-box-curve-capacity-universal-columns.md`
対応log: `research/log/2026-12-09-s11-lane-kcirc-witness-audit.md`
前提: `research/knowledge/items/K1927-3d-box-curve-capacity-kirc-equality-2210-237-335.md`

## 背景

K1927で「曲線安全証人（サイズ=厳密K_circ）+ K_circ上界」の挟み撃ちによりcensus
なしで曲線容量が確定できる経路を確立した。本キットはその経路を既存のK_circ証人
表（dimensional-circle-kyouen-20261206のcap_*/seed_*/greedy_* 44件）に全面適用
した。監査の結果、**全44証人がcurve-safe**（4共線0・4共円0）であり、以下が得られた。

## 主結果

### 1. 全称列定理（曲線q=4ゲーム・2列確定）

| 列 | 定理 | 上界 | 下界 |
|---|---|---|---|
| (2,2,m) | **capacity = 12 ∀m≥8** | K1744 全称証明 K_circ(2,2,m)=12 ∀m≥8 | cap_2_2_8の12点curve-safe証人が全m≥8に埋め込み |
| (2,3,m) | **capacity = min(m+7,18) ∀m≥5** | K1755/K1756 全称閉形式（2系統独立証明） | m=5,6: census 12/13・m=7: K1927+cap_2_3_7・m=8,9,10: seed/greedy 15/16/17点・m≥11: greedy_2_3_11の18点が全m≥11に埋め込み（pairwitness・m=12でも直接確認） |

埋め込み補題（自明）: S ⊆ (a,b,c) がcurve-safeなら、(a,b,c)を含む任意の箱でも
curve-safe（禁止組は4点の幾何のみで決まる）。

### 2. census-free確定（新規7箱）

| 盤 | 容量 | K_circ上界の根拠 | 証人 |
|---|---:|---|---|
| (2,3,8) | **15** | K1743 完全B&B | seed_2_3_8 |
| (2,3,9) | **16** | K1743 ペアリング法完全排除 | greedy_2_3_9 |
| (2,3,10) | **17** | K1743 ペアリング法完全排除 | greedy_2_3_10 |
| (2,3,11) | **18** | K1755/K1756 全称（スライス上界18） | greedy_2_3_11 + pairwitness |
| (2,4,5) | **14** | K1743 bb3 nodes 5,035,212 | cap_2_4_5 |
| (3,3,6) | **16** | K1743 シード付き完全B&B | seed_3_3_6 |
| (3,4,4) | **15** | K1743（greedy 15点が最適） | seed_3_4_4_g15 |

容量=K_circ一致はK1927の18箱→**2全称列+census-free 7箱**に拡張。

### 3. 構成的bounds（K_circ未確定の箱）

- capacity(3,3,7) ≥ 18・capacity(3,3,8) ≥ 19（seed_3_3_7/8）
- capacity(2,4,m) ≥ m+10（m=6..14、greedy 16..24点）
- capacity(2,5,5) ≥ 16・(2,5,6) ≥ 18・(2,5,7) ≥ 19・(2,5,8) ≥ 20

### 4. 監査表

44証人すべて curve-safe（TS整数厳密述語・K1927と同一・較正15/15済み）。
多くの証人はrepo側のwitness_check.py（Fraction厳密・共線も禁止扱い・負の対照
で7点直線をreject）でround4/5にsafe確認済みであり、本監査は独立実装による
再確認。kirc_witness_curve_audit.json に全座標・検査結果つき。

## エピステミック状態

- 2全称列定理の証明は「引用全称上界（K1744・K1755/K1756・いずれも証明済み）+
  有限個の検証済み証人 + 埋め込み補題」で完結する。m=5,6の下界はcensus
  （有限完全列挙）による。
- census-free確定7箱の上界はK1743の完全B&B（有限完全列挙）。
- boundsは構成的（上界なし）。
- check.py/build.py未実行（repo checkoutなし）。パソコン到達不可（scheduled task）。
  bash DB障害中のためNode/Python未実行（全計算はin-session TS runner）。
  verify_kirc_witness_curve.py は同梱するが未実行（開示済み）。
- 11×11標準盤・19 rootsは全時点UNKNOWN・本結果はverdictを消費しない。

## ファイル

- `kirc_witness_curve_audit.json` — 44証人（元index・変換座標・役割・検査結果）
- `verify_kirc_witness_curve.py` — 独立検証器（未実行・上記開示）
- `MANIFEST-sha256.txt` — ファイルハッシュ（TS実装SHA-256・自己テスト済み）
