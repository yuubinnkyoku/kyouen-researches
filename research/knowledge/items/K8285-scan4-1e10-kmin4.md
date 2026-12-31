---
id: K8285
title: "mult=80 初出 1,217,826,685 と K_min=4 非強制 19 mult の s<=1e10 不在 (scan_4@1e10 完全列挙)"
kind: computation
status: computed
topics: [three-row-q4, mult, first-occurrence, absence-ladder, number-theory]
aliases: [scan4-1e10, mult80-first-occurrence, kmin4-absence-1e10]
relations:
  - {type: extends, target: K8281, note: "census 1e9 (全 span 完全列挙) の maxf>=4 部分の 1e10 拡張。mult=80 を新 class に追加し、19 mult の不在境界を 1e9→1e10 に更新"}
  - {type: extends, target: K8278, note: "不在ラダーの F=4 (非強制 K_min=4 クラス) エントリ。forced 専用 ladder_table.txt とは別ファイル (kit の targets_4_1e10.txt)"}
  - {type: depends_on, target: K8284, note: "K_min 閉形式 (ターゲット選定と完全性論証: K_min=4 ⟹ 全実現が maxf>=4)"}
  - {type: depends_on, target: K8270, note: "engine factorSBig/Hensel 候補生成 (ladder_scan.js, 不改変) と search11 dump (selftest)"}
  - {type: depends_on, target: K8277, note: "pell60: S=1 span は s=1 と Pell member (k<=60, s<=1.21e46) のみ、その mult 集合に 20 ターゲットは含まれない"}
  - {type: verifies, target: K8281, note: "census 29 first-occurrence span の再因数分解で in-hits ⟺ maxf>=4 が 29/29、K_min=4 census mult の計数が multCounts と完全一致 (独立 engine との全数一致)"}
  - {type: related, target: K8283, note: "F=6 系 (whale) とは disjoint。112 の FO は search6@1e13 ヒストグラム (175 span) と合わせて (1e10, 1e13] に確定"}
artifacts:
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/README.md, role: experiment-kit, note: "手法・被覆論証・ゲート・結果の正本"}
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/output/hits_4_10000000000.txt, role: output, note: "28,592 行の完全 hits (s, mult, D, S, 因子分解)"}
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/output/targets_4_1e10.txt, role: output, note: "20 ターゲットの結果表 (19 不在 + mult=80 初出)"}
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/output/analysis_4_1e10.txt, role: output, note: "maxf 分布・per-mult 計数・mult=80 全 15 span"}
  - {path: research/experiments/three-row-q4-scan4-1e10-20261231/output/combo_verify_mult80.txt, role: output, note: "mult=80 初出の構成的検証 (combos=160, hits=80, selfConj=0)"}
date: 2026-12-31
---

# mult=80 の初出と K_min=4 クラスの 1e10 拡張

## 命題 (有限計算、Smax = 10^10)

3 行 q=4 固定幅ゲームの span s (<= 10^10) のうち、split 素数指数
maxf >= 4 を持つもの (mult <= 200) を完全列挙した (248,015 候補、
0 unresolved、28,592 span、すべて S=0)。

1. **mult(s) = 80 の最小の s は 1,217,826,685** (新 mult class)。
   s^2+8 = 3^2 * 17^4 * 73 * 89 * 281 * 577 * 1873、D = 160、S = 0、
   指数パターン {4,1,1,1,1,1}。mult=80 の span は 10^10 以下に 15 個、
   すべて同パターン (17^4 leg + 5 個の指数 1 split 素数)。
   K_min(80) = 4 (K8284) なので、この列挙は両側について完全であり、
   1,217,826,685 が mult=80 の正確な初出である (census 1e9 は 80 を
   記録しておらず、search6@1e13 (maxf>=6)・scan_10@1e17 (maxf>=10) は
   maxf=4 のこの span を原理的に発見できない)。
