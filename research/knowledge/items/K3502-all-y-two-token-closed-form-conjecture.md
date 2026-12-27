---
id: K3502
title: "全y>=1 2トークン閉形式予想（K3490のy>=21量化制限の撤去・conjectured・open）"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "all-y two-token closed-form conjecture (2026-12-26): for EVERY integer y>=1, H(R;(x,y);z) is given exactly by the parity-selected Y-parametric body of K3490 (even-y body if y even, odd-y body if y odd) for all x>=y, z>=0, R>=0. The y>=21 restriction of K3490 is an artifact of the exploration history: engine agreement now extends to y=1..24 (K3501), the fit-chain identity holds for y=1..60 on wide boxes and sampled to y=10000, and no observed boundary exists anywhere in y=1..10000. Proof strategy: base y=1 (B child is single_token(x, z+1), reduces to K0832 + finite case analysis of body_1) + symbolic proof of the fit-chain identity for all y>=2 (case structure uniform in Y, finite; the pin case is unified by K3492, the tail case is the |X|=2 specialization already proved as the canonical tail rule). Status 2026-12-26: the induction step (fit-chain identity) is now PROVED at the descriptor level for ALL y>=1, all rows, all R>=1 (K3503 Theorems 1-8: merge/diagonal/ladder/band/beyond rows + upper tail; y=1/y=2 ladder rows via 12 generic + 6 confluence zone tables). Remaining for K3502: (a) base y=1 - the K0832 bridge is now PROVED (K3504: family-0 body = single-token closed form v(x,z+1,.) for ALL rows, hand proof + 973,714 machine pts bad 0; descrFam(0) rows diag/band = v by hand); left for the base: descriptor=body for family 1 (all row types) and family 0 merge/beyond rows, (b) universal descriptor=body hand proof (currently finite machine-confirmed: ladder rows y<=40 plus family 0/1/2 rows 90,768 pts, band f<=15, beyond f<=16). Status 2026-12-27: the base y=1 is COMPLETE - K3505 Theorem A1 (descrFam(1)=makeOdd(1) on all descrFam(1) rows d=-1,0,1,2, hand proof, 531,967 machine pts bad 0 incl. an independent two-token recursion check) closes family-1 descriptor=body, K3506 (descrBeyondGen=bodyFor(f) for ALL f>=0, d>=f+2, hand proof, 1,729,606 machine pts bad 0) closes family-0/1 beyond rows and the beyond conversion of every family, family-0 merge rows are already true via K3504 B0, the merge descriptor P_S is definitionally the body merge branch, and K3505 Corollary A2 assembles the fit-chain induction (strong induction on x+z with R-induction) to give H(R;(x,1);z)=bodyFor(1)(z,x,R) for all x>=1, z>=0, R>=0. Remaining for K3502: ONLY the induction-step conversion, universal descrFam=body for f>=2, rows d=-f..f+1"
relations:
- type: extends
  target: K3490
  note: 量化範囲を y>=21 から y>=1 へ拡張した予想。ボディ・均一構造則5件はK3490の定義をそのまま使用
- type: depends_on
  target: K0832
  note: 証明戦略の基底。y=1のB子は単一トークン(z+1)で、body_1の正当性はK0832帰着+有限場合分析
- type: depends_on
  target: K3492
  note: 統一pin規則補題。恒等式のpinケースを1つに減らす
- type: depends_on
  target: K1025
  note: 2トークンtail規則 R>=x+y+z+1 => (x+y) mod 2 は|X|=2全称として証明済み (K3487 canonical)
- type: depends_on
  target: K3501
  note: 本予想の観測証拠の本体 (y=1..24エンジン一致・y=1..60恒等式・y<=10000サンプル、すべて bad 0)
- type: depends_on
  target: K3503
  note: 帰納ステップ (fit鎖恒等式) はK3503定理1..8で全y>=1・全行・全R>=1の記述子レベル証明完了 (追記6でy=1/y=2ラダー行も閉じた)。残る: 基底y=1とdescriptor=bodyの全称化
- type: depends_on
  target: K3504
  note: 基底y=1のK0832帰着の橋 (族0ボディ=v(x,z+1,·)、全行、全称証明済み)。descrFam(0)の2行も手証明済み。基底に残るのは族1全行型と族0merge/beyond行のdescriptor=body
- type: depends_on
  target: K3505
  note: 基底y=1の完成 (2026-12-27)。定理A1: descrFam(1)全行=makeOdd(1) (手証明+531,967点 bad 0)。系A2: fit鎖帰納 (x+z強帰納+R帰納) で H(R;(x,1);z)=bodyFor(1) 全称
- type: depends_on
  target: K3506
  note: beyond行の全称 descrBeyondGen=body (全f>=0・全d>=f+2、手証明+1,729,606点 bad 0)。基底の族0/1beyond行と帰納ステップのbeyond変換を閉じた
- type: related
  target: K1249
  note: y=1..20全称機体との記号一致は副課題 (観測上はy<=20でもエンジンと一致)
