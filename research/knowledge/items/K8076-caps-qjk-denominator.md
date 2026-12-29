---
id: K8076
title: CAPS Q_jk 分母の一般閉形式定理 (全 jk ≥ 3、num/cross 両族) — Q_jk = 2^⌈(jk−2)/2⌉(t−1)∏(2t−2i−1)、gcd の完全決定による証明、Q 根なし正が構造的事実化、K8075 の分母共有観察を一般定理に昇格
kind: proposition
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: depends_on
  target: K8062
  note: num 族 R の engine 恒等式 (num_j = C(2t−2,t−2)P/Q − (5+j)) が前提。定理Q の対象はこの R の簡約分母
- type: depends_on
  target: K8073
  note: cross 族 R の engine 恒等式 (Δ_jk = A·P/Q + (3−jk)) が前提
- type: generalizes
  target: K8075
  note: 構造観察 Z10 (Q^num_j = Q^cross_{j+2}、j=1..12 の機械確認) を全 j ≥ 1 の定理に昇格 (系C1)
- type: related
  target: K8074
  note: W6 で NUM_Q j=1..12・CROSS_Q jk=4..14 の出版表が閉形式と完全一致することを回帰確認
- type: related
  target: K8061
  note: cross 族の分母構造の源は K8061 観察D で遡る (K8073 が定理昇格済み)。定理Q はその分母側の全 jk 完全決定
artifacts:
- path: research/experiments/caps-qjk-denominator-20261229/README.md
  role: proof
  note: 定理Q・証明骨子 (P1-P5)・系C1-C3・ゲート一覧・スコープ明記 (P_jk 分子閉形式・cross(j) 全 j 証明・q*_13 以降・2^{j−1} オフセットの理由・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-qjk-denominator-20261229/scripts/verify_qjk_denominator.py
  role: verifier
  note: W1-W9 fail-closed 機械検証 (FF 分解 n=1..30・FF 部共有構造・B 線形性 jk=3..32・gcd 三本柱 exact・導出 Q = 閉形式 jk=3..32 両族・出版表回帰・engine 回帰 224 点・分母共有 j=1..30・根包含)
- path: research/experiments/caps-qjk-denominator-20261229/output/qjk_denominator_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true)
- path: research/experiments/caps-qjk-denominator-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: 全 jk ≥ 3・num/cross 両族。(定理Q) 簡約分母 Q_jk = 2^⌈(jk−2)/2⌉(t−1)∏_{i=1}^{⌊(jk−2)/2⌋}(2t−2i−1) が repo 導出規約のもと厳密に成立 (スカラー違いでない)。deg Q = ⌊jk/2⌋・LC(Q) = 2^{jk−2}・P モニック deg ⌊jk/2⌋+1。(系C1) Q^num_j = Q^cross_{j+2} ∀j≥1。(系C2) Q_jk の根は {1}∪{i+1/2} に含まれ ((jk−1)/2,∞) で根なし・[jk,∞) で正。(系C3) 次数・先頭係数公式。証明: (P1) FF(2t−2,n)=2^⌈n/2⌉FF(t−1,⌈n/2⌉)∏奇因子、(P2) 両族 FF 部 = FF(t−2,n−1)(t²+t−2n−2)、(P3) B_num=(1−2jk)t+(jk+2)・B_cross=(3−2jk)t+(jk+2)、(P4) gcd(num_total,(t−1)FF(2t−2,n)) = FF(t−1,⌈n/2⌉) の完全決定 ((t−1)² と奇因子は割らないことを含む)、(P5) 帰結。各歩を W1-W9 で jk=3..32 (一部 n=1..30) にわたり機械確認
  not_claimed: 分子 P_jk の閉形式 (P_jk = num_total/FF(t−1,⌈n/2⌉) は導出表示であって係数の一般式ではない)、cross(j) = q*_{j−2} − 2^{j−1} の全 j 証明、q*_13 以降の閾値、交差オフセット 2^{j−1} の理由、w ≥ 4、d=1/d=0 ティア、11×11 (verdicts 不消費)
evidence: W1-W9 ALL GATES PASS (FF 分解 n=1..30・FF 部組み合わせ両族・B 線形性と R 分解 jk=3..32・gcd 三本柱 (整除・t=1 評価値 2(B(1)−n)(−1)^{n−1}(n−1)! の exact 一致・半整数点非ゼロ)・導出 Q と閉形式の完全一致 jk=3..32 両族・K8062-K8075 出版 Q 表回帰・engine 回帰 224 点 (決定点 t=47130/51226/102432/110624 含む)・分母共有 j=1..30・根包含と正値 jk=3..20)。検証器: caps-qjk-denominator-20261229
---

# K8076: Q_jk 分母の一般閉形式定理 (全 jk ≥ 3、両族)

## 定理Q

n = jk − 2。K8062/K8073 の導出パイプラインで使う有理式
(num 族: R_num(jk,t) = 2(2t−1)/(t−1) + (t−jk)(2t−1)/(t−1) +
2FF(t−2,n)/FF(2t−2,n) + tFF(t−1,n)/FF(2t−2,n) − (4+2t)、
cross 族: R_cross(jk,t) = −2 + (6−t−jk)t/(t−1) + (t−jk) +
2FF(t−2,n)/FF(2t−2,n) + (t−1)tFF(t−2,n−1)/FF(2t−2,n)、
いずれも engine と恒等式検証済み) の簡約分母 Q_jk は、族に
よらず厳密に

```
Q_jk = 2^⌈(jk−2)/2⌉ · (t−1) · ∏_{i=1}^{⌊(jk−2)/2⌋} (2t−2i−1)
```

