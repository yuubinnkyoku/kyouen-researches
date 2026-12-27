---
id: K3505
title: 族1記述子=ボディ橋 (descrFam(1)=makeOdd(1)) とK3502基底y=1の完成
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases: [family1-descriptor-body-bridge]
relations:
  - type: depends_on
    target: K3490
    note: ボディ定義 (makeOdd/makeEven/bodyFor)
  - type: depends_on
    target: K3503
    note: descrFam定義・y=1全行のfit鎖恒等式 (定理1..8)・merge記述子P_S
  - type: depends_on
    target: K3504
    note: 族0橋 (descrFam(0) 2行、bodyFor(0)=v(x,z+1,·) 全行)
  - type: depends_on
    target: K0832
    note: 単一トークン閉形式 Hs(R,x,z)=v(x,z,R)
  - type: depends_on
    target: K3506
    note: beyond行の全称 descrBeyondGen=body (系A2の変換で使用)
  - type: supports
    target: K3502
    note: 基底y=1を完成させ、残課題を帰納ステップの descrFam=body (f>=2) のみに絞る
artifacts:
  - research/experiments/vertical-fiber-family1-descr-bridge-20261227/report.md
  - research/experiments/vertical-fiber-family1-descr-bridge-20261227/verify_family1_bridge.js
  - research/experiments/vertical-fiber-family1-descr-bridge-20261227/output/audit.json
scope: 2トークン縦ファイバー族 y=1 (descrFam(1) の全行 d∈{-1,0,1,2})
evidence: 手証明 (8ケース明示形照合) + 機械監査 531,967点 bad 0 (新規取得正本で再実行・再現)

## 主張

**定理A1.** すべての d∈{-1,0,1,2} (族1の対角/merge行・ラダー行・band行)、
z>=0 で x=z+d>=1、R>=0 において descrFam(1, par(z), d, R-z, x) = makeOdd(1)(z,x,R)。

**系A2 (K3502基底y=1).** K0832・K3504・K3503定理1..8・定理A1・K3506 を前提に、
fit鎖帰納 (x+z強帰納 + R帰納) により H(R;(x,1);z) = bodyFor(1)(z,x,R) が全称成立。

## 証明の骨子

- 定理A1: descrFam(1) の8ケース (d×zp) の明示形を makeOdd(1) の行別明示形と照合。
  d=2, zp=0 の tail の x偶条件はパリティ連鎖 (z偶∧d=2 ⟹ x偶) で吸収。R=0 は規則不活性。
- 系A2: ゲーム再帰 T(x,z,R)=mex{A,B,C} とK3503の記述子fit鎖を、A子は descrFam(1)
  (定理A1)・descrBeyondGen(1) (K3506)・merge P_{S-1} (定義的)、B子は族0
  (K3504 B0・D0)、C子は descrFam(1)/descrBeyondGen(1)/P_{S'} で変換し、
  帰納仮説で truth と一致。

## 意義

K3502 (全y閉形式予想) のうち基底 y=1 が確定し、残課題は帰納ステップ用の全称
descrFam=body (f>=2、全行 d=-f..f+1) のみになった。y=2 の恒等式のB子変換も確定。

## 限界

- K3502全体は open (帰納ステップ descrFam=body f>=2 未証明)。
- node検証器は公開時点でネイティブ未実行 (軽量環境)。
- 11x11 root: UNKNOWN、verdicts not consumed、adoption-pending。
