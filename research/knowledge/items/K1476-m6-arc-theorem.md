---
id: K1476
title: "M_6 arc 定理 (h 偶奇二分法): GF(2^h) 上 M_6={(t^6,t,1)}+INF+N の相異なる 3 アフィン点が共線 <=> h 偶 (奇数 h では M_6 は arc)。帰結として奇数 h では退化 quadric は k<=4 (line pair)・k<=2 (double line) で k>=5 の quadric はすべて conic [PROVEN・全称 (対称函数解析) + EXACT h in {3,4,5,6,7} 双原始多項式]"
kind: proposition
status: proved
topics: [geometry]
aliases:
- "[PROVEN・全称] M_6 arc 定理: 共線判定式 D=t1^6(t2+t3)+t2^6(t3+t1)+t3^6(t1+t2) が char 2 で D=(s1 s2+s3)(s1^4+s1^2 s2+s2^2) と因数分解される (Newton 再帰 p6=s1^6+s1^2 s2^2+s3^2、p7 より D=s1 p6+p7)。第 1 因子は判別式 (t1+t2)(t2+t3)(t3+t1) で相異なる限り非零。第 2 因子は s1=s2=0 (s3 の 3 つの立方根、1 の原始 3 乗根が必要) または s2/s1^2 が 1 の原始 3 乗根のときのみ零。両ルートとも 3|(q-1) <=> h 偶 を要求するので、奇数 h では D!=0 が常に成り立つ。"
- "[PROVEN・全称] 系 (退化 quadric 上界): INF 直線 (beta Y+gamma Z=0) はアフィン部分と 1 点、N 直線 (X=cZ) は t^6=c の根 gcd(6,q-1) 点 (奇数 h で 1) しか切らない。よって奇数 h では M_6 は arc で全直線が高々 2-secant、line pair は k<=4・double line は k<=2。k>=5 の quadric はすべて非退化 conic。K1475 の国勢観察 (q=8/32/128 で k>=6 退化 0 個) を全奇数 h に一般化。"
- "[EXACT h in {3,4,5,6,7}・双原始多項式] 偶数 h の特性化: 共線 3 点組はちょうど (q-1)/3 個の立方根 3 点組 {r,r*omega,r*omega^2} (q=16: 5・q=64: 21) と B-route (s2/s1^2 in {omega,omega^2}) の組 (q=16: 30・q=64: 1260)。直接計数 (全 3 点組の直線方程式判定) と特性化計数が全 field・両原始多項式で完全一致: q=8:0, 16:35, 32:0, 64:1281, 128:0。K1475 arc_test の計数を再現し、K1475 の CONJECTURE を定理として閉じた。"
relations:
- type: extends
  target: K1475
  note: K1475 が h=3,5,7 の EXACT 検証と CONJECTURE として残した「M_6 は奇数 h で arc」を対称函数解析で全称証明。国勢の退化 quadric パターン (奇数 h で k>=6 退化 0 個・偶数 h で最大 k=12) を arc 定理の系として説明。
- type: extends
  target: K1472
  note: char 2 での退化 quadric の幾何 (line pair / double line / 1 点退化) と組み合わせ、「偽の高 k 配置は偶数 h に特有」という二分法を確定。
artifacts:
- path: research/experiments/ag2q-m6-arc-theorem-20261130/PROOF.md
  role: proof
  note: Newton 再帰による因数分解の完全証明、立方根トレードオフ (3|(q-1) <=> h 偶)、INF/N 直線解析、系、偶数 h 特性化、制限
- path: research/experiments/ag2q-m6-arc-theorem-20261130/arc_theorem.py
  role: verification
  note: 恒等式 500 例/field/modulus、全 3 点組の直接計数 vs 特性化計数の完全一致、奇数 h の零個 assert。ARC_THEOREM_OK

## 命題

GF(2^h) 上の M_6={(t^6,t,1): t in GF(q)}+INF+N について、相異なる
---
3 アフィン点が共線するのは h が偶数のとき、かつそのときに限る
(全称)。特に奇数 h では M_6 は arc であり、任意の直線は高々
2 点で M_6 と交わる。系として奇数 h では line pair は k<=4、
double line は k<=2 であり、k>=5 の quadric はすべて非退化 conic
になる。偶数 h では共線 3 点組はちょうど (q-1)/3 個の立方根 3 点組
{s3 の 3 立方根} と B-route 組 (s2/s1^2 が 1 の原始 3 乗根) に
分類される。

## 対象範囲

定理・系は h について全称 (すべての奇数 h)。計算機検証は
h in {3,4,5,6,7}・各 2 つの原始多項式に限る。

## 根拠

- 手証明: 共線判定式 D=t1^6(t2+t3)+t2^6(t3+t1)+t3^6(t1+t2) を
  Newton 再帰で対称函数展開し D=(s1 s2+s3)(s1^4+s1^2 s2+s2^2) を
  導出。第 1 因子は判別式 (相異なる限り非零)、第 2 因子の零は
  両ルートとも 1 の原始 3 乗根の存在 (3|(q-1) <=> h 偶) を要求
  するので奇数 h では D は非零。INF/N 直線の secancy 解析と
  合わせて arc を得る。
- 計算機検証 (arc_theorem.py): 恒等式を 500 例/field/modus、
  全相異なる 3 点組で直接計数と特性化計数が完全一致
  (0/35/0/1281/0)、両原始多項式で同一、3 走同一。
  K1475 arc_test の計数を再現。

## 限界 (過大主張の排除)

- B-route 計数の一般式 (q=16: 30, q=64: 1260) は計算機確認のみで
  理論説明は open。
- d 一般 (M_d の arc 条件) は本項の対象外 (K1477 の実験マップ参照)。
- 11×11 空盤 (19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class) は全時点 UNKNOWN のまま (verdict 不消費)。
