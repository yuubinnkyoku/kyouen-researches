---
id: K1731
title: 制限版 C1 は境界 (2·max(k,W(k))+1)²<3p の下で k=4..92 のテンプレートコア DRAT と実 CNF 検証に支えられ、全素数への無条件版は小素数の SAT で反証された
kind: proposition
status: refuted
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0097
  note: 一般上界(p+3)/2
- type: depends_on
  target: K0101
  note: 全奇素数での等号達成予想の反証と、等号不達成素数の限定
- type: depends_on
  target: K0693
  note: p=2207 の等号不達成(単一CNF独立監査)
- type: depends_on
  target: K0702
  note: p=2531 の等号不達成
- type: depends_on
  target: K0706
  note: p=2647 の全 d 監査
- type: depends_on
  target: K0708
  note: p=3251 の等号不達成(独立schema監査)
artifacts:
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_scan.json
  role: data
  note: 2207/2531/2647/3251 の k=4..40 をフル CNF・100k conflicts で解いた結果
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_small.json
  role: data
  note: p=101/503 等の小さな素数の k=4..40 スキャン(SAT と証人復元を含む)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/full_2003_2011.json
  role: data
  note: p=2003/2011 の k=4..40 スキャン(k=39 に SAT)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/template_proof_audit.json
  role: certificate
  note: F(k,m*(k)) の CaDiCaL DRAT を drat_check_minimal.exe で検証した 37 件(全 VERIFIED)
- path: research/experiments/w57-c1-c2-attack-omp-20261206/output/template_check.json
  role: data
  note: 実 CNF 上端窓と F(k,m*(k)) の集合一致チェック
- path: research/experiments/w57-c1-c2-attack-omp-20261206/lib.py
  role: solver
  note: window_model(F(k,W)) と m*(k) の実装
- path: research/experiments/w59-c1-template-determinant-omp-20261209/output/D_table.json
  role: data
  note: k=4..40 の D(k) 実測表(行列式≡0 と境界の同定)
- path: research/experiments/w59-c1-template-determinant-omp-20261209/output/crosscheck.txt
  role: data
  note: 閾値の W57 実測との突き合わせと境界での節集合再計算
- path: research/experiments/w63-independent-recompute-omp-20261214/output/recompute.json
  role: data
  note: k=4..40 の独立再計算(p0 補正 p0(4,5,6)=41,57,57 を含む)
- path: research/experiments/w63-independent-recompute-omp-20261214/output/extend.json
  role: data
  note: k=41..44 のコア UNSAT/DRAT/det/p0
- path: research/experiments/w63-independent-recompute-omp-20261214/output/full_drat.json
  role: certificate
  note: p=2531/2647/3251 実 CNF・k=41..44 の DRAT 検証記録
- path: research/experiments/w66-c1-template-k45-48-omp-20261214/output/extend.json
  role: data
  note: k=45..48 のコア UNSAT/DRAT/det/p0
- path: research/experiments/w67-c1-template-k49-52-omp-20261214/output/extend.json
  role: data
  note: k=49..52 のコア UNSAT/DRAT/det/p0
- path: research/experiments/w68-c1-template-k53-56-omp-20261214/output/extend.json
  role: data
  note: k=53..56 のコア UNSAT/DRAT/det/p0
- path: research/experiments/w69-c1-template-k57-60-omp-20261215/output/extend.json
  role: data
  note: k=57..60 のコア UNSAT/DRAT/det/p0(実 CNF p=4903 を含む)
- path: research/experiments/w70-c1-template-k61-64-omp-20261215/output/extend.json
  role: data
  note: k=61..64 のコア UNSAT/DRAT/det/p0(実 CNF p=5563 を含む)
- path: research/experiments/w71-c1-template-k65-68-omp-20261215/output/extend.json
  role: data
  note: k=65..68 のコア UNSAT/DRAT/det/p0(実 CNF p=6263 を含む)
- path: research/experiments/w72-c1-template-k69-72-omp-20261216/output/extend.json
  role: data
  note: k=69..72 のコア UNSAT/DRAT/det/p0(実 CNF p=7019 を含む)
