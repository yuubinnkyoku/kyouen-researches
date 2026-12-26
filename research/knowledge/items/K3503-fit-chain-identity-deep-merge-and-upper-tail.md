---
id: K3503
title: "fit鎖恒等式の深merge行と上側tail領域の記号証明 (全y・全z・全R、proved)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "fit-chain identity symbolic cases (2026-12-26): deep-merge case x<=z-y-2 proved for all y>=1, z>=0, x>=y, R>=1 by finite case analysis on the S=x+y pattern P_S; the two token-decrement children coincide (A=B=P_{S-1}(R-1)) - the mechanism behind merge rows behaving like single tokens and a usable pruning (evaluate only one of A/B); reduced statement mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) confirmed exhaustively S<=1000 R<=2000 (1,998,000 pts bad 0) and via body merge-branch values on y=1..60 deep boxes (15,997,860 pts bad 0); upper-tail case R>=x+z+y+2 proved conditional on the proved |X|=2 tail rule K3487: all existing children (incl. x=y confluence and the z=0 no-C case) equal 1^t so mex=t=(x+y) mod 2 (1,842,950 pts bad 0); remaining cases: boundary merge row x=z-y-1 (C child is the d=-Y diagonal), diagonal d=-Y, pin, band incl. tail boundary row R=x+z+y+1, ladder, y=1 single-token base"
relations:
- type: depends_on
  target: K3487
  note: 上側tailケースは証明済み |X|=2 tail則 (R>=x+y+z+1 => H=(x+y) mod 2) に条件付き
- type: depends_on
  target: K3490
  note: ボディ定義 (merge分岐・tail分岐) の正本
- type: supports
  target: K3502
  note: 全y>=1予想の証明プログラム中核 (fit鎖恒等式) の2ケースを閉じた
- type: related
  target: K3501
  note: 恒等式の有限センスス (bad 0)。本項の証明はK3501の数値に依存せず、機械確認は独立実装
artifacts:
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/report.md
  role: proof
  note: 手証明全文 (定理1・2、場合分析表、A=B構造観察、残ケース)
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/verify_identity_cases.js
  role: verifier
  note: 同一ロジックのnode移植版 (期待値照合つき決定性電池)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本
- path: research/log/2026-12-26-identity-cases.md
  role: log
  note: 発見・実行・出版の記録
scope: >-
  2トークン残余ゲームH(R;(x,y);z)のfit鎖恒等式 mex{A,B,C}=body_y(z,x,R) のうち、
  深merge行 (x<=z-y-2) を全y>=1・全z・全x・全R>=1で証明し (無条件、有限場合分析)、
  上側tail領域 (R>=x+z+y+2) を証明済みtail則 (K3487) に条件付きで証明した (proved)。
  深merge行では2つのトークン減少子が一致 (A=B) することを示し、merge行の単一トークン的
  振る舞いの機構を特定した。残るケースは境界merge行・対角d=-Y・pin・band (tail境界行
  R=x+z+y+1 を含む)・ladder・y=1基底。全称閉形式 (K3502) は未証明のまま。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWN。
evidence: >-
  手証明: 帰着命題 (*) mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) をS偶奇×R偶奇×大小の
  場合分析表で全ケース確認 (report.md定理1)。上側tailは子がすべて1^tになるパリティ論法
  (report.md定理2)。機械確認 (TSサンドボックス、決定性、手証明と独立の実装):
  (1) 帰着命題 S=2..1000×R=1..2000 計1,998,000点 bad 0。
  (2) 深merge行の本体値による恒等式 y=1..60, z=2y+2..2y+62, x=y..z-y-2, R=1..S+60
  計15,997,860点 bad 0。
  (3) 上側tail断片 y=1..50, x=y..y+30, z=0..40, R=x+z+y+2..x+z+y+30 計1,842,950点 bad 0。
  node移植版 verifier 公開 (ネイティブ未実行、軽量環境制約)。
---

# fit鎖恒等式の深merge行と上側tail領域の記号証明

## 主張

- 定理1 (深merge行): x <= z-y-2 で恒等式が成立 (全y>=1, 全z, 全x>=y, 全R>=1、無条件)。
- 定理2 (上側tail領域): R >= x+z+y+2 で恒等式が成立 (K3487 tail則に条件付き)。

## 証明の骨子

- 深merge行では A=B=P_{S-1}(R-1) (トークン減少子の一致)、C=1^P_S(R-1) に帰着し、
  mex{P_{S-1}(R-1), 1^P_S(R-1)} = P_S(R) をS偶奇×R偶奇×大小の有限場合分析で証明。
- 上側tailでは子がすべて 1^t (t=(x+y) mod 2) になり、mex{1^t,...,1^t}=t が
  ボディのtail分岐 (=K3487の式) と一致する。

## 意義

- K3502 (全y>=1予想) の証明プログラムで、恒等式のケース分解のうち2つが閉じた。
- A=B の一致はmerge行の単一トークン的振る舞いの機構の解明であり、
  評価子を1つ省略できる枝刈りとして11x11レーンの残余計算にも接続可能。
- tail境界行 R=x+z+y+1 がtail則の適用外であることが確定し、band解析の帰属が明確化された。

## 限界・残ケース

- 境界merge行 x=z-y-1、対角 d=-Y、pin、band (tail境界行を含む)、ladder、y=1基底は未解決。
- 定理2はK3487に条件付き (K3487自体は証明済み)。
- 全称閉形式は未証明。11x11 rootはUNKNOWNのまま。
