---
id: K2670
title: "整数failureランドスケープ（k-ladder・センサス k ≤ 48, t ≤ 300 厳密整数: 314 点 = k=2 族 296（定理F: t ≥ 5 全て）+ sparse 18 点 (7,4),(10,2),(10,3),(10,6),(13,8),(16,5),(19,4),(21,13),(22,7),(24,15),(32,20),(35,22),(38,6),(38,12),(43,27),(44,3),(44,14),(46,29)・うち新規 4 点・(46,29) は初の value rung R = 45 < k・k 固定での単調性なし（t=3 は k=10,44 のみ・t=4 は k=7,19 のみ）・決定性 2 回実行一致・18 点すべてで W 勝者 = 同側ペア構造 S(r',R)・D 勝者 = y 鏡像・値 2|x_R|・(T1)(T2) 成立（定理 TT 適用 18/18）+ k=2 完全構造説明: W = min(2x_2, 階段 max(x_1+x_2, H_0+h_2))・D = ペア構造値（タイ域 t ≥ 2+√3 で 2x_2、未満で (x_1+h_1)+max(x_1−h_1, x_2−h_2)）・交叉 H_0+h_2 = 2x_2 ⟺ A²−4AB−B² = 0 ⟺ t = 2+√5 を厳密代数で導出し定理F閾値を構造理論から再導出・ギャップ域 [2+√3, 2+√5) = 「ペア構造はタイするが階段が W を奪う」領域（363 有理グリッド点で W/D 公式・failure 判定 111/111 一致・整数 t=5..300 で勝者=ペア構造・鏡像・(T1)(T2) 296/296）+ cot-hit 必要条件（18/18・偽陽性 682 で非十分）+ ナイーブペアモデル負の結果（W 側 18/13,754 のみ一致・D 側 12,576/13,754）+ K2666 記録修正（「ラダー初の整数 failure t=2,3,6」「all k ≤ 9 rational failures were non-integer」「smallest-magnitude failure value」はいずれも誤り）"
kind: computation
status: computed
topics:
- k-ladder
- integer-failure
- census
- eps1
- k2-family
relations:
- type: depends_on
  target: K2649
  note: 系 Tka モデル。センサスは斉次化ガウス整数演算で全て厳密（float 不使用）
- type: depends_on
  target: K2666
  note: WD_core（extreme-pair W/D 評価）を K2666 kit から verbatim 使用。validate モードで C(n,5) 全列挙との一致（k ≤ 6・整数/有理 t）と出版アンカー 6 点（k7 t=4・k8 5/2・k9 16/3・k10 t=2,3,6）を再検証 all_ok
- type: related
  target: K2669
  note: 定理 TT。18 sparse failure 全てで実際の W/D 勝者抽出により (T1)(T2) の成立と W=D=2|x_R| を確認（propm 18/18）。センサスの failure 機構の理論側を TT が担い、勝者最適性（他構造が上回らないこと）は本項の有限観察
- type: related
  target: K2658
  note: k=7 t=4（W=D=233,186,704）は K2658 kit で出版済みの整数 failure。本センサスで再現。K2666 の「ラダー初の整数 failure は k=10 の t=2,3,6」という記述の誤りの根拠
- type: related
  target: K2665
  note: k9bounds（C9 境界認証）・k10bounds（K2667・C10 境界認証）と接続: 整数 failure (10,2),(10,3),(10,6) は認証済み C10 区間内、(7,4) は C7 区間内。TT の (T1)(T2) は区間境界機構（ペア構造タイと階段の交叉）の理論的言語を与える
- type: related
  target: K2666
  note: 記録修正。K2666 本文の「FIRST INTEGER FAILURES IN THE LADDER: t = 2, 3, 6 …(all k <= 9 rational failures were non-integer)」は誤り（k=7 t=4 が K2658 で出版済み・k=2 は定理Fで t ≥ 5 全て整数 failure）。「t=2 is the smallest-magnitude failure value in the ladder」も誤り（k=2 t=5 の 960 < k=3 t=7/5 の 497,280 < 4,031,000）。正しくは「k=10 モデルにおける整数 failure は t=2,3,6」
