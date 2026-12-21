---
id: K2612
title: "first(103)=160 両側全称確定（1回確定補題×K2603 sqMin witness・括弧 s=158 NO_CONFIG）+ M*(103)=minM(103)=85,399,925=5²·13²·17·29·41 で非 loophole・gap 0（本列挙×0445z F網羅走査の合わせ技）+ 奇数帯走査の第2独立実行が0445z出版表と50分母×6フィールド完全一致 + minM の F 族制限の奇数 q0 版補題（3行証明）"
kind: proposition
status: proved
topics:
- first-appearance
- minM
- loophole
- odd-band
- number-theory
- cross-verification
aliases:
- first(103)=160 determined both-sides universally: one-run chunked enumeration at the K2603 witness span s=278 (577 configs, pairs 12,117,255,046, coverageOK, dupConflicts=0) gives global minSpan5=159 by the one-shot certification lemma (K2554, D4 symmetrization, M unbounded), independent bracket s=158 returns NO_CONFIG (boundary-exact); first = minSpan5+1 = 160
- winner g=(-4423,8114), M=85,399,925=5^2*13^2*17*29*41 (non-square, all prime factors 1 mod 4, FIRSTHIT family), span 159, points [[0,0],[-114,24],[33,31],[45,61],[1,157]]; all 14 minSpan5=159 configs share this single M; K2603 square-M upper bound 279 was slack by 119; 103 joins the odd-band non-square-M-wins family {113,127}
- winner-class uniformity (independent Python, winner_classes_q103.py): M=85,399,925 has exactly 8 primitive >=5 classes at q0=103 (a single unit orbit plus mirror: residues (6,23),(6,80),(23,6),(23,97),(80,6),(80,97),(97,23),(97,80)), each with exactly 5 points, and ALL 8 achieve ncut5=160=first(103); the winner M has no other primitive >=5 class, extending the K2605 uniformity observation to 103
- M*(103)=minM(103)=85,399,925, non-loophole, gap 0: the universal enumeration shows first is achieved only at M=85,399,925, and the 0445z F-exhaustive scan [1,4e8] (odd-band-minm-slab-firsts-0445z-20261218) shows no smaller M has any primitive >=5 class; the odd-band loophole question closes for 103 as the 5th decided case (after 113/119/127/137), via a route independent of 0445z's Python class analysis
- second fully independent execution of the odd-band FIRSTHIT scan: single-process 54-target run (50 odd + 4 even anchors), corn cache rebuilt (10,667,607 primes, byte-count match), visitedF=29,390,799 and visitedProc=6,878,455 identical to the 0445z 2-process published run; all 50 odd denominators match the published table in all 6 fields (minM, nPrimGe5, bestNcut5, bestM, bestSpan, bestResidue) and all 4 even anchors match published minM/bestNcut5
- odd-q0 minM F-family lemma (3-line, elementary, universal): for odd q0, (1) p=3 mod 4, p^2|M, gcd(p,q0)=1: the p-scaling bijection (K2560) preserves class size and primitivity onto M/p^2, so M is not minimal (p|q0 makes every class non-primitive, so such M cannot be a minM witness at all); (2) v2(M)>=2: 2 is a unit mod odd q0, so the (1+i)^2-scaling (reps double, rho -> 2i*rho bijection, gcd(2a,2b,q0)=gcd(a,b,q0)) gives M/4 a same-size primitive class; (3) hence minM(q0) lies in F={2^s*m: s in {0,1}, all odd prime factors 1 mod 4} and the F scan is exhaustive for minM at odd q0; this makes explicit the scan-completeness cited by the 0445z odd-band minM determinations (scan4q.js header only claims 4|q0)
relations:
- type: depends_on
  target: K2554
  note: 1回確定補題（D4 対称化・span ≤ s の全 config を M 上界なしで網羅）が両確定の論証の中核
- type: extends
  target: K2603
  note: 平方M類センサスの sqMin witness（span 278）に 1回確定補題を適用。上界 279 は gap 119 緩かったことが確定値で判明
