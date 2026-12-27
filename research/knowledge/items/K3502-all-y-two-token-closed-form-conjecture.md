---
id: K3502
title: "全y>=1 2トークン閉形式定理（K3490のy>=21量化制限の撤去・proved）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "all-y two-token closed-form THEOREM (proved 2026-12-27): for EVERY integer y>=1, H(R;(x,y);z) is given exactly by the parity-selected Y-parametric body of K3490 (even-y body if y even, odd-y body if y odd) for all x>=y, z>=0, R>=0. Proof complete: base y=1 by K3505 Corollary A2 (family-0 bridge K3504 + family-1 descriptor=body K3505 A1 + beyond K3506 + definitional merge P_S + K3503 thms at y=1), induction step at the descriptor level for ALL y>=1, all rows, all R>=1 by K3503 Theorems 1-8, and the LAST remaining conversion descrFam(f)=bodyFor(f) for ALL f>=1, all rows d in [-f,f+1] by K3507 Theorem U (hand proof by row-class x zp x par(f) branch comparison + native machine audit 196,569,239 comparison points bad 0 incl. raw-engine end-to-end f=2..10 and sampled f up to 10000). K3507 Corollary U2 assembles the full induction (strong induction on s=x+y+z with R-induction; every child drops to s-1 and its body value equals its descriptor value by K3507/K3506/definitional-P_S/K3504/K3505) to give H(R;(x,y);z)=bodyFor(y)(z,x,R) for ALL y>=1, x>=y, z>=0, R>=0. Consequence: the two-token residual family is closed-form-solved for all y>=1. The standard 11x11 empty-board and two-stone roots remain UNKNOWN and out of scope"
relations:
- type: extends
  target: K3490
  note: 量化範囲を y>=21 から y>=1 へ拡張し、定理として証明完了。ボディ・均一構造則5件はK3490の定義をそのまま使用
- type: depends_on
  target: K0832
  note: 証明の基底。y=1のB子は単一トークン(z+1)で、K0832帰着+族0ボディ橋 (K3504) を使用
- type: depends_on
  target: K3492
  note: 統一pin規則補題。恒等式のpinケースを1つに減らす
- type: depends_on
  target: K1025
  note: 2トークンtail規則 R>=x+y+z+1 => (x+y) mod 2 は|X|=2全称として証明済み (K3487 canonical)
- type: depends_on
  target: K3501
  note: 予想段階の観測証拠の本体 (y=1..24エンジン一致・y=1..60恒等式・y<=10000サンプル、すべて bad 0)
- type: depends_on
  target: K3503
  note: 帰納ステップ (fit鎖恒等式) の記述子レベル全称証明 (定理1..8、全y>=1・全行・全R>=1)
- type: depends_on
  target: K3504
  note: 基底y=1のK0832帰着の橋 (族0ボディ=v(x,z+1,·)、全行、全称証明済み)
- type: depends_on
  target: K3505
  note: 基底y=1の完成 (定理A1: descrFam(1)全行=makeOdd(1)、系A2: H(R;(x,1);z)=bodyFor(1) 全称)
- type: depends_on
  target: K3506
  note: beyond行の全称 descrBeyondGen=body (全f>=0・全d>=f+2、手証明+1,729,606点 bad 0)
- type: depends_on
  target: K3507
  note: 最後の変換ギャップを閉じた全称定理 (descrFam(f)=bodyFor(f)、全f>=1・全行d∈[-f,f+1]、手証明+196,569,239点 bad 0) と系U2 (全帰納の組立)。K3502を予想から定理へ昇格
- type: related
  target: K1249
  note: y=1..20全称機体との記号一致は副課題 (K3502証明完了により、全y>=1でボディ=真理が出たので有限照合課題に格下げ)
artifacts:
- path: research/experiments/vertical-fiber-descr-body-universal-20261227/report.md
  role: proof
  note: 定理U・系U2の手証明正本 (K3502完成の最終段階)
- path: research/experiments/vertical-fiber-descr-body-universal-20261227/verify_descr_body_universal.js
  role: verifier
  note: U1..U6機械監査 (196,569,239照合点 bad 0、期待値固定)
- path: research/experiments/vertical-fiber-descr-body-universal-20261227/output/audit.json
  role: data
  note: 機械監査の実測値正本
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/report.md
  role: proof
  note: 予想段階の全yセンススの正本記録
- path: research/log/2026-12-26-all-y-census.md
  role: log
  note: 予想の起案経緯の記録
- path: research/log/2026-12-27-descr-body-universal.md
  role: log
  note: 証明完成の記録