artifacts:
- path: research/experiments/intfail-1515z-20261219/outputs/census.json
  role: data
  note: センサス本体 k ≤ 48, t ≤ 300・314 failure レコード（value_ids・勝者ペア付き）
- path: research/experiments/intfail-1515z-20261219/scripts/intfail_census.py
  role: solver
  note: センサス本体（validate / census モード・WD_core verbatim・アンカー検証済み）
- path: research/experiments/intfail-1515z-20261219/outputs/validate.json
  role: certificate
  note: WD_core vs 全列挙 + 出版アンカー 6 点 all_ok
- path: research/experiments/intfail-1515z-20261219/outputs/k2.json
  role: data
  note: k=2 構造説明 363 有理グリッド点（W/D 公式・failure 判定 111/111・交叉代数の記録）
- path: research/experiments/intfail-1515z-20261219/outputs/propm.json
  role: data
  note: 18 sparse failure の勝者構造・(T1)(T2)・鏡像チェック 18/18 all_ok
- path: research/experiments/intfail-1515z-20261219/outputs/eps.json
  role: data
  note: 18 failure の (R, m, ε_R, cot(mπ/2R), 偏差) 表
- path: research/experiments/intfail-1515z-20261219/outputs/cotrule.txt
  role: data
  note: cot-hit 判別力（fail_hit 18・fail_nohit 0・nofail_hit 682）
- path: research/experiments/intfail-1515z-20261219/outputs/pairmodel.txt
  role: data
  note: ナイーブペアモデル負の結果（W 13,736/13,754 不一致・D 1,178/13,754 不一致）
- path: research/experiments/intfail-1515z-20261219/README.md
  role: source
  note: kit 概要・再現手順・エピステミック状態
- path: research/experiments/intfail-1515z-20261219/MANIFEST-sha256.txt
  role: manifest
