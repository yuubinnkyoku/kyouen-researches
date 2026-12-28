---
id: K3598
title: "DEF1-D9 法則の2独立導出クロスバリデーション (0330z レーンの sig分割mu2 表 vs K3594 の parity統合mu2, s=11..30 全28,490族で法則間0不一致・両者ともengine一致、OOS s=31..34 は両法則とも37,644族bad=0)、s=10 エッジ層は42族中6族 ([5,3,2],[4,4,2],[4,3,3],[3,1^7],[2,2,2,2,1,1],[2,2,1^6]) がK3594エンベロープ(s>=11)外で拡張規則を要し自導出法則がs>=10全域をカバー (census 28,532 + OOS 37,644 + far-OOS 54,497 すべてbad=0, TAMPER 14/14, 独立Python xcheck 28,532 bad=0)、far-OOS s=35..37 (54,497族) で両法則ともbad=0となりDEF1-D9法則の検証エンベロープをs<=34からs<=37へ拡張、V3''/V3'''電池でDEF1-D10点H(s-1,X,s-11)がmex{def1d9claim A子, def1d8claim B子(K3596), 1^engine C子(DEF2-D10点H(s-2,X,s-12))}で再構成されs=12..30全28,434族badEngine=0 badClaim=0、DEF1-D10縦還元の残るengine依存はC子のみ"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "DEF1-D9 CROSSVAL + s=10 EDGE + FAR-OOS + V3''' (2026-12-28 0330z fast lane): DEF1-D9 点 H(s-1,X,s-10) の法則を0200zレーン (K3594, parity統合mu2, エンベロープs>=11) と0330zレーン (sig分割mu2, エンベロープs>=10) が独立に導出した。(1) クロスバリデーション: census s=11..30 全28,490族で法則間点一致0不一致、両法則ともengineと一致 (s=31..34 OOS 37,644族も両法則bad=0)。2つのmu2定式化は構造的に等価な再定式化。(2) s=10 エッジ: K3594の規則をs=10で評価すると42族中6族でengineと不一致 ([5,3,2]v=2, [4,4,2]v=0, [4,3,3]v=0, [3,1^7]v=0, [2,2,2,2,1,1]v=2, [2,2,1^6]v=0) — s=10はK3594の表明エンベロープ外なのでK3594の誤りではない。0330z導出はs=10を正しくカバーし、DEF1-D9法則のエンベロープはs>=10に拡張される。(3) far-OOS: s=35 (14,883) / s=36 (17,977) / s=37 (21,637) をチャンク分割fresh-process (単一プロセスはs>=35でOOM) で両法則とも検査し全bad=0 → DEF1-D9法則の検証エンベロープはs<=37。(4) V3''/V3''' 電池: DEF1-D10点 H(s-1,X,s-11) = mex{def1d9claim(s-1,A(X)) A子, H(s-2,X∖1,s-10) B子, 1^H(s-2,X,s-12) C子}。V3'' (B子engine) はs=11..30全28,490族badEngine=0 badClaim=0 (s=11はz=0でC子が存在しない構造を正しく処理)。B子点H(s-2,X∖1,s-10)はs_B=s-1>=11 (s>=12) のDEF1-D8点そのものなので、K3596のdef1d8claimでclaim化でき (V3''')、s=12..30全28,434族badEngine=0 badClaim=0。これによりDEF1-D10縦還元はA子・B子ともclaim-onlyとなり、残るengine依存はC子 (DEF2-D10点H(s-2,X,s-12)) のみ。K3593 (出力照合)・K3594 (A子)・K3596 (B子) の3法則が単一mexで整合することが確認された。VERIFICATION: すべてengine pin 865b2f71に対する有限完全列挙。TAMPER 14摂動全検出、独立Python xcheck (生再帰Hraw) s=10..30 28,532族0 bad。STATUS: 全称定理ではなく機械検証済み予想。エンベロープ: 法則一致s<=37 (s>=10), V3'''電池s<=30。NEXT: DEF2-D10点H(s-2,X,s-12)の法則化 (C子) でDEF1-D10縦還元が完全claim-only化。"
---