- path: research/experiments/w75-c1-template-k73-76-omp-20261217/output/extend.json
  role: data
  note: k=73..76 のコア UNSAT/DRAT/det/p0(実 CNF p=7823 を含む)
- path: research/experiments/w77-c1-template-k77-80-omp-20261216/output/extend.json
  role: data
  note: k=77..80 のコア UNSAT/DRAT/det/p0(実 CNF p=8647 を含む)
- path: research/experiments/w77-c1-template-k77-80-omp-20261216/output/full_drat.json
  role: certificate
  note: p=8647 実 CNF・k=77..80(253,063 節)の DRAT VERIFIED 記録
- path: research/experiments/w78-c1-template-k81-84-omp-20261217/output/extend.json
  role: data
  note: k=81..84 のコア UNSAT/DRAT/det/p0(実 CNF p=9539 を含む)
- path: research/experiments/w79-c1-template-k85-88-omp-20261217/output/extend.json
  role: data
  note: k=85..88 のコア UNSAT/DRAT/det/p0(実 CNF p=10459 を含む)
- path: research/experiments/w79-c1-template-k85-88-omp-20261217/output/full_drat.json
  role: certificate
  note: p=10459 実 CNF・k=85..88(285,606 節)の DRAT VERIFIED 記録
- path: research/experiments/w83-c1-template-k89-92-omp-20261217/output/extend.json
  role: data
  note: k=89..92 のコア UNSAT/DRAT/det/p0(実 CNF p=11411 を含む)
- path: research/experiments/w83-c1-template-k89-92-omp-20261217/output/full_drat.json
  role: certificate
  note: p=11411 実 CNF・k=89..92(314,114 節)の DRAT VERIFIED 記録
- path: research/log/2026-12-17-c1-template-k85-88-omp.md
  role: log
  note: W80 の k=85..88 拡張・監査・限界
- path: research/log/2026-12-17-c1-template-k89-92-omp.md
  role: log
  note: W83 の k=89..92 拡張・監査・限界
scope: equality CNF F(p,h-k) とキャリーなし領域のテンプレート F(k,W(k))。反証は p=101/503/2003/2011 の有限計算(等号証人付き)。制限版は境界 (2·max(k,W(k))+1)²<3p の下で、k=4..44 は 2207/2531/2647/3251、k=45..92 は各ブロックで選んだ実 CNF 素数(3691,4259,4903,5563,6263,7019,7823,8647,9539,10459,11411)に対する有限計算。
evidence: W47 C1 の全称命題は p=101(k=4)/503(k=19)/2003(k=39)/2011 の SAT で反証(等号証人を独立復元・検証)。W59/W63 でキャリー境界 (2k+1)²<3p と D(k)≡0(テンプレート節=実 CNF)を証明・再計算し、p0(4,5,6)=41,57,57 と境界を (2·max(k,W(k))+1)²<3p に補正。W63/W66..W83 で k=4..92 のテンプレートコア UNSAT・DRAT VERIFIED、実 CNF も各ブロックで UNSAT・DRAT VERIFIED。W80(k=85..88, p=10459)と W83(k=89..92, p=11411)を追加統合し、コア節 det≡0 は累計 7079 節(失敗 0)。W61 ドラフト K9002 を再採番し W63..W83 の更新を反映。k=93..96(W89)は稼働中のため本項の範囲外。
---
## 命題

W47 §8 C1 の文字通りの全称命題「任意の奇素数 p(少なくとも p≡3 mod 4)・任意の
k∈[4,40] で F(p,h−k) は 100 行以下の DRAT 証明を持つ」は偽である。

反例: p=101(k=4)、503(k=19)、2003(k=39)、2011 に SAT 割当があり、
その k に反証証明は存在しない。SAT 割当から復元した等号証人は
禁止辺を含まないことを確認した(witness_ok=True)。p=503 は 503≡3 mod 4、
p=2003 も 3 mod 4 なので、p≡3 mod 4 への限定では救えない。

## 制限版の定理(W59/W63)

キャリーなし領域では、テンプレート節と実際の禁止四つ組節は一致し、その条件は

`(2·max(k,W(k))+1)² < 3p`