deg Q_jk = ⌊jk/2⌋、LC(Q_jk) = 2^{jk−2}、P_jk はモニック deg ⌊jk/2⌋+1。
例: jk=14 → 64(t−1)(2t−3)(2t−5)(2t−7)(2t−9)(2t−11)(2t−13)
= K8075 の NUM_Q[12] = CROSS_Q[14]。

## 証明骨子 (P1-P5)

- **(P1)** FF(2t−2,n) = 2^⌈n/2⌉·FF(t−1,⌈n/2⌉)·O_n、
  O_n = ∏_{i=1}^{⌊n/2⌋}(2t−2i−1)。n 個の因子 2t−2−i (i=0..n−1) を
  i の偶奇で分割: 偶 i=2m → 2(t−1−m) (m=0..⌈n/2⌉−1)、奇 i=2m+1 →
  2t−2m−3 (m=0..⌊n/2⌋−1)。
- **(P2)** 両族の FF 項は同じ形にまとまる:
  2FF(t−2,n) + tFF(t−1,n) = 2FF(t−2,n) + (t−1)tFF(t−2,n−1)
  = FF(t−2,n−1)(t²+t−2n−2)。FF(t−2,n) = FF(t−2,n−1)(t−n−1)・
  FF(t−1,n) = (t−1)FF(t−2,n−1) による。
- **(P3)** 有理部は 1 次式: B_num(t) = (1−2jk)t + (jk+2)、
  B_cross(t) = (3−2jk)t + (jk+2) (差 = 2t)。共通分母
  D = (t−1)FF(2t−2,n) 上で
  num_total = B(t)FF(2t−2,n) + (t−1)FF(t−2,n−1)(t²+t−2n−2)。
- **(P4) gcd の完全決定**: gcd(num_total, D) = FF(t−1,⌈n/2⌉)。
  - (a) t=1: 第1項は FF(0,n) の i=0 因子、第2項は (t−1) 因子で 0。
    t=c ∈ [2,⌈n/2⌉]: 第1項は FF(2c−2,n) の i=2c−2 因子
    (c ≤ ⌈n/2⌉ ≤ (n+1)/2 より存在)、第2項は FF(c−2,n−1) の
    m=c−2 因子 (c ≤ n より存在) で 0。⟹ FF(t−1,⌈n/2⌉) | num_total。
  - (b) (t−1)² ∤ num_total: num_total/(t−1) の t=1 値は
    2(B(1)−n)(−1)^{n−1}(n−1)!。B_num(1) = 1−n・B_cross(1) = 3−n で
    それぞれ 2(1−2n)・2(3−2n) 倍、n ≥ 1 で非ゼロ。
  - (c) 奇因子 (2t−2i−1) ∤ num_total (i=1..⌊n/2⌋): t=i+1/2 で
    第1項は FF(2i−1,n) の j=2i−1 因子 (i ≤ n/2) で 0、第2項は
    (i−1/2)·FF(i−3/2,n−1)·((i+1/2)²+i+1/2−2n−2)。3 因子は非ゼロ:
    i ≥ 1、半整数シフトの FF に零因子なし、最後の因子が 0 なら
    4i²+8i−5 = 8n だが左辺 ≡ 3 (mod 4)・右辺 ≡ 0 (mod 4)。
  - (d) D の根は t=1 (重複 2)・整数 c ∈ [2,⌈n/2⌉] (重複 1)・
    半整数 i+1/2 (重複 1) のみ。(a)-(c) が各根の gcd 内重複を
    すべて確定する。
- **(P5)** Q_jk = D/gcd = 2^⌈n/2⌉(t−1)O_n (スカラーまで)。num_total
  の先頭項は第2項 (deg n+2 > 第1項の n+1) なので
  P_jk = num_total/FF(t−1,⌈n/2⌉) はモニック・deg ⌊jk/2⌋+1。
  規約のスカラー固定で閉形式と厳密一致 (W5 が jk=3..32・両族で
  完全一致を計算確認)。

## 系

- **(C1)** Q^num_j = Q^cross_{j+2} (∀j ≥ 1)。K8075 観察 Z10
  (j=1..12) の一般化。
- **(C2)** Q_jk の根 ⊆ {1} ∪ {i+1/2 : 1 ≤ i ≤ ⌊(jk−2)/2⌋}。
  特に ((jk−1)/2, ∞) で根なし・[jk, ∞) で正。**各キットの
  Sturm「Q 根なし正」検査は不要になった** (q*_13, cross(15), … の
  延長は P 側の根解析とマグニチュードだけ)。
- **(C3)** deg Q = ⌊jk/2⌋、LC(Q) = 2^{jk−2}、deg P = ⌊jk/2⌋+1、
  P モニック。K8062/K8073/K8074/K8075 の次数表の説明。

## 検証 (W1-W9、fail-closed、ALL GATES PASS)

- W1: (P1) FF 分解恒等式、n=1..30
- W2: (P2) FF 部組み合わせ、両族・n=1..30
- W3: (P3) B 線形性 + R = B/(t−1) + FF部 分解検証、jk=3..32・両族
- W4: (P4) gcd 三本柱 ((a) 整除 (b) t=1 評価値 exact 一致
  (c) 半整数点非ゼロ)、jk=3..32・両族
- W5: 導出 Q = 閉形式・P モニック・次数・LC、jk=3..32・両族
- W6: K8062-K8075 出版 Q 表 (NUM_Q j=1..12・CROSS_Q jk=4..14) 回帰
- W7: 閉形式 Q で engine 回帰 (num j=1..14・cross jk=4..16 グリッド
  + 決定点 47130/51226/102432/110624、224 点)
- W8: (C1) 分母共有、j=1..30
- W9: (C2) 根包含・((jk−1)/2,∞) 根なし・[jk,jk+10] 正、jk=3..20