# DEF1-D9 クロスバリデーション・s=10 エッジ・far-OOS s<=37・V3''' 電池

0200z レーンが K3594 (DEF1-D9 法則) を出版したのと並行して、0330z レーンが
同じ法則を独立導出していた。重複出版を避け、本 item はその差分アドエンダム
を記録する (kit: `research/experiments/def1-d9-crossval-faroos-0330z-20261228/`)。

## 1. クロスバリデーション (crossval.js)

2つの独立導出 — K3594 の parity 統合 mu2 表 (エンベロープ s>=11) と
0330z の sig 分割 mu2 表 (エンベロープ s>=10) — は、census s=11..30
全 28,490 族で点一致 (0 不一致)。両者とも engine と一致し、OOS s=31..34
(37,644 族) も両法則 bad=0 (oos_dual.js)。mu2 の2定式化は構造的に等価。

## 2. s=10 エッジ層 (s10edge.js)

K3594 の規則を s=10 で評価すると 6 族で engine と不一致:
[5,3,2]v=2, [4,4,2]v=0, [4,3,3]v=0, [3,1^7]v=0, [2,2,2,2,1,1]v=2, [2,2,1^6]v=0。
s=10 は K3594 の表明エンベロープ外なので K3594 の誤りではない。
0330z 導出 (claims_def1d9.js) は s=10 を正しくカバー:
census s=10..30 全 28,532 族 bad=0、OOS s=31..34 37,644 族 bad=0、
TAMPER 14/14 検出、独立 Python xcheck (生再帰) 28,532 族 bad=0。
→ DEF1-D9 法則のエンベロープは s>=10 に拡張。

## 3. far-OOS s=35..37 (gen_chunks.js + dual_chunk_worker.js)

s=35 (14,883) / s=36 (17,977) / s=37 (21,637) を、単一プロセス OOM
(s>=35, ~1GB コンテナ) を回避するチャンク分割 fresh-process で両法則とも
検査: 全 bad=0 (計 54,497 族 × 2 法則)。
→ DEF1-D9 法則の検証エンベロープは s<=34 から s<=37 へ拡張。

## 4. V3''/V3''' 電池: DEF1-D10 縦還元の A子・B子 claim 化

DEF1-D10 点 H(s-1,X,s-11) = mex{def1d9claim(s-1,A(X)) A子,
H(s-2,X∖1,s-10) B子, 1^H(s-2,X,s-12) C子}。

- V3'' (verify_v3dprime.js, B子 engine): s=11..30 全 28,490 族
  badEngine=0 badClaim=0 (K3593 の def1d10claim とも一致)。
  s=11 は z=0 で C子が存在しない (C move は z>=1 が条件)。
- V3''' (verify_v3dprime2.js, B子 claim): B子点 H(s-2,X∖1,s-10) は
  s_B=s-1>=11 (すなわち s>=12) の DEF1-D8 点そのものなので、K3596 の
  def1d8claim (sha256 照合済み) で claim 化できる。
  s=12..30 全 28,434 族 badEngine=0 badClaim=0。

→ A子・B子とも claim-only。残る engine 依存は C子 (DEF2-D10 点
H(s-2,X,s-12)) のみ。K3593・K3594・K3596 の3法則が単一 mex で整合。

## Status / NEXT

CLAIM (機械検証済み経験則), NOT a theorem。
エンベロープ: 法則一致 s<=37 (s>=10)、V3''' 電池 s<=30。
NEXT: DEF2-D10 点 H(s-2,X,s-12) の法則化 (C子) → DEF1-D10 縦還元の
完全 claim-only 化。

11x11 空盤 UNKNOWN・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain owner 専権・check.py/build.py 未実行
(scheduled task, PC 到達不可)。
