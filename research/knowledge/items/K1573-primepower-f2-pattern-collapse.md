---
id: K1573
title: "f=2（q=p²）パターン理論と Merge Lemma: 素数冪へのパターン理論拡張の最初の非自明ケース。定理 P（同一パターン ⟹ 同一類多項式・GSPLIT は ε ベクトルが有無と符号の両方を決める・無条件）・f=2 構造補題（24\\|p²−1 と v2(p²+1)=1 による座標の定数化・170/170）・**Merge Lemma（d=k 項別商は分裂・非分裂とも φ(k)/(2k)・f 非依存・k≥3 全称証明）**: f=1 レーンが観察した k=17..35 の merge 商 19 値がすべて φ(k)/(2k) であることを確認し一般証明に昇格（k=33..35 は w97 の独立観察と out-of-sample 一致）、GSPLIT の ε フリップ merge（k 奇数）も新規予言・検証。f=2 崩壊数・最小周期表を k=4..28 で確定（NPGL 1,2,2,4,2,4,4,2,4,8,4,6,4,8,8,12,8,8,8,8,8,8,4,8,9,18,12・GSPLIT 1,2,2,4,4,8,8,2,8,8,8,4,6,4,8,12,18,12,8,8,8,8,8,16,18,18,12・k=4/5 は単一多項式・f=1 に比べ激減）。単射性と merge を k=4..28 で 2,076,584 厳密評価・0 失敗で機械検証、census 7/7・anchors 26/26（w82 log の k=7 q=127 値 46165 は転写誤りと確定・正しくは 46479）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, combinatorial-patterns]
aliases: [w95b, primepower-f2-pattern, merge-lemma]
relations:
  - type: extends
    target: K1567
    note: "f=1（q=p）パターン理論の f=2（q=p²）拡張。定理 P（パターン表現・無条件）と fiber-constancy による真の周期は f=1 と同構造だが、f=2 では 24\\|p²−1・v2(p²+1)=1 のため座標が激減し、崩壊数は k=16 で 48→8、k=24 で 32→4、k=11 で 12→8、k=4 は全座標定数で単一多項式、k=5 は merge で実質 1 多項式（GSPLIT も ε フリップで 1）。"
  - type: generalizes
    target: K1568
    note: "Merge Lemma（d=k 項別商 = φ(k)/(2k)・f 非依存・k≥3 全称証明）は K1568 が観察した f=1 k=17..20 の merge 商 8/17・1/6・9/19・1/5 がすべて φ(17)/34, φ(18)/36, φ(19)/38, φ(20)/40 であることの一般証明。以後の merge 商を予言（k=33 → 10/33 など）。"
  - type: generalizes
    target: K1569
    note: "同様に K1569 の f=1 k=21..24 の merge 商 2/7・5/22・11/23・1/6 = φ(k)/(2k) を包含。"
  - type: generalizes
    target: K1570
    note: "同様に K1570 の f=1 k=25..28 の merge 商 2/5・3/13・1/3・3/14 = φ(k)/(2k) を包含。"
  - type: generalizes
    target: K1571
    note: "同様に K1571 の f=1 k=29..32 の merge 商 14/29・2/15・15/31・1/4 = φ(k)/(2k) を包含。全 16 観察値が本項の補題で厳密に説明される。"
  - type: generalizes
    target: K1572
    note: "w97 レーンの f=1 k=33..35 の merge 商 10/33・4/17・12/35 も φ(k)/(2k) と一致（本項の予測と独立に導出された値で、補題 M の out-of-sample 確認）。k=17..35 の f=1 merge 商 19 観察値すべてが補題 M で説明される。"
  - type: related
    target: K1560
    note: "類データ（d=2 は 1 類 q(q±1)/2・d≥3 は φ(d)/2 類 q(q±1)・parabolic q²−1・Fix 分割公式・ε 符号）は定理 A の f=2 特殊化として再導出し、類等式 1+(q²−1)+split+ns = q³−q の検算と anchors 26/26（f=1/2/3 混在 q）で確認。"
  - type: related
    target: K1555
    note: "k=7 anchors 15 値（w82 表）と照合し全一致。ただし w82 log の q=127 の N 値 46165 は転写誤りと確定: 手計算 Burnside 和 46479（分子 95,200,890,624 = 46479×2,048,256）が K1555 トリコトミー NPSL = N + N_T1 + N_C3（46479+45828+20 = 92327）と整合し、46165 は不整合。"
  - type: related
    target: K1556
    note: "k=5 anchors 11 値（w83 表）と照合し全一致（q = 9..625、f=1/2/3 混在）。"
