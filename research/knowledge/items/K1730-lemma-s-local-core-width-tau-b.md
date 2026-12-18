---
id: K1730
title: 局所部分問題 LP の UNSAT は candidate-B の F_d の UNSAT を導き、局所 core 幅 τ_B は p=2647・k=13..44 を被覆する
kind: proposition
status: needs-review
topics: [geometry, maximum-safe, search-methods]
aliases: []
relations:
- type: depends_on
  target: K0717
  note: τ_B の被覆対象となる candidate-B(p=2647) の 100k/d 掃引
- type: depends_on
  target: K0712
  note: 固定原点・一完全対の reduced 符号化
- type: depends_on
  target: K0718
  note: B_d によるモデル集合の分割(補題S は F_d 単位で述べる)
- type: supports
  target: K1959
  note: W≤20 の τ_B に加え、W85/W87 が全窓での W* を p=2207/2531/2647/3251 で決定
artifacts:
- path: research/experiments/w85-taub-nonlocal-wstar-omp-20261217/output/w85_tau_table.json
  role: data
  note: p=2207 の全窓 W* 表(k=9..13、W*=1081/11 を含む)
- path: research/experiments/w87-wstar-other-primes-omp-20261217/output/w87_tau_p2647_main.json
  role: data
  note: p=2647 の k=10..13 W* スキャン(他素数比較)
- path: research/experiments/parabola-p2207-no-equality-witness-20261107/output/w7-assump-2647-1322-full100k.json
  role: data
  note: τ_B の真陽性・偽陰性判定に使う candidate-B 掃引 1,323 レコード
- path: research/experiments/cross-prime-k-window-20261118/checks/local_cnf.py
  role: solver
  note: 局所節集合の生成(edge_quadruples を V に制限して呼ぶ)
- path: research/experiments/cross-prime-k-window-20261118/output/wstar_law.json
  role: data
  note: equality core 幅 W_E(k)(空対説反証の比較に使用)
- path: research/log/2026-12-06-x1-x2-lemmas-omp.md
  role: log
  note: 補題S の証明と τ_B の実測・比較表(W58 §3.1, §5.2, §8)
scope: 補題S は candidate-B 符号化の F_d 一般(証明)。τ_B は p=2207/2647/3251、W≤20、k≤51 の有限全探索(計算)。W≤20 を超える全窓の W* は W85/W87 で p=2207 k=9..13 と p=2531/2647/3251 k=10..13 を測定し、K1959 に記録する。candidate-B の実測 UNSAT は p=2647・size=1322・(1,1,3)・100k/d 予算の掃引に限る。
evidence: 補題S は W58 §3.1 の証明(証明済み)。τ_B の表と被覆は W58 §5.2 の全探索(計算検証、外部 verifier 未使用)。candidate-B の UNSAT/UNKNOWN は K0717 の掃引記録で、単体の DRAT ではない(K0724)。W61 ドラフト K9001 を再採番したもの。
---
## 命題

### 補題S(証明済み)

V を対の集合で d∈V とする。LP(V,d) を次で定める:

- B_d は真。
- 各 v∈V\{d} は L/H/N のいずれか 1 つ。
- V 内の N は高々 3 個。
- kept 辺 Q であって、0 と d/p−d を除いた残りの点がすべて ±V に入るものに対し、
  節「残りの点のうち少なくとも 1 つは選択されない」を課す。

**主張**: LP(V,d) が UNSAT なら F_d も UNSAT。

**証明**(W58 §3.1): F_d のモデル M を仮定する。M は各対に exactly-one を満たすので
V の各対は B/N/L/H のいずれか 1 つ。大域で B はちょうど 1 個、B_d が真なので
V\{d} に B はない。大域で N はちょうど 3 個なので V 内の N は高々 3 個。
LP の各節は F_d の該当節から 0 と d の項を除いたもので、M はその節を満たすから、
M の V への制限は LP(V,d) のモデル。矛盾。∎

**系**: C(d) :=「ある W≤20 で LP([h−W,h], d) が UNSAT」は F_d の UNSAT を導く。
solver 非依存の組合せ条件である。

**方向の限定**: 十分方向のみ。必要性(短い反証 ⇒ 局所 core)は一般に偽で、
大域基数制約や窓外の辺を使えるため局所 core を要求できない。

### τ_B(計算検証)

τ_B(k) = min{ W : LP_W(d) が UNSAT }(W≤20、なければ ∞)。

| p | τ_B 有限な k | 上端 |
|---|---|---|
| 2207 | 13..40 | 40 |
| 2647 | 13..44 | 44 |
| 3251 | 13..48 | 48 |

- 幅の値は 3 素数で k≤40 まで完全一致。τ_B は p 非依存。
- 上端は first_all_wrap−1 と一致(41−1, 45−1, 49−1)。
- candidate-B(p=2647)の実測 UNSAT は k=7..44。比較:
  - 真陽性 32 点(k=13..44)。
  - 偽陽性 0(評価した k≤51 で、τ_B 有限の k はすべて実測 UNSAT)。
  - 偽陰性 6 点(k=7..12。実測 UNSAT、τ_B=∞)。
  - k=0..6 と k=45..51 は実測 UNKNOWN、τ_B=∞(矛盾しない)。
- 窓 38 点に対する被覆は 32/38。
- k≥52 の τ_B は未計算(W≤20 の走査は k≤51 まで)。散発 29 点(k≥472)は
  τ_B **未評価**であり「C が偽だから説明しない」とは言えない。

## 限界

- 補題S は UNSAT の含意のみ。LP の UNSAT を F_d の短い DRAT に持ち上げる長さ評価は
  W58 で [INFERENCE] と明記され、DRAT は生成・検証していない。
- τ_B の UNSAT は有限 CSP の全探索であり DRAT ではない。外部 verifier は通していない。
  このため status は proved ではなく needs-review とする。
- 偽陰性 6 点(k=7..12)の存在により、τ_B は X1 の C(d) の**十分条件の具体化**に留まる。
  必要性(下界)は未証明(X1 未決)。X2 も未決。
- 後続の C4 実験(W64/W65/W73/W74)で p=2207 candidate-B の 100k 判定地図は変わったが、
  本項の τ_B 被覆対象(p=2647 の K0717 掃引)はそのまま。
- W≤20 の表で τ_B=∞ と書いた k は「窓幅 20 以下に core がない」の意味であり、
  大域 core の不在を意味しない。W85/W87 は p=2207 の k=10..12 で W*=1081、
  k=13 で W*=11 を DRAT VERIFIED で確定し、p=2531/2647/3251 でも k=10..12 は
  約 1100–1490 の巨大窓、k=13 は 4 素数共通で W*=11 だった(K1959)。
