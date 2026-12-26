---
id: K3503
title: "fit鎖恒等式のmerge領域・対角行・ラダー行と上側tail領域の記号証明 (全y・全z・全R、proved)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "fit-chain identity symbolic cases (2026-12-26): (1) deep-merge rows x<=z-y-2 proved for all y>=1, z>=0, x>=y, R>=1 by finite case analysis on the S=x+y pattern P_S; the two token-decrement children coincide (A=B=P_{S-1}(R-1)) - the mechanism behind merge rows behaving like single tokens and a usable pruning; reduced statement mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) confirmed S<=1000 R<=2000 (1,998,000 pts bad 0) and via body merge-branch values y=1..60 (15,997,860 pts bad 0); (2) boundary merge rows x=z-y-1 proved for all y, z>=2y+1, R: C child is the diagonal d=-Y at z'=S=x+y, diagonal closed form D_y(S,R') derived (S even: D in {0,2}, P-branch absent; S odd: D=2 for R' odd <=S or o even in range, D=1 for o odd in range or o>=y-threshold, else 0) and confirmed vs real bodies (370,880 pts bad 0); identity mex{P_{S-1}(R-1), 1^D}=P_S(R) by case analysis, end-to-end with real bodies 368,440 pts bad 0 -> merge region fully closed; (3) upper-tail R>=x+z+y+2 proved conditional on the proved |X|=2 tail rule K3487: all existing children (incl. x=y confluence and z=0 no-C case) equal 1^t so mex=t (1,842,950 pts bad 0); (4) diagonal rows d=-Y (x=z-y, z>=2y) proved for all y, R: A=B=P_{S-1}(R-1) via boundary-merge children (S=z), C child is the d=-Y+1 class with closed form E_y (T_E coincides exactly with the P_{S-1}=2 condition; P_E parity ranges per y,z parity), identity mex{P_{S-1}(R-1), 1^E}=D_y(S,R) by case analysis with E and D switching complementary (end-to-end real bodies 368,440 pts bad 0; E closed form vs real bodies 375,720 pts bad 0); (5) ladder rows -Y+1<=d<=Y proved for all y>=3, z>=0, x>=y, R>=1 at the descriptor level (addendum 3, complete case analysis: 9 generic cells + bottom 4 + top 2 sub-cases + pins + x=y confluence + z=0 + R=1); uniform row descriptor descrFam introduced (T-ladder/pin/bk/extension rules, k/th from m=d+3y mod 4 and y parity, diagonal and band rows included); machine: descriptor identity 2,867,520 pts bad 0 (y=3..60, 15 classes all bad 0), body census 2,923,125 pts bad 0 (y=3..40), descr-vs-body 1,413,840 pts bad 0 (y=3..45), body-vs-cand 6,098,777 pts bad 0; remaining: band rows d=y+1 incl. tail boundary row R=x+z+y+1, y=1/y=2 base rows"
relations:
- type: depends_on
  target: K3487
  note: 上側tailケースは証明済み |X|=2 tail則 (R>=x+y+z+1 => H=(x+y) mod 2) に条件付き
- type: depends_on
  target: K3490
  note: ボディ定義 (merge・対角・tail分岐) の正本
- type: supports
  target: K3502
  note: 全y>=1予想の証明プログラム中核 (fit鎖恒等式) の5ケースを閉じ、merge領域・対角行・ラダー行 (y>=3) を解決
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
- path: research/experiments/vertical-fiber-two-token-ladder-rows-20261226/report.md
  role: proof
  note: 定理5の手証明全文 (記述子定義、9ジェネリックセル+底行+頂行のゾーン表、合流・z=0・R=1)
- path: research/experiments/vertical-fiber-two-token-ladder-rows-20261226/verify_ladder_rows.js
  role: verifier
  note: 記述子ベース恒等式チェックのnode移植版 (自己完結)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-ladder-rows-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (15クラス別集計込み)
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
  導出・照合した。さらにラダー行 (-y+1<=d<=y) を記述子レベルで全y>=3・全z・全x・
  全R>=1で証明した (無条件、完全場合分析)。ラダー行では行の統一記述子 descrFam
  (T-ladder・pin・bk・拡張、対角・バンド行を含む) を導出し、9ジェネリックセル+
  底行4サブケース+頂行2サブケース+pin+x=y合流+z=0の場合分析でmexを確認した。
  実ボディへの換算は descrFam=body (y<=45で1,413,840点 bad 0) を経由し、y<=40は
  本体値censusでも直接確認済み。残るケースはband行 (d=y+1、tail境界行 R=x+z+y+1 を
  含む) と y=1/y=2 基底行。全称閉形式 (K3502) は未証明の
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
  R'=0..z'+80 計375,720点 bad 0。ラダー行 (定理5、追記3): 手証明による完全場合分析 (記述子レベル、全y>=3)。
  機械確認: (8) descrLadder vs パラメトリック統一ボディ y=3..45 全d両zp
  off=1-z..2y+60 計1,413,840点 bad 0。(9) 統一ボディ vs cand25/26/23/24
  計6,098,777点 bad 0。(10) ラダー行恒等式 (実ボディで子を評価) y=3..10
  計122,340点 + y=11..40 計2,800,785点 bad 0。(11) 記述子ベース全ケース確認
  (対角・バンド子、pin、x=y合流、z=0、R=1込み) y=3..60 計2,867,520点 bad 0
  (15クラス別集計すべて bad 0)。node移植版 verifier 公開 (ネイティブ未実行、
  軽量環境制約)。
---

# fit鎖恒等式のmerge領域・対角行・ラダー行と上側tail領域の記号証明

## 主張

- 定理1 (深merge行): x <= z-y-2 で恒等式が成立 (全y>=1, 全z, 全x>=y, 全R>=1、無条件)。
- 定理2 (上側tail領域): R >= x+z+y+2 で恒等式が成立 (K3487 tail則に条件付き)。
- 定理3 (境界merge行): x = z-y-1 で恒等式が成立 (全y>=1, 全z>=2y+1, 全R>=1、無条件)。
- 定理4 (対角行): x = z-y (d=-Y) で恒等式が成立 (全y>=1, 全z>=2y, 全R>=1、無条件)。
- 定理5 (ラダー行): -y+1 <= x-z <= y で恒等式が成立 (全y>=3, 全z>=0, 全x>=y, 全R>=1、無条件、記述子レベル)。
- 系: merge領域 (x <= z-y-1)・対角行 (d=-Y)・ラダー行 (-Y+1<=d<=Y, y>=3) のすべての行で恒等式が成立。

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
- ラダー行では行の統一記述子 descrFam (T-ladder・pin・bk・拡張規則、k/th は m=d+3y
  の mod 4 と y 偶奇で決定、対角・バンド行を含む) を導出し、9ジェネリックセル
  (zp×m mod 4、zp=1・m≡2はy偶奇で分割) + 底行4サブケース + 頂行2サブケースの
  ゾーン表で mex を確認した。pin は行・子の各々でパラメトリックに常に存在し、
  x=y合流 (A:=B) は全pin点でmex不变、z=0は頂行zp=0のみでC不在、記述子はR'=0で
  0を返しH(0)=0と整合しゾーン表はR=1まで成立する。

## 意義

- K3502 (全y>=1予想) の証明プログラムで、恒等式のケース分解のうちmerge領域が完全に
  閉じた (x <= z-y-1 の全行)。
- A=B の一致はmerge行の単一トークン的振る舞いの機構の解明であり、評価子を1つ省略
  できる枝刈りとして11x11レーンの残余計算にも接続可能。
- 対角閉形式 D_y(S,R')・d=-Y+1閉形式 E_y はラダー行ケース (次の課題、d帰納) の
  直接入力になる。
- tail境界行 R=x+z+y+1 がtail則の適用外であることが確定し、band解析の帰属が明確化された。
- ラダー行 (y>=3) が閉じ、恒等式のケース分解で残るのはband行とy=1/y=2基底のみと
  なった。統一記述子 descrFam はband行の記述子を含み、次のband行ケースの直接入力になる。

## 限界・残ケース

- band行 (d=y+1、tail境界行 R=x+z+y+1 を含む) と y=1/y=2 基底行は未解決。
- 定理5は記述子レベルの全称証明。実ボディへの換算は descrFam=body (y<=45機械確認) を
  経由する (y<=40は本体値censusでも直接確認済み)。
- 定理2はK3487に条件付き (K3487自体は証明済み)。
- 全称閉形式は未証明。11x11 rootはUNKNOWNのまま。
