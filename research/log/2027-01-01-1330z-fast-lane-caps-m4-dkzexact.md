# 2027-01-01 1330z fast lane: Theorem DKZ-EXACT (K8444 次課題 (b) の全称証明)

## セッション

1330z fast lane (caps m=4 row)。repo 最新 main・AGENTS.md・
research/knowledge/README.md・未解決事項を確認のうえ、K8444 次課題 (b)
「DK-ZEROS 重複度公式の K8406 T-FACTOR からの全称証明」に着手。

## 成果: Theorem DKZ-EXACT (K8446・kind: proposition・status: proved)

主張: 全整数 a ≥ 6, v ≥ 1 で T0 = ⌊(a−1)/(v+1)⌋, t = T0+1 のとき
(i) d_k(0) = 0 for k ≤ T0 [K8406 DK-ZEROS 再導出]、
(ii) d_t(0) = NumL_a(a,t,v) [二項和崩壊: NumL(j) = 0 for j ≤ T0]、
(iii) NumL_a(a,t,v) = W·Q > 0 [T-FACTOR W/Q 正値]。
よって深さ0差分行の構造ゼロブロックは正確に [0, T0] で、
K8444 の重複度公式 T0+1 を a ≥ 6 で全称化。

証明: a = (t−1)(v+1)+1+r, u = v−r の置換で D = u^{\underline t},
E = u^{\underline{t−1}}, a−t−2v = v(t−3)+r。W ≥ 1 は各因子 tv−m ≥ 1。
Q > 0 はケース分析 (I) t ≥ v+2 / (II) t = v+1 / (III) t ≤ v
(u ≤ t−2, u = t−1, u ≥ t の3分割) で閉鎖。小 t は陽不等式:
t = 1 は Q = 3(a−5) > 0、t = 2 は u ≤ 2v−4 (a ≥ 6) で Q ≥ 12v−8 > 0、
t = 3 は (6,1,3) Q=84・(7,2,3) Q=468 の陽計算ピン。
t ≥ 4 は A·L の因子下界 4(t−1)^{2t} > (t−1)tE と C項 t^t > (t−1)tE
の支配不等式。ケース境界ピン (G7): (6,1,3) W=6,Q=84・(7,2,3)
W=360,Q=468・(13,3,4) Q=111888・(9,3,3) Q=1968・(6,2,2) W=24,Q=16。

## 機械検証 (kit caps-m4row-dkzexact-20270101)

- engine.py は caps-m4row frontier-deep kit の gold-standard と
  sha256 一致 (f92c0050…)。
- probe_dkzexact.py: 決定論的生成器 (タイムスタンプ除去・再実行で
  byte-identical、output md5 684265d3fe1cbb489286913f31c4e114、
  28,793 bytes、2.1s)。格子 2,250 + 疎 155 + DK-ZEROS 回帰 1,440 +
  差分表 xcheck 1,440 = 計 5,962 再計算チェック (総点数 15,584)、
  違反 0 0 0 0。
- verify_dkzexact.py: fail-closed 検証器。全ゲート独立再計算との
  比較 + 改竄テスト 10種 (lattice violations/npoints・spot t・
  spot violations・dkz checks・small-a sign/k・pin W/Q・xcheck)。
  実行結果: **recomputed checks: 5962 / tamper: 10/10 detected /
  ALL GATES PASS** (2.2s)。
- 小a 分類 (有限・機械): a=4 は v=1 でブロック [0,2] (d_3<0)、
  v ≥ 2 で [0,T0] かつ d_{T0+1}<0。a=5 は v ≤ 3 正値、v ≥ 4 で
  [0,1] かつ d_2>0。全称主張の外。

## 再現手順

    cd research/experiments/caps-m4row-dkzexact-20270101
    python3 scripts/probe_dkzexact.py     # census 再生成 (決定論的)
    python3 scripts/verify_dkzexact.py    # ALL GATES PASS + tamper 10/10

## クレーム規律

- a ≥ 6 全称部分: hand proof (proved)。機械ゲートは一貫性検査。
- 小a (4, 5) 分類・全 census 数値: 有限・機械導出 (computed/observed)。
- K8444 の帯同値 (負帯の全称化) は本項目では扱わず次課題 (c) として
  残す。

## 備考

- 並走 1230z fast lane が 13:59:38Z に K8445 (CONJ-BEATTY) を出版済み
  のため、本定理は K8446 として出版 (K 番号は出版直前に直接パス
  プローブで空き確認)。
- 11x11 empty board UNKNOWN / verdicts NOT consumed / WIN/LOSS
  adjudication is the chain owner's exclusive right.
- check.py/build.py not run (PC unreachable, scheduled task).