artifacts:
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/proof.md
    role: proof
    note: "§0 類データ再導出（類等式検算込み）・§1 f=2 パターン理論（構造補題 L1-L3・定理 P の証明: GSPLIT の ε ベクトルが active と符号の両方を決めることの証明を含む）・§2 Merge Lemma の 3 行証明と f=1 観察 16 値との照合・§3 崩壊表 k=4..28・§4 検証 6 系統・§5 限界。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/w95b.js
    role: verifier
    note: "BigInt Burnside エンジン（N・G・NPSL・整数性と 0≤G≤N 検査込み）+ 6 モード: anchors（公表値照合）・census1（GF(p^c) ブルートフォース軌道計数・群位数 BFS 検証）・patterns（崩壊・周期・構造補題）・fit（パターン別ラグランジュ補間+全素数厳密照合+単射性/merge 解析）・symbolic（Burnside 項構成からの直接閉形式）・xcheck（symbolic vs fit 係数一致）。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_anchors.txt
    role: data
    note: "anchors 26/26 OK。k=7 q=127 の 46165 転写誤り flag と 46479 修正の注記込み。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_census_q9.txt
    role: data
    note: "q=9 (k=4,5,6) 独立ブルートフォース census 3/3 OK。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_census_q25.txt
    role: data
    note: "q=25 (k=4,5,6) census 3/3 OK。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_census_q49.txt
    role: data
    note: "q=49 (k=4) census 1/1 OK。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_patterns.txt
    role: data
    note: "f=2 崩壊数・最小周期表 k=4..28（f=1 比較列つき）・構造補題 170/170・k=4..16 パターン全列挙。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_fit_4_16.txt
    role: data
    note: "fit k=4..16: 128 パターン多項式・1,079,872 厳密評価・0 失敗。単射性 0 unexpected・merge N/G とも expected=observed・broken 0。Merge Lemma 恒等式 25/25。k=4..9 閉形式つき。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_fit_17_28.txt
    role: data
    note: "fit k=17..28: 253 パターン多項式・996,712 厳密評価・0 失敗。k=17 の merge（N 4 対・G 6 対）を含め全 merge が補題 M 予測どおり。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_symbolic.txt
    role: data
    note: "k=4..9 両側の閉形式（Burnside 項構成から直接導出・補間非依存）・エンジン照合 3,596 評価 0 失敗。"
  - path: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_xcheck.txt
    role: data
    note: "symbolic 閉形式と fit 多項式の係数完全一致 36/36（2 独立導出の照合）。"
  - path: research/log/2026-12-03-w95b-primepower-f2-pattern.md
    role: log
scope: "p > k 素数、k = 4..28。PGL(2,p²)/PSL(2,p²) の P¹(F_p²) k 点部分集合軌道数・分裂軌道数の類別多項式のパターン理論。f=3 以上・p ≤ k は含まない。Merge Lemma のみ f 非依存（q = p^f 全般・k ≥ 3）"
evidence: "無条件部分（定理 P・構造補題 L1-L3・Merge Lemma）は類データからの演繹で証明済み（proof.md §1-2）。Merge Lemma は k=4..28 で多項式恒等式としても機械検証（25/25）。f=1 k=17..32 の merge 商 16 観察値との一致は本項での照合。機械検証: 崩壊数・周期表 k=4..28 が純組み合わせ論パターン計算で確定し、fit（パターン別補間+全素数厳密照合 2,076,584 評価・0 失敗）で単射性（distinct パターン ⟹ distinct 多項式・merge 期待対を除く）と merge（N: k=5 1 対・k=13 2 対・k=17 4 対・G: k=5 1 対・k=13 2 対・k=17 6 対・すべて補題 M 予測どおり・broken 0）を確認。エンジン自体は anchors 26/26（w82/w83 公表値）と census 7/7（GF(p²) ブルートフォース・群位数 BFS 検証）で独立検証。symbolic 閉形式（k=4..9）は補間非依存の第2導出で xcheck 36/36 一致"
---