- type: extends
  target: K2605
  note: 奇数帯 first 表の拡張（113/119/127 に次ぐ確定値）。非平方 M が勝つ族 {113,127} の 3 例目
- type: related
  target: K2560
  note: minM の F 族制限の奇数 q0 版を 3 行証明で明示化（first witness 側の支持族定理の minM 側補完）。winner M=85,399,925 は F 族（5²·13²·17·29·41）
artifacts:
- path: research/experiments/odd-band-minm-first103-0420z-20261218/README.md
  role: proof
  note: 主結果・winner・M*=minM・交叉検証・奇数 q0 版補題・検証電池・エピステミック状態
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/merged-q103m.json
  role: proof
  note: q0=103 s=278 主列挙 merge（577 config・minSpan5=159・CONFIG_FOUND）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/merged-q103b.json
  role: proof
  note: 括弧 s=158 NO_CONFIG（境界 sharp・下側全称）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/verify-q103m.json
  role: verifier
  note: 独立 Python オラクル（列挙コード非共有）で 577 config 全再検証 all_ok・minSpan5 global scan 一致
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/witness-verify-q103.txt
  role: verifier
  note: K2603 witness 4 類の独立機械検証（10/10 PASS×4・m=14965=5·41·73）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/determinism-q103-sha256.txt
  role: verifier
  note: 決定性検証（chunk r0 再実行 byte-identical・sha256 6a349e7c…）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/mut-q103-spot.json
  role: verifier
  note: 変異電池 m2（span off-by-one・159→160）・m3odd（denomExact 完全緩和・円 44→87,829・min 159→4）とも KILL
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/winner-classes-q103.json
  role: verifier
  note: winner M の全原始 ≥5 類の独立 Python 再構築（8 類・すべて ncut5=160 を達成・単一ユニット軌道+鏡像・各類ちょうど 5 点）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/scan-oddband-4e8.json
  role: data
  note: 奇数帯走査 [1,4e8] 単一プロセス 54 ターゲット（50 奇数 + 偶数アンカー 4）の全結果
- path: research/experiments/odd-band-minm-first103-0420z-20261218/outputs/xcheck-0445z.json
  role: verifier
  note: 0445z 出版表との交叉検証（50 分母×6 フィールド・アンカー 4・visitedF/visitedProc）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/scripts/xcheck_0445z.py
  role: verifier
  note: 交叉検証スクリプト（本走査 JSON vs 0445z 出版表のフィールド単位比較）
- path: research/experiments/odd-band-minm-first103-0420z-20261218/scripts/winner_classes_q103.py
  role: verifier
  note: winner M の全原始類の独立 Python 再構築・ncut5 再計算（uniformity 判定）
- path: research/log/2026-12-18-odd-band-minm-first103-0420z.md
  role: proof
  note: セッション記録（着手判断・並走検出・結果・検証電池・残課題）
---

# first(103)=160 と奇数帯走査の第 2 独立実行

> **改番注記（2026-12-18 05:20Z）**: 本項目は commit 92ddd4b6（05:04:02Z）で
> K2611 として出版されたが、41 秒後に 0445z レーンが別項目
> `K2611-loophole-111.md`（commit 95ad74ee・05:04:43Z）を出版し番号が衝突した。
> 先着順で loophole-111 側を K2611 に残し、本項目を **K2612 に改番**した。
> commit 92ddd4b6 のメッセージ中の「K2611」は本項目を指す（歴史的表記）。

## 結果

1. **first(103) = 160**（両側全称）。主列挙 s=278（1回確定補題・M 上界なし）
   で minSpan5=159・括弧 s=158 は NO_CONFIG。
2. **M\*(103) = minM(103) = 85,399,925**（非 loophole・gap 0）。
3. 奇数帯走査の第 2 独立実行が 0445z 出版表と完全一致。
4. minM の F 族制限・奇数 q0 版補題（3 行証明）。

詳細は実験 README とセッションログを参照。
