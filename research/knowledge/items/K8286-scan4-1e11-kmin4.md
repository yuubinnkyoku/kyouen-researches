---
id: K8286
title: "mult=60/120/160 初出と K_min=4 非強制 16 mult の s<=1e11 不在 (scan_4@1e11 完全列挙)"
kind: computation
status: computed
topics: [three-row-q4, mult, first-occurrence, absence-ladder, number-theory]
aliases: [scan4-1e11, mult60-120-160-first-occurrence, kmin4-absence-1e11]
relations:
  - {type: extends, target: K8285, note: "scan_4@1e10 の 1 桁拡張 (TRIAL_BOUND 316300 への 1 行改変、等価性は selftest・pell60 MATCH-60/60・1e10 再実行 byte-identical で検証)。G7 で 1e10 hits 28,592 行の row-for-row 包含を全数検証"}
  - {type: depends_on, target: K8284, note: "K_min 閉形式 (ターゲット選定と完全性論証: mult 60/120/160 は K_min=4、16 不在 mult も K_min=4)"}
  - {type: depends_on, target: K8270, note: "engine factorSBig/Hensel 候補生成 (ladder_scan.js、TRIAL_BOUND のみ改変) と search11 dump (selftest)"}
  - {type: depends_on, target: K8277, note: "pell60: S=1 span は s=1 と Pell member (k<=60, s<=1.21e46) のみ、その mult 集合に 20 ターゲットは含まれない"}
  - {type: verifies, target: K8281, note: "census 29 first-occurrence span の再因数分解で in-hits ⟺ maxf>=4 が 29/29、K_min=4 census mult の計数が multCounts と完全一致 (独立 engine との全数一致)"}
  - {type: related, target: K8283, note: "F=6 系 (whale) とは disjoint。112 の FO 境界は (1e10, 1e13] から (1e11, 1e13] に更新"}
artifacts:
  - {path: research/experiments/three-row-q4-scan4-1e11-20261231/README.md, role: experiment-kit, note: "手法・改変開示・被覆論証・ゲート・結果の正本"}
  - {path: research/experiments/three-row-q4-scan4-1e11-20261231/output/analysis_4_1e11.txt, role: output, note: "maxf 分布・per-mult 3 分割計数・min-hit 表・新 3 class の全行 (mult=60: 70 span, 120: 5, 160: 15)"}
  - {path: research/experiments/three-row-q4-scan4-1e11-20261231/output/targets_4_1e11.txt, role: output, note: "20 ターゲットの結果表 (16 不在 + 60/80/120/160 FOUND)"}
  - {path: research/experiments/three-row-q4-scan4-1e11-20261231/output/combo_verify_new3.txt, role: output, note: "新 3 class 初出の構成的検証 (combos/hits/selfConj = 120/60/0, 240/120/0, 320/160/0)"}
  - {path: research/experiments/three-row-q4-scan4-1e11-20261231/MANIFEST.md, role: manifest, note: "full hits (267,719 行) は未 push、sha256 digest と再生成レシピを記載"}
date: 2026-12-31
---

# mult=60/120/160 の初出と K_min=4 クラスの 1e11 拡張

## 命題 (有限計算、Smax = 10^11)

3 行 q=4 固定幅ゲームの span s (<= 10^11) のうち、split 素数指数
maxf >= 4 を持つもの (mult <= 200) を完全列挙した (2,480,107 候補、
0 unresolved、267,719 span、すべて S=0)。

1. **新 mult class 3 個の正確な初出** (いずれも K_min = 4 (K8284) なので
   両側について完全):
   - **FO(60) = 10,105,964,463** (D=120, S=0,
     17^4 * 97^2 * 449 * 617 * 469121)。1e11 以下に 70 span。
   - **FO(120) = 29,951,832,888** (D=240, S=0,
     2^3 * 17^2 * 41^4 * 97 * 313 * 521 * 8681)。1e11 以下に 5 span。
   - **FO(160) = 18,638,622,897** (D=320, S=0,
     17^4 * 41 * 73 * 113 * 1753 * 2609 * 2689)。1e11 以下に 15 span。
   3 個とも census 1e9 (K8281)・scan_4@1e10 (K8285) に現れず、
   maxf >= 6/10 の走査 (search6@1e13, scan_10@1e17) は maxf=4 の
   これらを原理的に発見できない。構成的検証 (combo_verify) PASS ×3。