# f=2（q=p²）パターン理論と Merge Lemma

## 命題

p > k 素数、q = p²、splitD(k) = {d ≥ 2 : ∃t ≥ 1, k−td ∈ {0,1,2}}、
nsD(k) = {d ≥ 2 : d\|k}、L = lcm(splitD ∪ nsD)、r = p mod L とする。

1. **定理 P（パターン表現・無条件）**: NPGL 側の座標 A_d = [d\|r²−1]
   （split, d ≥ 3）・B_d = [d\|r²+1]（ns, d ≥ 3）、GSPLIT 側の座標
   ε^s_d = [2d\|r²−1]・ε^n_d = [2d\|r²+1]（全 d ≥ 2）に対し、
   類多項式 N・G はパターン（座標ベクトル）の確定関数である。
   GSPLIT では ε ベクトルが項の有無（active）も符号も決める
   （active(d) が ε^s_{d/2} と ε^s_{odd(d)} から復元できることの証明つき）。
2. **構造補題（f=2 固有）**: 24\|p²−1・v2(p²+1)=1 により
   (L1) v2(d) ≤ 3 かつ odd(d)\|24 ⟹ A_d ≡ 1、(L2) v2(d) ≥ 2 または
   3mod4 素因数 ⟹ B_d ≡ 0、(L3) live 座標は v2(d) ≤ 1 かつ
   奇素因数がすべて 1mod4 のもの。k=4..28 で 170/170 機械検証。
3. **Merge Lemma（全称・f 非依存・k ≥ 3）**: d=k の項は
   T_s = E^s_k·Fix^s_k(k) = (φ(k)/(2k))·(q³−q) = E^n_k·Fix^n_k(k) = T_n。
   よって (A_k,B_k) = (1,0)↔(0,2) の NPGL フリップと
   (ε^s_k,ε^n_k) = (1,0)↔(0,1) の GSPLIT フリップ（k 奇数）は
   同一多項式を与える。f=1 レーンの merge 商観察 16 値
   （k=17..32）はすべて φ(k)/(2k) で、本補題が一般証明を与える。
4. **f=2 崩壊数・最小周期表（k=4..28）**: NPGL 崩壊 1,2,2,4,2,4,4,2,4,8,4,6,4,8,8,12,8,8,8,8,8,8,4,8,9,18,12・
   GSPLIT 1,2,2,4,4,8,8,2,8,8,8,4,6,4,8,12,18,12,8,8,8,8,8,16,18,18,12。
   単射性（崩壊数 = distinct 多項式数）は k=4..28 で機械検証済み。
   k=4 は全座標定数で単一多項式、k=5 は merge で両側 1 多項式。

## 現在の根拠

proof.md（実験 README の再現手順つき）。検証 6 系統:
anchors 26/26・census 7/7・fit 2,076,584 評価 0 失敗
（単射性・merge 解析込み）・symbolic 3,596 照合 0 失敗・
xcheck 36/36・Merge Lemma 恒等式 25/25。

## 限界

- 単射性の一般証明（k ≥ 29 を含む全 k での予期しない等値なし）は未解決。
  k ≥ 29 の f=2 崩壊数は条件付き予測として扱うこと。
- census は q ≤ 49。f=3 以上（q = p³）のパターン理論は未展開
  （f=3 は r = p mod L でなく p mod L' の別構造になると予想される）。
- w82 log の k=7 q=127 の N = 46165 は転写誤り（正しくは 46479）。
  K1555 側の値の修正要否は K1555 の所有レーンで確認すること。