2. **19 個の open mult の不在境界が 10^9 → 10^10 に更新**:
   {25, 37, 45, 50, 60, 62, 67, 75, 90, 100, 112, 120, 125, 135, 150,
   160, 180, 187, 200}。いずれも K_min = 4 (K8284) なので全実現が
   maxf >= 4 を持ち、scan_4@1e10 の完全性から 10^10 以下の不在が
   S=0/S=1 両側で確定する。mult=112 は search6@1e13 の
   maxf>=6 ヒストグラム (175 span <= 1e13) と合わせて
   **FO(112) ∈ (10^10, 10^13]** に確定。
3. **構造事実 (1e10 以下の全域)**: すべての span の split 指数の最大値は
   **ちょうど 7**。maxf=7 は 17^7 leg の 6 span (mult 8 が 4 個、
   mult 16 が 2 個) が達成し、maxf ∈ {8, 9} は本列挙に不在、
   maxf >= 10 は出版済み scan_10@1e17 (9,480 行) に s <= 1e10 の行が
   0 行 (本セッションで firsthand 再確認) であることから不在。
   また S=1 span (s=1 と Pell k <= 12) はすべて maxf <= 2 であり、
   hits 28,592 行はすべて S=0。
4. **maxf >= 4 span の mult ヒストグラム (<= 1e10)**:
   5:11834, 6:744, 7:51, 8:4, 10:11175, 12:646, 14:38, 15:47, 16:2,
   18:2, 20:3408, 24:166, 28:6, 30:39, 36:2, 40:392, 48:20, 56:1, 80:15。

## 根拠 (被覆論証)

K_min(m) = 4 (K8284) ⟹ mult m の全実現は maxf >= 4 を持つ ⟹
ある split 素数 p の p^4 | s^2+8、p <= (10^20+8)^(1/4) = 100,000。
候補生成は p <= 1e5 の全 2384 個の 1-mod-8 素数の Hensel 進行
(s ≡ ±r mod p^4) で s <= 1e10 を稠密に列挙 (248,015 候補)。
pbound = 100,000 は engine の TRIAL_BOUND と一致し、SPLIT_SMALL
(<= 1e5) が候補生成を完全に被覆する。S=1 側: S=1 span は s=1 と
Pell member のみ (K8274/K8277)。s <= 1e10 の Pell member は
k <= 12 (s_12 = 2.17e9; k=13 は 1.27e10 > 1e10) で全て maxf = 2。
20 ターゲットは pell60 (k <= 60, s <= 1.21e46) の mult 集合
{0,1,4,13,22,40,121,364,1093,9841} に含まれないため、
**S=1 実現は 1.21e46 以下に存在せず、各ターゲットの初出は必ず S=0 側**。

## 検証 (独立経路を含む)

- engine selftest (search11 dump 205 行) PASS、pell60 再生成が出版表と
  MATCH-60/60、engine finish ゲート G1–G4 ALL PASS (G1/G2/G4 は
  s <= 1e10 では vacuous、G3 負の control PASS)。
- **census 交叉 (独立 engine)**: K8281 census (root-sieve engine
  census_v3.js) の 29 個の first-occurrence span を本 engine で再因数分解し、
  「hits に在る ⟺ maxf >= 4」が 29/29 で mult 完全一致。
  さらに K_min=4 の census mult {5,7,10,15,20,30} の s <= 1e9 に限った
  hits 計数が census の multCounts {1410, 3, 1177, 8, 331, 2} と
  **完全一致** (独立 engine との全数一致)。6 個の census FO は
  min-hit と一致。
- **構成的検証**: mult=80 初出 span について combo_verify (K8270 kit、
  不改変): combos=160, hits=80, losers=80, selfConj=0、正準方程式の
  全解 BigInt チェック PASS。
- **再現性**: 新規ディレクトリでの再実行が cands・hits とも byte-identical。

## 限界

- 有限計算であり、10^10 を超える範囲と mult > 200 (D-cap 401) には主張しない。
- 1e11 以上への拡張には pbound = 316,228 > TRIAL_BOUND = 1e5 のため
  engine の素数表拡張 (改変) が必要。
- mult=126 系の密度解析 (K8283 heuristic) とは独立の観測であり、
  mult=80 の 15 span の密度挙動の解析的説明は今後の課題。
- 11x11 空盤の値とは独立。WIN/LOSS のゲーム論的意味は mult 閉形式
  (K8269) に依存し、本項目は数論的計算の範囲に限る。