aliases:
- INTEGER FAILURE LANDSCAPE (exact census k <= 48, t <= 300, deterministic, two independent runs byte-identical on the failure list): 314 integer-t failures = the k=2 family (t >= 5, 296 points, Theorem F) + 18 sparse failures with k >= 3: (7,4), (10,2), (10,3), (10,6), (13,8), (16,5), (19,4), (21,13), (22,7), (24,15), (32,20), (35,22), (38,6), (38,12), (43,27), (44,3), (44,14), (46,29) — the last four NEW vs the k <= 40, t <= 250 census; (46,29) is the FIRST sparse failure whose value rung R = 45 < k = 46; no monotonicity in k at fixed t (t=3 fails only at k=10,44; t=4 only at k=7,19). At ALL 18 sparse failures the W-winner (extracted exactly) is a same-side pair structure S(r',R), the D-winner is its y-mirror, W = D = 2|x_R|, and Theorem-TT conditions (T1)(T2) hold (18/18). K=2 COMPLETE STRUCTURAL ACCOUNT: W = min(2x_2, stair) with stair = max(x_1+x_2, H_0+h_2), D = pair-structure value (2x_2 in the tie region t >= 2+sqrt(3), else (x_1+h_1)+max(x_1-h_1, x_2-h_2)); exact crossing algebra H_0+h_2 = 2x_2 ⟺ A^2-4AB-B^2 = 0 ⟺ t = 2+sqrt(5) RE-DERIVES Theorem F's threshold from structure theory; the gap region [2+sqrt(3), 2+sqrt(5)) is exactly where the pair structure ties but the staircase still wins W (structure-tie without failure); verified on 363 rational grid points (111/111 failure predictions, 0 mismatches) and integers t = 5..300 (winner = pair structure, D-winner = mirror, (T1)(T2), 296/296). NECESSARY CONDITION (observed): cot-hit |t - cot(m*pi/(2R))| <= 0.5 for some rung R <= k holds at 18/18 sparse failures but also at 682 non-failure spots (necessary, far from sufficient). NEGATIVE RESULT: the naive pair model (W = min over pair structures) matches W at only 18/13,754 spots (exactly the sparse failures) and D at 12,576/13,754 — the generic W-winner is a staircase. RECORD CORRECTION to K2666: "FIRST INTEGER FAILURES IN THE LADDER: t = 2, 3, 6" and "all k <= 9 rational failures were non-integer" are incorrect (k=7, t=4 was published in the K2658 kit; k=2 fails for all t >= 5), and "t=2 is the smallest-magnitude failure value in the ladder" is incorrect (k=2 t=5 gives 960; k=3 t=7/5 gives 497,280; both < 4,031,000); correct scope: the integer failures OF THE k=10 MODEL are t = 2, 3, 6.
---

# 整数 failure ランドスケープ（k-ladder）

## 内容

1. **センサス [COMPUTED]**: k ≤ 48, t ≤ 300 の整数 t について
   failure (W = D) を厳密整数演算で全判定。314 点（k=2 族 296 +
   sparse 18）。新規 4 点: (43,27), (44,3), (44,14), (46,29)。
   (46,29) は value rung R = 45 < k = 46 という初の構造。
   決定性: チャンク分割実行 + 一括再実行の 2 回で failure リスト一致。
2. **勝者構造 [OBSERVED]**: 18 sparse failure すべてで W 勝者は
   同側ペア構造、D 勝者はその y 鏡像、値 2|x_R|、(T1)(T2) 成立
   （定理 TT K2669 の条件）。勝者最適性は有限観察であり全称主張ではない。
3. **k=2 完全構造説明 [COMPUTED + 厳密代数]**: W = min(2x_2, 階段)、
   D = ペア構造値。交叉 H_0+h_2 = 2x_2 は
   2(A²−B²)² − 8AB(A²−B²) = 0 ⟺ A²−4AB−B² = 0 ⟺ t = 2+√5。
   これにより定理F（k=2: failure ⟺ t > 2+√5）の閾値が構造理論から
   再導出された。ギャップ域 [2+√3, 2+√5) は「タイするが failure
   でない」領域で、ペア構造と階段の W 競合が failure の本質である
   ことを k=2 で完全に可視化する。
4. **必要条件 [OBSERVED]**: cot-hit は 18/18 で必要だが偽陽性 682。
5. **負の結果 [COMPUTED]**: ナイーブペアモデルは W を再現しない
   （18/13,754）。一般の W 勝者は階段型。
6. **K2666 記録修正**: 本文の「ラダー初の整数 failure t=2,3,6」
   「all k ≤ 9 rational failures were non-integer」
   「smallest-magnitude failure value」は、k=7 t=4（K2658 出版済み）・
   k=2 t ≥ 5（定理F）・960 < 497,280 < 4,031,000 により誤り。
   正しくは「k=10 モデルの整数 failure は t=2,3,6」。

## 限界

- センサスは有限（k ≤ 48, t ≤ 300）。sparse failure 集合の特徴づけ
  （cot-hit の必要性を含む）は全称主張しない。
- 勝者最適性（ペア構造が他の全 5 点部分集合に勝つこと）は k=2 を
  除き有限観察。k=2 も「第三の構造が勝たない」はグリッド検証のみ
  （C(10,5) = 252 部分集合 × 363 スポット + 整数 296）。
- 次の課題: (a) k=2 勝者三分法の全称証明（対称性で 12 クラス）、
  (b) (T1)(T2) を前段フィルタにした安価なセンサス拡張
  （(k,t) あたり O(k²) 整数テスト → WD 評価は候補のみ）、
  (c) C5/C9/C10 境界機構（K2661/K2665/K2667）と TT の接続:
  failure 区間の境界 = ペア構造タイと階段の交叉点。
