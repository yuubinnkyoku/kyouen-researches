---
id: K2241
title: "固定ノルム族 G₃(0,c) の完全解（偶数 c=2..118 全走査・骨格定理+census 交差検証）: 非剛性35ゲーム（整数 a: c≡2 mod 4 の18 + 半整数 a: c≡0 mod 4 の17）の D∞・n₀・s(n)=2n+1−D∞ を確定。最小非剛性は c=28（a=−15/2・禁止{−3,−2,−1,1,2,3}唯一・D∞=1・s(n)=2n for n≥3）、最小整数 a は c=34（a=−9・禁止2組・D∞=2・s(n)=2n−1 for n≥4）、c=30（a=−8）は剛性（Σ=0・Σt²=30 は6相異整数に実現不可能）。半整数 a 側の新規最小は c=40（a=−21/2・D∞=2・s=2n−1 for n≥5）。D∞ は c=70:4・82:5・94:6・c=112:8（最大）と増加。骨格予測と census 完全列挙が 35ゲーム×n∈{n₀,n₀+1} の70点で全一致・定理B全OK。G₃(0,42)（a=−11）は n=0..11 完全決定（n≤3 は 2n+1・n≥4 は 2n・枝刈りDFSと naive 全数列挙が一致）。d=2 較正: s⁽²⁾(3)=4・飽和4点集合ちょうど6件・s(7)=6・s(12)=7・n=25 k=9 出版証人 safe+飽和・定理B の d=2 形は 51>33 で不成立を機械確認。【2026-12-13 第2push amend: 第1push版の走査範囲記述「c=2..118 全走査・非剛性19ゲーム」は不正確（実際は c≡2 mod 4 + {28,30,34,38} のみ走査）だったため、偶数 c 全域走査に拡張して訂正。既出版19ゲームの値はすべて不変】"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, maximal-safe, parabola, d-dimensional, stabilization-length]
aliases:
- complete solution of fixed-norm games G3(0,c) for all even c in 2..118: 35 non-rigid games (18 with integer a at c≡2 mod 4, 17 with half-integer a at c≡0 mod 4) with explicit D_inf, n0, and s(n)=2n+1-D_inf for n>=n0
- minimal non-rigid game is c=28 (a=-15/2, unique forbidden set {-3,-2,-1,1,2,3}, D_inf=1); minimal integer-a game is c=34 (a=-9, D_inf=2); minimal new half-integer-a game is c=40 (a=-21/2, D_inf=2); c=30 (a=-8) is rigid
- D_inf grows with c within the scanned range: 4 at c=70, 5 at c=82/98, 6 at c=94/106/110/114/118, maximum 8 at c=112
- skeleton predictions match exhaustive census at 70 points (n0 and n0+1 for all 35 games), theorem B holds at every point
- G3(0,42) fully solved for n=0..11: s(n)=2n+1 for n<=3, s(n)=2n for n>=4
- erratum (2nd push): the 1st-push scan covered only c≡2 mod 4 plus {28,30,34,38}, not all c=2..118 as originally stated; the even-c full scan adds 16 non-rigid games (all c≡0 mod 4) and corrects the rigid list to 24 games
relations:
- type: supports
  target: K2240
  note: "骨格定理 s(n)=2n+1−D∞ の census による独立交差（70点全一致）と定理Bの全点確認。定理A・B・骨格定理の有限検証データ"
- type: related
  target: K2200
  note: "d=2 較正: 本キット census 実装が出版値 s(3)=4（飽和4点集合6件）・s(7)=6・s(12)=7・n=25 k=9 証人と完全一致 — d≥3 結果の計算基盤の較正"
- type: related
  target: K2242
  note: "不変量階梯により G₃(s₀,c) 族（2モーメント族）が d=3 の球面ゲームとちょうど一致することが本走査の前提を正当化"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_results.json
  role: data
  note: "第1push走査（c≡2 mod 4 + {28,30,34,38}）19ゲームの完全データ: 禁止集合・資格対・droppable・D∞・全 D 最大化解・n₀・s(n) 一般式"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/skeleton_d3_evenfull_results.json
  role: data
  note: "第2push・偶数c全走査35ゲームの完全データ（第1pushの19ゲームの値は全て不変・一般d版スクリプトで一致確認済み）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/crosscheck.log
  role: data
  note: "骨格 vs census 交差検証（第1push走査分）38点 fails=0 ALL PASS・定理B全OK"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/crosscheck_d3_evenfull.log
  role: data
  note: "骨格 vs census 交差検証（偶数c全走査35ゲーム）70点 fails=0 ALL PASS・定理B全OK"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/census.log
  role: data
  note: "d=2 較正 + G₃(0,42) n=0..11 完全決定 + naive 全数列挙交叉（fails=0 ALL PASS）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/fixednorm_census.py
  role: solver
  note: "census（枝刈りDFS）と naive 全数列挙の二系統実装・定理B検査・d=2 出版値較正"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/fixednorm_skeleton_general.py
  role: solver
  note: "一般 d 版骨格スクリプト（第2push）。d=3 偶数c全走査・d=4 走査に使用。d=3 で第1push版と全ゲーム一致（較正済み）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/crosscheck_skeleton_census.py
  role: verifier
  note: "骨格予測と census の系統的交差検証ドライバ（第2pushで一般 d 化・第2引数 d）"
