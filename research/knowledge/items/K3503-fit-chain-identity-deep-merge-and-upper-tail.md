---
id: K3503
title: "fit鎖恒等式のmerge領域・対角行と上側tail領域の記号証明 (全y・全z・全R、proved)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "fit-chain identity symbolic cases (2026-12-26): (1) deep-merge rows x<=z-y-2 proved for all y>=1, z>=0, x>=y, R>=1 by finite case analysis on the S=x+y pattern P_S; the two token-decrement children coincide (A=B=P_{S-1}(R-1)) - the mechanism behind merge rows behaving like single tokens and a usable pruning; reduced statement mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) confirmed S<=1000 R<=2000 (1,998,000 pts bad 0) and via body merge-branch values y=1..60 (15,997,860 pts bad 0); (2) boundary merge rows x=z-y-1 proved for all y, z>=2y+1, R: C child is the diagonal d=-Y at z'=S=x+y, diagonal closed form D_y(S,R') derived (S even: D in {0,2}, P-branch absent; S odd: D=2 for R' odd <=S or o even in range, D=1 for o odd in range or o>=y-threshold, else 0) and confirmed vs real bodies (370,880 pts bad 0); identity mex{P_{S-1}(R-1), 1^D}=P_S(R) by case analysis, end-to-end with real bodies 368,440 pts bad 0 -> merge region fully closed; (3) upper-tail R>=x+z+y+2 proved conditional on the proved |X|=2 tail rule K3487: all existing children (incl. x=y confluence and z=0 no-C case) equal 1^t so mex=t (1,842,950 pts bad 0); (4) diagonal rows d=-Y (x=z-y, z>=2y) proved for all y, R: A=B=P_{S-1}(R-1) via boundary-merge children (S=z), C child is the d=-Y+1 class with closed form E_y (T_E coincides exactly with the P_{S-1}=2 condition; P_E parity ranges per y,z parity), identity mex{P_{S-1}(R-1), 1^E}=D_y(S,R) by case analysis with E and D switching complementary (end-to-end real bodies 368,440 pts bad 0; E closed form vs real bodies 375,720 pts bad 0); remaining: ladder rows -Y+1<=d<Y+1 (d-induction, E is the first input), pin, band incl. tail boundary row R=x+z+y+1, y=1 single-token base"
relations:
- type: depends_on
  target: K3487
  note: 上側tailケースは証明済み |X|=2 tail則 (R>=x+y+z+1 => H=(x+y) mod 2) に条件付き
- type: depends_on
  target: K3490
  note: ボディ定義 (merge・対角・tail分岐) の正本
- type: supports
  target: K3502
  note: 全y>=1予想の証明プログラム中核 (fit鎖恒等式) の4ケースを閉じ、merge領域と対角行を完全に解決
- type: related
  target: K3501
  note: 恒等式の有限センスス (bad 0)。本項の証明はK3501の数値に依存せず、機械確認は独立実装
artifacts:
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/report.md
  role: proof
  note: 手証明全文 (定理1..3、場合分析表、A=B構造観察、対角閉形式、残ケース)
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/verify_identity_cases.js
  role: verifier
  note: 同一ロジックのnode移植版 (実ボディつき期待値照合決定性電池5本)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-identity-cases-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本
- path: research/log/2026-12-26-identity-cases.md
  role: log
  note: 発見・実行・出版の記録
scope: >-
  2トークン残余ゲームH(R;(x,y);z)のfit鎖恒等式 mex{A,B,C}=body_y(z,x,R) のうち、
  merge領域 (x<=z-y-1: 深merge行 x<=z-y-2 と境界merge行 x=z-y-1) と対角行
  (d=x-z=-y、z>=2y) を全y>=1・全z・全x・全R>=1で証明し (無条件、有限場合分析)、
  上側tail領域 (R>=x+z+y+2) を証明済みtail則 (K3487) に条件付きで証明した (proved)。
  深merge行では2つのトークン減少子が一致 (A=B)。境界merge行・対角行ではC子が
  対角 d=-Y (z'=S=x+y) ・ d=-Y+1 クラスに落ち、閉形式 D_y(S,R')・E_y(z',R') を
  導出・照合した。残るケースはラダー行 (-Y+1<=d<Y+1、d帰納でEが最初の入力)、
  pin、band (tail境界行 R=x+z+y+1 を含む)、y=1基底。全称閉形式 (K3502) は未証明の
  まま。標準11×11の空盤・二石rootは範囲外かつUNKNOWN。
evidence: >-
  手証明: 帰着命題 (*) mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) をS偶奇×R偶奇×大小の
  場合分析表で全ケース確認 (定理1)。境界merge行は対角閉形式 D_y(S,R') を導出し
  (**) mex{P_{S-1}(R-1), 1^D}=P_S(R) を場合分析で全ケース確認 (定理3)。上側tailは
  子がすべて1^tになるパリティ論法 (定理2)。機械確認 (TSサンドボックス、決定性、
  手証明と独立の実装): (1) 帰着命題 S=2..1000×R=1..2000 計1,998,000点 bad 0。
  (2) 深merge行の本体値による恒等式 y=1..60, z=2y+2..2y+62, x=y..z-y-2, R=1..S+60
  計15,997,860点 bad 0。(3) 上側tail断片 y=1..50, x=y..y+30, z=0..40,
  R=x+z+y+2..x+z+y+30 計1,842,950点 bad 0。(4) 境界merge行の恒等式 (実ボディで子を
  評価) y=1..40, z=2y+1..2y+61, x=z-y-1, R=1..S+80 計368,440点 bad 0。
  (5) 対角閉形式の実ボディ照合 y=1..40, S=2y..2y+60, R'=0..S+80 計370,880点 bad 0。
  (6) 対角行の恒等式 (実ボディで子を評価) y=1..40, z=2y..2y+60, x=z-y, R=1..z+80
  計368,440点 bad 0。(7) d=-Y+1閉形式の実ボディ照合 y=1..40, z'=2y-1..2y+60,
  R'=0..z'+80 計375,720点 bad 0。node移植版 verifier 公開 (ネイティブ未実行、
  軽量環境制約)。
---

# fit鎖恒等式のmerge領域・対角行と上側tail領域の記号証明

## 主張

- 定理1 (深merge行): x <= z-y-2 で恒等式が成立 (全y>=1, 全z, 全x>=y, 全R>=1、無条件)。
- 定理2 (上側tail領域): R >= x+z+y+2 で恒等式が成立 (K3487 tail則に条件付き)。
- 定理3 (境界merge行): x = z-y-1 で恒等式が成立 (全y>=1, 全z>=2y+1, 全R>=1、無条件)。
- 定理4 (対角行): x = z-y (d=-Y) で恒等式が成立 (全y>=1, 全z>=2y, 全R>=1、無条件)。
- 系: merge領域 (x <= z-y-1) と対角行 (d=-Y) のすべての行で恒等式が成立。

## 証明の骨子

- 深merge行では A=B=P_{S-1}(R-1) (トークン減少子の一致)、C=1^P_S(R-1) に帰着し、
  mex{P_{S-1}(R-1), 1^P_S(R-1)} = P_S(R) を有限場合分析で証明。
- 境界merge行では C子が対角 d=-Y (z'=S=x+y) に入る。対角閉形式 D_y(S,R') を導出し
  (S偶では値は {0,2} のみ、S奇では o>=1 で値は {1,2})、
  mex{P_{S-1}(R-1), 1^D} = P_S(R) を有限場合分析で証明。
- 対角行では A=B=P_{S-1}(R-1) (S=z) で、C子が d=-Y+1 クラスに入る。閉形式 E_y を
  導出 (T_E は P_{S-1}=2 の条件と完全一致、EとDは相補的に切り替わる)、
  mex{P_{S-1}(R-1), 1^E} = D_y(S,R) を有限場合分析で証明。
- 上側tailでは子がすべて 1^t (t=(x+y) mod 2) になり、mex{1^t,...,1^t}=t が
  ボディのtail分岐 (=K3487の式) と一致する。

## 意義

- K3502 (全y>=1予想) の証明プログラムで、恒等式のケース分解のうちmerge領域が完全に
  閉じた (x <= z-y-1 の全行)。
- A=B の一致はmerge行の単一トークン的振る舞いの機構の解明であり、評価子を1つ省略
  できる枝刈りとして11x11レーンの残余計算にも接続可能。
- 対角閉形式 D_y(S,R')・d=-Y+1閉形式 E_y はラダー行ケース (次の課題、d帰納) の
  直接入力になる。
- tail境界行 R=x+z+y+1 がtail則の適用外であることが確定し、band解析の帰属が明確化された。

## 限界・残ケース

- ラダー行 (-Y+1<=d<Y+1)、pin、band (tail境界行を含む)、y=1基底は未解決。
- 定理2はK3487に条件付き (K3487自体は証明済み)。
- 全称閉形式は未証明。11x11 rootはUNKNOWNのまま。
