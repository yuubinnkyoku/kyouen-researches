---
id: K3501
title: "全yボディセンスス（y=1..24エンジン照合977,364点 bad 0・y=1..60恒等式13,730,244点 bad 0・y<=10000サンプル bad 0・computed）"
kind: computation
status: computed
topics: [grundy, residual-games]
aliases:
  - "all-y body census (2026-12-26): the two Y-parametric bodies of K3490, evaluated at Y=y for EVERY y=1..24, match the raw two-token engine on boxA(z=0..14,x=y..y+14,R<=x+z+40)+boxB(z=15..30,x=y..y+20,R<=x+z+30), 977,364 pts bad 0, tail rule 289,620 pts bad 0; y=1 engine base z<=40,x<=45,R<=x+z+60 191,880 pts bad 0; fit-chain identity mex(A,B,C)==body_y holds for y=2..60 on z<=40, x in [y,y+42], R<=x+z+60 (13,730,244 pts, per-y 1763y+178063, bad 0), for y=1 with engine single-token B child (169,781 pts bad 0), on deep boxes y in {3,25,40,60} z<=80 x<=y+80 R<=x+z+100 (5,563,728 pts bad 0), sampled at y=100,200,500,1000,5000,10000 (120,000 pts, LCG seed 20261227, bad 0) and random sweep y in [2,201] (50,000 pts bad 0); chained conclusion: body_y=truth_y on z<=40, x in [y,44], R<=x+z+60 for all y=1..44; K3490's y<=20 sub-question resolved as 'bodies agree'; memo-sizing lesson: undersized RS causes key aliasing corruption (distinct failure mode from the AS lesson in K3489)"
relations:
- type: depends_on
  target: K3489
  note: 偶数y系ボディ正本 cand26.js。Y一般化移植の正制御として y=26 box1 を点数まで再現 (20,475点 bad 0)
- type: depends_on
  target: K3488
  note: 奇数y系ボディ正本 cand25.js。y=27 box1 (K3490予言テスト仕様) 再現 19,215点 bad 0 で奇数y系移植も確認
- type: supports
  target: K3490
  note: y<=20副問いに「一致」の回答 (y=1..24エンジン照合 bad 0)。y>=21量化制限が境界でない観測証拠。恒等式則5のy帰納ステップをy=1..60で直接検証
- type: related
  target: K1249
  note: y=1..20全称との関係。ボディはy<=20でもエンジンと一致 (y<=20の全称閉形式とボディの記号一致は別課題)
- type: related
  target: K0832
  note: y=1のB子=単一トークン(z+1)。全称証明の基底はK0832に帰着
artifacts:
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/report.md
  role: proof
  note: 全yセンススの正本記録 (目的・手法・電池表・連鎖論法・限界・メモsizing教訓)
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/verify_all_y_census.js
  role: verifier
  note: 同一ロジックのnode移植版 (正制御・センスス・恒等式・深箱・サンプル・スイープ・期待値照合つき決定性電池)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-all-y-census-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (全電池の点数・偽不一致事件の記録を含む)
- path: research/log/2026-12-26-all-y-census.md
  role: log
  note: 発見・実行・出版の記録
scope: >-
  2トークン残余ゲームH(R;(x,y);z)のパラメトリック2ボディ (K3490) を、y=1..24の各yで生エンジンと
  直接照合し、さらにfit鎖恒等式をy=1..60の広域箱・深箱・y<=10000サンプル・ランダムスイープで
  検証した有限計算 (computed)。すべての照合で不一致0。連鎖論法により z<=40・x in [y,44]・
  R<=x+z+60 のdomain上で body_y=truth_y (y=1..44) が確定する。全称は本項の範囲外。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  正制御: y=26 box1 (K3489仕様) 20,475点・y=27 box1 (K3490予言テスト仕様) 19,215点を点数まで再現、
  engine/identity/tail すべて bad 0 (移植がpublishedボディと同一であることの確認)。
  電池: (1) エンジンセンスス y=1..24 計977,364点 bad 0 (boxA z=0..14 x=y..y+14 R<=x+z+40 /
  boxB z=15..30 x=y..y+20 R<=x+z+30、メモ AS=y+21 BS=y+1 ZS=33 RS=y+84)。
  (2) tail則 R>=x+z+y+1 => (x+y) mod 2 計289,620点 bad 0 (y=1..24)。
  (3) y=1エンジン基底 z<=40 x<=45 R<=x+z+60 計191,880点 bad 0。
  (4) 恒等式 v2 y=2..60 計13,730,244点 bad 0 (per-y点数 1763y+178063、チャンク合計3,751,664+
  4,636,690+5,341,890と一致検査済み)。初回x<=y+40版 (12,992,449点 bad 0) は本電池が上位互換。
  (5) y=1恒等式 (B子=エンジン単一トークン) 169,781点 bad 0。
  (6) 深箱 y in {3,25,40,60} z<=80 x<=y+80 R<=x+z+100 計5,563,728点 bad 0。
  (7) 大yサンプル y=100,200,500,1000,5000,10000 各20,000点 (LCG seed 20261227) 計120,000点 bad 0。
  (8) ランダムスイープ y=2..201 計50,000点 bad 0。連鎖論法: domain z<=40・x in [y,44]・R<=x+z+60
  で y=1..44 について body=truth が成立 (基底=エンジン直接、ステップ=恒等式の直接検証)。
  偽不一致事件の正直記録: 初回y=1恒等式でメモRS=112 (必要141) のkey aliasingにより910点の
  偽不一致を出し、RS=145で再実行して解消 (wide-box エンジン照合171,462点 bad 0で独立確認)。
  環境: lightweight (ネイティブnode不可)・TSサンドボックス。反例: 列挙domain内のどの点でも
  エンジンとボディが異なれば偽。全称の反例は本項では探索していない (11x11 UNKNOWNは不変)。
---

# 全yボディセンスス (computed)

## 主張 (有限計算として)

K3490の2つのYパラメトリックボディを y=1..24 の各yで評価したものは、以下の有限domain上で
生エンジンの値と完全に一致する (bad 0):

- boxA: z=0..14, x=y..y+14, R=0..x+z+40
- boxB: z=15..30, x=y..y+20, R=0..x+z+30
- y=1のみ追加の広域: z=0..40, x=1..45, R=0..x+z+60

さらにfit鎖恒等式は y=1..60 で以下のdomain上で成立する (bad 0):

- z=0..40, x in [y, y+42], R=1..x+z+60 (13,730,244点)
- 深箱 y in {3,25,40,60}: z=0..80, x in [y, y+80], R=1..x+z+100 (5,563,728点)
- サンプル: y=100,200,500,1000,5000,10000 各20,000点と y=2..201スイープ50,000点

## 連鎖結論

domain z=0..40, x in [y,44], R=0..x+z+60 上で body_y = truth_y がすべての y=1..44 について
確定する (y=1エンジン基底 + y=2..44恒等式ステップ、各ステップ直接検証済み)。

## 意義

K3490の副問い (y<=20との関係) は「一致する」に解決した。y>=21という量化制限を支持する
観測上の境界は存在せず、恒等式のy帰納ステップはy=1から途切れず続く。
全称証明の残る本体は、恒等式のケース構造の記号証明 (Yについて一様で有限) と
y=1基底のK0832帰着である。

## 限界

有限計算 (computed)。全称ではない。y=45..60の連鎖はx>=45のB子が基底に届かないため
連鎖論法の対象外 (恒等式の直接検証・深箱・サンプルとしては bad 0)。
ネイティブ再実行は今後課題 (verifier公開済み・決定性)。11x11 rootはUNKNOWNのまま。