である(W63 で境界高さを max(k,W(k)) に修正。p=43,k=5 が W59 境界の反例)。
この領域でテンプレートコア F(k,W(k)) が UNSAT なら実 CNF も UNSAT。
p0(k) = ⌊(2·max(k,W(k))+1)²/3⌋ として、p>p0(k) で境界を満たす。
W59 の p0 表は k=4,5,6 で +1 過大で、W63 の独立再計算による真値は
p0(4,5,6)=41,57,57。k≥6 相当の主要主張は補正後も有効。

p0(k) と W(k) の計算値(k=4..92、W63/W66..W83 の JSON より):

- k=4..40: 41,57,57,76,97,121,148,177,209,244,281,321,364,409,457,508,561,617,676,737,801,868,937,1009,1084,1161,1241,1324,1409,1497,1588,1681,1777,1876,1977,2081,2188
- k=41..44: 2297,2409,2524,2641
- k=45..48: 2761,2884,3009,3137
- k=49..52: 3268,3401,3537,3676
- k=53..56: 3817,3961,4108,4257
- k=57..60: 4409,4564,4721,4881
- k=61..64: 5044,5209,5377,5548
- k=65..68: 5721,5897,6076,6257
- k=69..72: 6441,6628,6817,7009
- k=73..76: 7204,7401,7601,7804
- k=77..80: 8009,8217,8428,8641
- k=81..84: 8857,9076,9297,9521
- k=85..88: 9748,9977,10209,10444
- k=89..92: 10681,10921,11164,11409

## 計算検証の到達範囲(W57, W63, W66..W83)

- k=4..40: p=2207/2531/2647/3251 の 148 点すべて UNSAT。W57 テンプレート
  F(k,m*(k)) の DRAT 37/37 VERIFIED(≤45 行、≤544 節、≤15 変数)。
  W63 独立再計算でコア節 1261/1261 が det≡0、境界も一致。
- k=41..44: コア UNSAT・DRAT VERIFIED、det=0(294/294)。実 CNF も
  p=2531,2647,3251 で UNSAT・DRAT VERIFIED。
- k=45..92: 各ブロックのコア UNSAT・DRAT VERIFIED、コア節 det≡0、p0 計算値。
  実 CNF は p=3691(k=45..48)、4259(k=49..52)、4903(k=53..56)、5563(k=57..60)、
  6263(k=61..64)、7019(k=65..68)、7823(k=69..72)、8647(k=77..80)、
  9539(k=81..84)、10459(k=85..88)、11411(k=89..92)で UNSAT・DRAT VERIFIED。
  k=85..88 は 285,606 節・DRAT 48/40/50/33 行、k=89..92 は 314,114 節・
  DRAT 78/49/40/60 行。p=10459 は (2·88+1)²=31329<3·10459=31377、
  p=11411 は (2·92+1)²=34225<3·11411=34233 で境界内。
- テンプレートと実 CNF の上端窓の一致は各素数・各ブロックで確認。
  p0 未満では一致が崩れる例が観測されている(例: k=77..80 では
  p=2207..7823 の 11 素数で only_model=4,2,2,4、k=89..92 では
  p=2207..10459 の 14 素数で 4,2,2,4)。SAT は観測していない。
- W80/W83 のコア節 det≡0 は 698/698 と 229/229(失敗 0、累計 7079 節)。

## 限界

- 制限版は各 k で選んだ有限個の素数に対する計算。p≥2207 の全素数で
  k=4..92 が UNSAT とは証明していない。
- 「≤100 行」はテンプレートコアで ≤45 行だが、実 CNF のソルバ証明は 57 行(3251)まで。
  「実 CNF の証明」と「コアの証明」を混同しない。
- 2531/2647 の edge ファイルは全数再生成していない(17/43/101/503/2003 でのみ
  生成器とのバイト一致を確認)。2531/2647 は W47 の個数と既存ファイルに依拠。
- 反証は p≤2011 の有限計算による。p≥2207 の全素数への一般化はしない。
- p の閾値(p≤2011 で SAT、p≥2207 で UNSAT)はテスト範囲の観察であり、定理ではない。
- 任意の k でコアが UNSAT であることは証明されておらず、各 k の計算に依拠する。
