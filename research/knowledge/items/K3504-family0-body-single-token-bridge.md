---
id: K3504
title: "族0ボディ = 単一トークン閉形式（高さシフト付き）の橋補題 — K3502基底y=1のK0832帰着の実現（proved）"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "family-0 body single-token bridge (2026-12-26): for ALL x>=1, z>=0, R>=0, bodyFor(0)(z,x,R) = v(x,z+1,R), where v is the K0832 single-token closed form (proved = H(R;(x);z)). The family-0 two-token body (even-Y body at Y=0, the B-child body of every y=1 fit-chain identity) IS the single-token truth at height z+1, for every row (merge d<=-1, diagonal d=0, band d=1, beyond d>=2). Additionally descrFam(0) rows d=0,1 (diag0/band0) equal bodyFor(0) rows by branch identity (hand-proved; machine-confirmed in K3503 addendum 6 check D), hence descrFam(0,zp,d,R-z,x) = v(x,z+1,R) on its rows: the fit-chain B entries for the y=1 ladder rows are true single-token game values. Proof: five-case branch comparison of the two explicit closed forms (row classes d<=0 / d=1 / d>=2 by parity of z), machine-checked 973,714 pts bad 0 total (B0 569,205 + wide 380,745 + corollary 15,708 + v-vs-brute-force sanity 8,056)"
relations:
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (全称証明済み)。本項目はvをfit鎖フレームワークへ接続する
- type: supports
  target: K3502
  note: 基底y=1のK0832帰着の橋。基底に残るのは族1のdescriptor=body (全行型) と族0のmerge/beyond行のdescriptor=body
- type: related
  target: K3503
  note: fit鎖恒等式のB子 (族0) は本補題により真の単一トークン値。addendum 6のcheck C/DはbodyFor(0)を使用しており、本補題により真値での検証であった
- type: extends
  target: K3490
  note: 族0 (=y=0) のボディ (makeEven(0)) が単一トークン真理 (高さ+1) と一致することの全称確認
artifacts:
- path: research/experiments/vertical-fiber-family0-single-token-bridge-20261226/report.md
  role: proof
  note: 手証明 (5ケース分岐比較) と明示形の正本
- path: research/experiments/vertical-fiber-family0-single-token-bridge-20261226/verify_family0_bridge.js
  role: verifier
  note: node移植版検証器 (check S/A/W/C、期待値つき、自己完結)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-family0-single-token-bridge-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本
- path: research/log/2026-12-26-family0-bridge.md
  role: log
  note: 発見・実行・出版の記録
scope: >-
  κ=1残余ゲームの2トークン族におけるy=0スライス (族0ボディ = makeEven(0)、K3490の
  偶数yボディのY=0インスタンス) と、K0832の単一トークン閉形式v(x,z,R) (高さz+1) の
  一致。量化は全 x>=1・全 z>=0・全 R>=0・全行 (d=x-zの全値)。両辺は明示閉形式であり、
  場合分け比較による全称証明と有限機械監査の双方で確認。標準11×11の空盤・二石rootは
  範囲外かつUNKNOWNのまま。
evidence: >-
  手証明: makeEven(0)の行別明示形 (merge d<=-1・対角 d=0・band d=1・beyond d>=2、
  z偶奇別) と v(x,z+1,·) の高さレジーム別明示形 (高レジーム z+1>=x+1 ⟺ d<=0・
  対角 z+1=x ⟺ d=1・中間 1<=z+1<=x-1 ⟺ d>=2) の5ケース分岐比較で全て一致。
  機械監査 (TSサンドボックス、決定性): (1) v vs 独立ブートフォース単一トークン再帰
  (A手 x→x-1・B手 トークン1除去でz+1・C手 z→z-1 XOR 1) 8,056点 bad 0 (vの読みと
  再帰意味論の独立検証)。(2) 定理B0本体 x=1..45・z=0..90・R=0..x+z+70 計569,205点
  bad 0。(3) 広域 x=46..60全掃引+x<=200・z<=130疎掃引 計380,745点 bad 0。
  (4) 系 descrFam(0,zp,d,R-z,x)=v(x,z+1,R) (d∈{0,1}) 計15,708点 bad 0。
  K3503追記6 check D (族0行を含む90,768点) はdescrFam(0)=bodyFor(0)の有限確認として
  本項目の手証明と独立に整合。有限監査は全称性の根拠ではなく、全称性は分岐比較による。
---

# 族0ボディ = 単一トークン閉形式の橋 (proved)

## 主張

**定理B0 (橋).** すべての x>=1, z>=0, R>=0 について
bodyFor(0)(z,x,R) = v(x, z+1, R)。
ここで bodyFor(0) = makeEven(0) (K3490の偶数yボディのY=0インスタンス)、
v(x,z,R) = H(R;(x);z) のK0832単一トークン閉形式 (全称証明済み)。

**命題D0.** descrFam(0,zp,d,off,x) (d=0: diag0、d=1: band0) は bodyFor(0) の同行と
分岐ごとに一致する。

**系.** descrFam(0,zp,d,R-z,x) = v(x,z+1,R) (d∈{0,1})。fit鎖恒等式のy=1ラダー行に
おけるB子記述子は真の単一トークンゲーム値である。さらにbodyFor(0)は全行
(merge・対角・band・beyond) で真の単一トークン値と一致するので、bodyFor(0)をB子に
使った全てのend-to-end機械確認 (K3503追記6 check Cのy=1ケース、70,227点 bad 0) は
真値での確認であった。

## 構造対応 (高さシフト z' = z+1)

- 族0のmerge行・対角行 (d<=0) ⟺ vの高レジーム (z'>=x+1、m=q(x))
- 族0のband行 (d=1) ⟺ vの対角スライス (z'=x)
- 族0のbeyond行 (d>=2) ⟺ vの中間レジーム (1<=z'<=x-1、m=q(z'))

族0にラダー行が存在しないこと (ladder範囲 1<=d<=0 は空) とvにラダー概念がないことが
ちょうど噛み合う。族0のband行が単一トークンゲームの対角スライスに一致するのが鍵。

## 証明

正本は[実験報告](../../experiments/vertical-fiber-family0-single-token-bridge-20261226/report.md)。
両辺の行別明示形を取り、5ケース (d<=-1 / d=0 / d=1 / d>=2 をz偶奇で細分け、R=0) の
分岐比較で全て一致。命題D0はdescrFam(0)の2行の明示形との分岐一致。

## K3502への接続

基底y=1の証明戦略は「B子は単一トークン(x,z+1)でK0832へ帰着」。本橋によりfit鎖の族0
成分はK0832の真値であることが確定した。基底y=1に残る作業:
(1) 族1のdescriptor=body (descrFam(1)の対角d=-1・ラダーd=0,1・band d=2、
descrBeyondGen(f=1)、merge記述子(f=1))。
(2) 族0のmerge/beyond行のdescriptor=body (descrBeyondGen(f=0)、merge記述子(f=0);
対応するボディ行は本橋で既に真値)。
(1)(2)が閉じれば、K3503定理1..8のy=1ケース (全行・全R>=1) とR帰納で
truth_1 = body_1 が全称成立する。帰納ステップ (y>=2) には全族のdescriptor=body
(K3502残り(b)) が別途必要。

## 限界

- 本項目はbodyFor(0)とdescrFam(0)の2行のみを閉じた。族1・族0merge/beyondの
  descriptor=bodyは未証明 (有限機械確認のみ)。
- K3502全体はopenのまま。y<=20の全称機体 (K1249) との記号一致は別課題。
  11x11 rootはUNKNOWN、verdicts not consumed、adoption-pending。