2. **16 個の open mult の不在境界が 10^10 → 10^11 に更新**:
   {25, 37, 45, 50, 62, 67, 75, 90, 100, 112, 125, 135, 150, 180, 187, 200}。
   いずれも K_min = 4 (K8284) なので全実現が maxf >= 4 を持ち、
   scan_4@1e11 の完全性から 10^11 以下の不在が S=0/S=1 両側で確定。
   **FO(112) ∈ (10^11, 10^13]** (search6@1e13 の maxf>=6 ヒストグラムと
   組み合わせ、K8285 の (1e10, 1e13] から更新)。残り 15 mult は FO > 1e11。
3. **構造事実 (1e11 以下の全域)**: すべての span の split 指数の最大値は
   **ちょうど 8** (1e10 での値 7 (K8285) から更新)。maxf=8 は 17^8 leg の
   4 span (mult 9 が 3 個、mult 18 が 1 個) が初達成、maxf=9 は本列挙に不在、
   maxf >= 10 は出版済み scan_10@1e17 (9,480 行) に s <= 1e11 の行が
   0 行 (本セッションで firsthand 再確認、最小行 2,176,072,747,695)
   であることから不在。S=1 span (s=1 と Pell k <= 14) はすべて
   maxf <= 2 であり、hits 267,719 行はすべて S=0。
4. **maxf >= 4 span の mult ヒストグラム (<= 1e11)**:
   5:102105, 6:6359, 7:419, 8:26, 9:3, 10:105740, 12:6339, 14:368,
   15:411, 16:26, 18:22, 20:37092, 21:2, 24:1994, 28:108, 30:336, 32:6,
   36:22, 40:5561, 48:289, 56:15, 60:70, 72:4, 80:372, 84:1, 96:9,
   120:5, 160:15。maxf 分布: 4:251707, 5:15037, 6:913, 7:58, 8:4。

## 根拠 (被覆論証と engine 改変の開示)

K_min(m) = 4 (K8284) ⟹ mult m の全実現は maxf >= 4 を持つ ⟹
ある split 素数 p の p^4 | s^2+8、p <= (10^22+8)^(1/4) = 316,227.7。
engine は出版済み ladder_scan.js を TRIAL_BOUND = 100000 → 316300 に
改変したもの (diff 1 行、pbound(4,1e11) = 316,227 < 316,300)。
候補生成は p <= 316,227 の全 6781 個の 1-mod-8 素数の Hensel 進行
(s ≡ ±r mod p^4) で s <= 1e11 を稠密に列挙 (2,480,107 候補、0 unresolved)。
改変の等価性: selftest (search11 dump 205 行) PASS、pell60 再生成が
出版表と byte-identical (MATCH-60/60)、改変 engine での 1e10 再実行が
出版済み 1e10 kit と hits・cands とも byte-identical。
S=1 側: S=1 span は s=1 と Pell member のみ (K8274/K8277)。
s <= 1e11 の Pell member は k <= 14 (s_14 = 7.4e10; k=15 は 4.3e11) で
全て maxf = 2。20 ターゲットは pell60 (k <= 60, s <= 1.21e46) の
mult 集合 {0,1,4,13,22,40,121,364,1093,9841} に含まれないため、
S=1 実現は 1.21e46 以下に存在せず、各ターゲットの初出は必ず S=0 側。

## 検証 (独立経路を含む)

- engine finish ゲート G1–G4 ALL PASS。外部ゲート ALL PASS:
  census 交叉 29/29 (独立 root-sieve engine、mult 完全一致)、
  K_min=4 census mult の s <= 1e9 計数が multCounts
  {1410, 3, 1177, 8, 331, 2} と完全一致、maxf <= 8・Pell k <= 14
  と s=1 の不出現、**G7: 出版済み 1e10 hits 28,592 行が本 hits に
  row-for-row で包含 (miss=0)**、G8: 12 個の既知 FO が min-hit と
  完全一致 (84@90,831,182,509 含む)、s 昇順ソート。
- 構成的検証: 新 3 class の初出 span について combo_verify
  (K8270 kit、不改変) PASS ×3。
- full hits (13.3 MB, 267,719 行) は未 push。sha256 digest と決定論的
  再生成レシピ (~5 分) を MANIFEST に記載。

## 限界

- 有限計算であり、10^11 を超える範囲と mult > 200 (D-cap 401) には主張しない。
- 1e12 拡張には TRIAL_BOUND ~1e6・候補 ~2.5e7 が必要 (概算 ~50 分)。
- mult=60/120/160 の密度・パターン構造 (70/5/15 span) の解析的説明は今後の課題。
- 11x11 空盤の値とは独立。WIN/LOSS のゲーム論的意味は mult 閉形式
  (K8269) に依存し、本項目は数論的計算の範囲に限る。