artifacts:
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/report.md
  role: proof
  note: 予想を支える全yセンススの正本記録
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/output/audit.json
  role: data
  note: 観測証拠の実測値
- path: research/log/2026-12-26-all-y-census.md
  role: log
  note: 予想の起案経緯の記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,y)について、すべての整数y>=1に対しGrundy値が
  yの偶奇で選ばれるYパラメトリック閉形式ボディ (K3490の2ボディ、正本cand25.js/cand26.js)
  で正確に与えられるという予想 (conjectured・open・未証明)。量化は全 x>=y・全 z>=0・全 R>=0。
  K3490との差分は量化範囲のみ (y>=21 -> y>=1)。標準11×11の空盤・二石rootは範囲外かつ
  UNKNOWNのまま。
evidence: >-
  K3501の全yセンスス: (1) y=1..24の各yでボディ=生エンジン (977,364点 bad 0、y=1は追加の
  広域191,880点 bad 0)。(2) fit鎖恒等式 y=2..60 (13,730,244点)・y=1 (169,781点、B子は
  エンジン単一トークン)・深箱 (5,563,728点)・大yサンプル y<=10000 (120,000点)・ランダム
  スイープ (50,000点)、すべて bad 0。(3) 連鎖論法により z<=40・x in [y,44]・R<=x+z+60 で
  y=1..44について body=truth が確定。K3490既存の証拠 (y=21,22全称・y=23..28 fit・y=27予言
  的中) は本予想の部分事例。y>=21を支持する観測上の境界はy=1..10000のどこにも存在しない。
  反例: 任意の (y>=1, x>=y, z>=0, R>=0) で生エンジンとボディが異なれば偽。
---

# 全y>=1 2トークン閉形式予想 (open)

## 主張

すべての整数 y>=1 について、2トークン残余ゲーム H(R;(x,y);z) のGrundy値は、
y の偶奇で選ばれる Y パラメトリックボディ (K3490の2ボディ) で正確に与えられる:

- y 偶数 -> 偶数y系ボディ (cand22 -> cand24 -> cand26 系統)
- y 奇数 -> 奇数y系ボディ (cand21 -> cand23 -> cand25 系統)

量化は全 x>=y・全 z>=0・全 R>=0。K3490との差分は y>=21 制限の撤去のみ。

## 証拠

K3501 (全yセンスス): y=1..24 エンジン一致・y=1..60 恒等式・y<=10000 サンプル、
すべて bad 0。y>=21 を支持する観測上の境界は存在しない。

## 証明戦略

1. 基底 y=1: B子は単一トークン(x, z+1)。K0832 (単一トークン全z閉形式) + body_1 の
   有限場合分析で body_1 = truth_1 を全称証明する。
   → K0832への橋はK3504で全称証明済み (族0ボディ = v(x,z+1,·)、全行)。
   fit鎖のB子 (族0) はラダー行で真の単一トークン値 (descrFam(0)の2行も手証明済み)。
   → 完了 (2026-12-27、K3505系A2)。族1全行型はK3505定理A1 (descrFam(1)=makeOdd(1))、
   族0/1beyond行はK3506、族0merge行はK3504定理B0 (全行=v)、merge記述子P_Sは定義的に
   ボディmerge枝 (両ボディで同一式)。K3503定理1..8 (y=1全行) とこれらの変換から
   x+z強帰納+R帰納で H(R;(x,1);z) = bodyFor(1)(z,x,R) が全称で従う。
2. 帰納ステップ (y-1 -> y, y>=2): 恒等式 mex(A,B,C) = body_y の記号証明。
   ケース構造は Y について一様で有限。pinケースは K3492 で1つに統一済み、
   tailケースは |X|=2 全称 tail 規則として証明済み。
   → 記述子レベルで完結 (K3503 定理1..8、2026-12-26)。全y>=1・全行・全R>=1。
   実ボディへの換算は descrFam=body・descrBeyondGen=body (有限機械確認) 経由で、
   その全称ハンド証明が残る。
   → beyond部分はK3506で全称完了 (全f>=0・全d>=f+2、手証明)。残るは descrFam=body の
   全称化 (f>=2、全行 d=-f..f+1) のみ。
3. 帰納は domain 内の R 帰納と併用する (子はすべて R-1)。

## 限界

予想 (open)。定理ではない。帰納ステップはK3503で記述子レベル完結し、基底y=1の
K0832への橋 (族0ボディ=単一トークン閉形式、全行) はK3504で全称証明済み
(族0のdiag/band行のdescrFam=bodyも手証明済み)。基底y=1は確定済み (2026-12-27、K3505系A2)。帰納ステップはK3503で記述子レベル完結し、
そのボディ換算のうちbeyond行はK3506で全fについて全称証明済み。残るのは descrFam=body
の全称化 (f>=2、全行 d=-f..f+1、現状は有限機械確認: ladder f<=40・族0,1,2行 90,768点・
band f<=15) のため status は conjectured のまま。y<=20の全称機体 (K1249) とボディの
記号一致は別課題。11x11 root は UNKNOWN のまま。