scope: >-
  κ=1残余ゲームH(R;X;z)の2トークン族X=(x,y)について、すべての整数y>=1に対しGrundy値が
  yの偶奇で選ばれるYパラメトリック閉形式ボディ (K3490の2ボディ、正本cand25.js/cand26.js)
  で正確に与えられるという定理 (proved)。量化は全 x>=y・全 z>=0・全 R>=0。
  K3490との差分は量化範囲のみ (y>=21 -> y>=1)。標準11×11の空盤・二石rootは範囲外かつ
  UNKNOWNのまま。
evidence: >-
  証明 (全称、手証明+機械監査): 基底y=1はK3505系A2 (族0橋K3504・族1記述子=ボディK3505
  定理A1・beyond K3506・定義的merge P_S・K3503定理1..8のy=1行)。帰納ステップはK3503
  定理1..8 (記述子レベル、全y>=1・全行・全R>=1)。変換 descrFam(f)=bodyFor(f) (全f>=1・
  全行d∈[-f,f+1]) はK3507定理U (手証明+ネイティブ機械監査196,569,239照合点 bad 0:
  密f=1..60・疎f=1..100・生エンジンend-to-end f=2..10・pin範囲f=1..200・大f標本
  f<=10000・記述子恒等式再錠y=2..16)。系U2がs=x+y+z強帰納+R帰納で全y>=1を組み立てる。
  予想段階の観測証拠 (K3501): y=1..24エンジン一致・y=1..60恒等式・y<=10000サンプル、
  すべて bad 0。反例は存在しない (全称証明済み)。
---

# 全y>=1 2トークン閉形式定理 (proved)

## 主張

すべての整数 y>=1 について、2トークン残余ゲーム H(R;(x,y);z) のGrundy値は、
y の偶奇で選ばれる Y パラメトリックボディ (K3490の2ボディ) で正確に与えられる:

- y 偶数 -> 偶数y系ボディ (cand22 -> cand24 -> cand26 系統)
- y 奇数 -> 奇数y系ボディ (cand21 -> cand23 -> cand25 系統)

量化は全 x>=y・全 z>=0・全 R>=0。K3490との差分は y>=21 制限の撤去のみ。

## 証明

全称証明 (2026-12-27 完了)。構成:

1. 基底 y=1: K3505系A2。族0ボディ=v(x,z+1,·) (K3504、全行)、族1 descrFam(1)=
   makeOdd(1) (K3505定理A1、全行)、beyond行 (K3506)、merge記述子P_Sは定義的に
   ボディmerge枝、K3503定理1..8のy=1行と組み合わせて x+z強帰納+R帰納で
   H(R;(x,1);z) = bodyFor(1)(z,x,R) が全称で従う。
2. 帰納ステップ: 恒等式 mex(A,B,C) = body_y の記述子レベル全称証明 (K3503定理1..8、
   全y>=1・全行・全R>=1)。pinケースはK3492で統一、tailケースはK3487/K1025。
3. 変換 (descrFam=body): K3507定理U。全f>=1・全行d∈[-f,f+1]・全z>=0・全R>=0で
   descrFam(f, par(z), d, R-z, x) = bodyFor(f)(z,x,R)。行種別×zp×f偶奇の場合分け
   による手証明+ネイティブ機械監査196,569,239照合点 bad 0 (生エンジンend-to-end
   f=2..10・大f標本f<=10000を含む)。beyond行はK3506、族0の2行はK3504、merge行は
   定義的P_Sで既に閉済み。
4. 組立 (K3507系U2): s=x+y+z強帰納+R帰納。子はA=(x-1,y,z) [x=y合流時(y,y-1,z)]、
   B=(x,y-1,z)、C=(x,y,z-1) ですべてs-1に減少し、子のボディ値=子の記述子値
   (定理U・K3506・定義的P_S・K3504/K3505) をK3503定理1..8に接続し、親のdescrFamを
   定理UでbodyForに戻す。全y>=1・全x>=y・全z>=0・全R>=0で閉形式が従う。

正本: [K3507](K3507-descr-body-universal.md)、
[実験報告](../../experiments/vertical-fiber-descr-body-universal-20261227/report.md)。

## 意義

- 2トークン残余ゲーム族が全y>=1で閉形式解決。y>=21制限は探索史の産物だった。
- descrFamの行規則が両ボディの行規則の統一記法であることが全称で確定し、
  K3503の記述子レベル証明全体が実ボディ値の証明に昇格した。

## 限界

- 量化は残余ゲーム族H(R;(x,y);z)に限る。標準11×11の空盤・二石rootの値は本結果からは
  従わずUNKNOWNのまま。verdicts不消費・adoption-pending。
- y<=20の全称機体 (K1249) とボディの記号一致は別課題 (本証明によりy>=1でボディ=真理が
  出たので、有限照合課題に格下げ)。
- generated/とREADME.mdの再生成・check.py/build.pyは未実行 (慣例開示)。