---

## 対象範囲

固定ノルムゲーム G₃(0,c)（盤面 B_n={−n..n}、禁止 = Σt=0 ∧ Σt²=c なる6点組、
幾何的には摂動曲線 (t,t²,t³+at) の球面ゲーム a=−(c+2)/4）について
s₀=0・**偶数 c ∈ {2,…,118} 全域**（奇数 c は Σt² ≡ Σt = 0 mod 2 で原理的に不可能）
を完全走査した。【第1push は c ≡ 2 mod 4 + c ∈ {28,30,34,38} のみ走査しており、
冒頭を「c=2..118 全走査」と記述していたのは不正確だった。第2push で偶数 c 全域の
走査を完了し本項を訂正した（エラッタ）。既出版19ゲームの値はすべて不変。】

## 結果

- 剛性（禁止集合なし・s(n)=2n+1 ∀n）: **24 ゲーム**。
  c ∈ {2,4,6,8,10,12,14,16,18,20,22,24,26,30,32,36,38,44,48,54,62,68,72,78}。
  （第1push の剛性リスト12ゲームは c≡2 mod 4 部分のみだった。）
  c=30（a=−8）が剛性なのは Σ=0・Σt²=30 が6相異整数に実現不可能なため
  （最小実現可能 Σt² は 28 で {−3,−2,−1,1,2,3} が唯一）。
- 非剛性 **35 ゲーム**（整数 a: c≡2 mod 4 の18 + 半整数 a: c≡0 mod 4 の17）。
  第1push の19（c≡2 mod 4 の18 + c=28）+ 第2push 新規16
  （すべて c≡0 mod 4・a 半整数: c = 40, 52, 56, 60, 64, 76, 80, 84, 88, 92,
  96, 100, 104, 108, 112, 116）。
  最小非剛性 c=28（D∞=1, s=2n, n≥3）、最小整数 a は c=34（D∞=2, s=2n−1, n≥4）、
  新規の最小は c=40（a=−21/2・D∞=2・s=2n−1 for n≥5）。
  新規16ゲームの D∞・n₀:
  c=40:2,5 / 52:1,4 / 56:2,5 / 60:3,5 / 64:3,5 / 76:4,7 / 80:6,7 / 84:3,6 /
  88:5,7 / 92:3,7 / 96:3,7 / 100:6,8 / 104:4,7 / 108:2,7 / 112:8,9 / 116:2,7
  （s(n)=2n+1−D∞ for n ≥ n₀）。
  D∞ は c とともに増加傾向（70→4, 82/98→5, 94/106/110/114/118→6、最大は c=112 の 8）。
- 交差検証: **35ゲーム** × n ∈ {n₀, n₀+1} の**70点**で census 完全列挙が骨格予測
  2n+1−D∞ と全一致、定理B（2n+1 ≤ s + 2C(s,4)/5）も全点 OK（fails=0）。
- G₃(0,42) は n=0..11 を完全決定: n≤3 は 2n+1（盤面全体のみ飽和）、
  n≥4 は 2n。n=4..8 は naive 全数列挙とも一致。
- d=2 較正（計算基盤の妥当性）: s⁽²⁾(3)=4・飽和4点集合ちょうど6件・
  s(7)=6・s(12)=7・出版 n=25 k=9 証人（[0,8,14,16,30,32,45,49,50]→t=i−25）の
  safe+飽和、すべて既出版値と一致。定理B の d=2 形（2C(k,2)/3）は
  51 > 33 で不成立を確認（d=2 では資格が非2次制約のため）。

## 根拠

- s(n) 値は骨格定理（K2240・全称証明）と census（有限完全列挙・枝刈りDFS
  + naive 交叉）の双方による。D∞ は有限最適化の全探索で厳密。
- 禁止集合・資格の列挙は |t| ≤ √c の全数で、過不足なし（|t| > √c の点は
  禁止集合にも資格にも出現不能）。
- 第2push の偶数c全走査は一般 d 版骨格スクリプト（fixednorm_skeleton_general.py）
  による。d=3 で第1push 版と全ゲーム一致（禁止集合・D∞・n₀ 全一致）を確認済み。

## 限界

- 偶数 c ≤ 118 の有限走査であり、c > 118 への外挿ではない（骨格定理により
  各 c は有限計算で延長可能）。
- D∞ の漸近挙動（c→∞ で D∞ は有界か・増大則は何か）は未確定の観察課題。
- s₀ ≠ 0、d ≥ 4 の族は本項の対象外（d=4 は K2243）。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
