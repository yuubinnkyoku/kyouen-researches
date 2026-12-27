---
id: K3503
title: "fit鎖恒等式のmerge領域・対角行・ラダー行・band行・beyond行と上側tail領域の記号証明 (全y・全z・全R、proved)"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "fit-chain identity symbolic cases (2026-12-26): (1) deep-merge rows x<=z-y-2 proved for all y>=1, z>=0, x>=y, R>=1 by finite case analysis on the S=x+y pattern P_S; the two token-decrement children coincide (A=B=P_{S-1}(R-1)) - the mechanism behind merge rows behaving like single tokens and a usable pruning; reduced statement mex{P_{S-1}(R-1), 1^P_S(R-1)}=P_S(R) confirmed S<=1000 R<=2000 (1,998,000 pts bad 0) and via body merge-branch values y=1..60 (15,997,860 pts bad 0); (2) boundary merge rows x=z-y-1 proved for all y, z>=2y+1, R: C child is the diagonal d=-Y at z'=S=x+y, diagonal closed form D_y(S,R') derived (S even: D in {0,2}, P-branch absent; S odd: D=2 for R' odd <=S or o even in range, D=1 for o odd in range or o>=y-threshold, else 0) and confirmed vs real bodies (370,880 pts bad 0); identity mex{P_{S-1}(R-1), 1^D}=P_S(R) by case analysis, end-to-end with real bodies 368,440 pts bad 0 -> merge region fully closed; (3) upper-tail R>=x+z+y+2 proved conditional on the proved |X|=2 tail rule K3487: all existing children (incl. x=y confluence and z=0 no-C case) equal 1^t so mex=t (1,842,950 pts bad 0); (4) diagonal rows d=-Y (x=z-y, z>=2y) proved for all y, R: A=B=P_{S-1}(R-1) via boundary-merge children (S=z), C child is the d=-Y+1 class with closed form E_y (T_E coincides exactly with the P_{S-1}=2 condition; P_E parity ranges per y,z parity), identity mex{P_{S-1}(R-1), 1^E}=D_y(S,R) by case analysis with E and D switching complementary (end-to-end real bodies 368,440 pts bad 0; E closed form vs real bodies 375,720 pts bad 0); (5) ladder rows -Y+1<=d<=Y proved for all y>=3, z>=0, x>=y, R>=1 at the descriptor level (addendum 3, complete case analysis: 9 generic cells + bottom 4 + top 2 sub-cases + pins + x=y confluence + z=0 + R=1); uniform row descriptor descrFam introduced (T-ladder/pin/bk/extension rules, k/th from m=d+3y mod 4 and y parity, diagonal and band rows included); machine: descriptor identity 2,867,520 pts bad 0 (y=3..60, 15 classes all bad 0), body census 2,923,125 pts bad 0 (y=3..40), descr-vs-body 1,413,840 pts bad 0 (y=3..45), body-vs-cand 6,098,777 pts bad 0; y=1/y=2 base rows confirmed end-to-end with real bodies (addendum 4, finite: descrFam(1)/descrFam(2)=body 68,481/103,694 pts, ladder identity 34,485/70,422 pts, y=2 descriptor-level 149,142 pts, all bad 0); (6) band rows d=y+1 proved for all y>=1, z>=0, x>=y, R>=1 at the descriptor level (addendum 4, zone analysis: zp=1 11 zones + zp=0 8 zones + z=0 sub-case, no confluence since x=z+y+1>y; tail boundary row R=x+z+y+1 handled inside zones Z10/W8, independent of the tail rule K3487); first beyond-band row d=f+2 closed form descrBeyond derived from the K3490 body d>=Y+2 branch (P-band upper limit x+f for f odd zp=0; a first misderivation with x+f-1 was caught by direct body comparison) and confirmed vs real bodies f=0..14 (268,155 pts bad 0); machine: band identity descriptor-level y=1..40 (127,360 pts bad 0), end-to-end real bodies y=1..25 (224,175 pts bad 0), band form vs bodies f=1..15 (191,970 pts bad 0); all rows d<=y+1 and the upper tail proved; (7) beyond rows d>=y+2 proved for all y>=1, z>=0, x>=y, R>=1 at the descriptor level (addendum 5, zone analysis: 4 generic tables zp x par(X=x+y) for d>=y+3 + 2 tables for d=y+2 where the A child is the band row and only parity-consistent X parities occur + z=0 sub-cases; no confluence since x=z+d>y); general beyond closed form descrBeyondGen with universality: for all d>=f+2 the value depends only on (zp, off, x=z+d), d enters only through x; tail value (x+f) mod 2 unifies band top and tail visibility (x+f even: band to x+f, tail value 0 = default; x+f odd: band to x+f-1 plus tail off>=x+f+1 with value 1); confirmed vs real bodies f=0..16, d=f+2..f+14, z=0..60 (1,954,745 pts bad 0); machine: beyond identity descriptor-level y=1..25, d=y+2..y+12 (962,500 pts bad 0), end-to-end real bodies y=1..12, d=y+2..y+6 (287,820 pts bad 0); (8) y=1/y=2 ladder rows (y=1: d=0,1; y=2: d=-1..2) proved for all z>=0, x>=y, R>=1 at the descriptor level (addendum 6, zone analysis: 12 generic tables (6 cases x both zp) + 6 confluence tables at x=y where A=B; children A=family y row d-1 (x>y) or family y-1 row d (x=y confluence), B=family y-1 row d, C=1^family y row d+1 zp-flipped with the same off; z=0 occurs only in the confluence cases (1,1)/(2,2) with C absent; R=1 handled by the R-prime-0 lemma (descrFam returns 0 at off=-z) and the C-at-R=1 lemma; a B-value misderivation in the (1,1) zp=1 off-even-in-[4,x] zone was caught by the zone-table partition check and corrected); machine: descriptor identity 343,107 pts bad 0 (z=zmin..zmin+200, confluence included), end-to-end real bodies 70,227 pts bad 0, descrFam=body for family 0/1/2 rows 90,768 pts bad 0, R-prime-0 lemma 2,046 pts + C-at-R=1 lemma 372 pts bad 0, zone-table partition+triple+mex check 446,877 pts bad 0; with Theorems 1-8 the fit-chain identity is proved for ALL rows and ALL R>=1 for every y>=1; K3502 remaining: base y=1 and universal descriptor=body conversion"
relations:
- type: depends_on
  target: K3487
  note: 上側tailケースは証明済み |X|=2 tail則 (R>=x+y+z+1 => H=(x+y) mod 2) に条件付き
- type: depends_on
  target: K3490
  note: ボディ定義 (merge・対角・tail分岐) の正本
- type: supports
  target: K3502
  note: 全y>=1予想の証明プログラム中核 (fit鎖恒等式) の全ケースを閉じた。全y>=1・全行 (merge・対角・ラダー・band・beyond)・全R>=1で記述子レベルの証明完了 (定理1..8)。K3502に残るのは基底y=1とdescriptor=bodyの全称化のみ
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
- path: research/experiments/vertical-fiber-two-token-band-rows-20261226/report.md
  role: proof
  note: 定理6の手証明全文 (descrBeyond導出、zp=1 11ゾーン+zp=0 8ゾーン+z=0サブケース)
- path: research/experiments/vertical-fiber-two-token-band-rows-20261226/verify_band_rows.js
  role: verifier
  note: band行チェックのnode移植版 (実ボディつき、自己完結)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-band-rows-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本 (ladder y=1/y=2追試込み)
- path: research/experiments/vertical-fiber-two-token-beyond-rows-20261226/report.md
  role: proof
  note: 定理7の手証明全文 (descrBeyondGen普遍性、4+2ゾーン表、z=0、R=1)
- path: research/experiments/vertical-fiber-two-token-beyond-rows-20261226/verify_beyond_rows.js
  role: verifier
  note: beyond行チェックのnode移植版 (実ボディつき、自己完結)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-beyond-rows-20261226/output/audit.json
  role: data
  note: TSサンドボックス実測値の正本
- path: research/experiments/vertical-fiber-two-token-ladder-rows-y12-20261226/report.md
  role: proof
  note: 定理8の手証明全文 (子構造・記述子明示形・12一般ゾーン表+6合流表・R=1補題)
- path: research/experiments/vertical-fiber-two-token-ladder-rows-y12-20261226/verify_ladder_y12.js
  role: verifier
  note: y=1/y=2ラダー行チェックのnode移植版 (実ボディ・ゾーン表チェックつき、自己完結)。公開時点でネイティブ未実行
- path: research/experiments/vertical-fiber-two-token-ladder-rows-y12-20261226/output/audit.json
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
  導出・照合した。さらにラダー行 (-y+1<=d<=y) を記述子レベルで全y>=3・全z・全x・
  全R>=1で証明した (無条件、完全場合分析)。ラダー行では行の統一記述子 descrFam
  (T-ladder・pin・bk・拡張、対角・バンド行を含む) を導出し、9ジェネリックセル+
  底行4サブケース+頂行2サブケース+pin+x=y合流+z=0の場合分析でmexを確認した。
  実ボディへの換算は descrFam=body (y<=45で1,413,840点 bad 0) を経由し、y<=40は
  本体値censusでも直接確認済み。band行 (d=y+1、tail境界行 R=x+z+y+1 を
  含む) も記述子レベルで全y>=1・全z・全x・全R>=1で証明した (無条件、ゾーン分析、
  tail則 K3487 に非依存)。beyond行 (d=f+2) の閉形式 descrBeyond を導出し実ボディと
  照合した。y=1/y=2 基底行は実ボディend-to-endで機械確認済みだった (有限、追記6で記述子レベル証明に昇格)。beyond行 (d>=y+2) も記述子レベルで
  全y>=1・全z・全x・全R>=1で証明した (無条件、ゾーン分析、普遍閉形式 descrBeyondGen、
  tail則 K3487 に非依存)。y=1/y=2 のラダー行もゾーン表化で証明した (追記6、定理8: 12一般ゾーン表+
  6合流表、R=1はR'=0補題とC-at-R=1補題で処理)。これにより全y>=1で全行 (merge領域・
  対角行・ラダー行・band行・beyond行)・全R>=1で恒等式の記述子レベル証明が完結。
  全称閉形式 (K3502) は未証明のまま (残る: 基底y=1とdescriptor=bodyの全称化)。標準11×11の空盤・二石rootは範囲外かつUNKNOWN。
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
  (15クラス別集計すべて bad 0)。(12) descrBeyond (beyond行 d=f+2) vs 実ボディ f=0..14、
  z=0..100、R=0..x+z+f+60 計268,155点 bad 0。(13) band記述子 (descrFam d=f+1) vs 実ボディ
  f=1..15、z=0..80 計191,970点 bad 0。(14) band行恒等式 (記述子ベース) y=1..40
  計127,360点 bad 0。(15) band行恒等式 (実ボディend-to-end) y=1..25 計224,175点 bad 0。
  (16) 補助: descrFam(1)/descrFam(2) vs 実ボディ 68,481/103,694点、y=1/y=2ラダー行恒等式
  (実ボディend-to-end) 34,485/70,422点、y=2記述子レベル 149,142点、すべて bad 0 (有限)。
  (17) descrBeyondGen (一般beyond行 d>=f+2、d非依存) vs 実ボディ f=0..16、d=f+2..f+14、
  z=0..60、R=0..x+z+f+60 計1,954,745点 bad 0。(18) beyond行恒等式 (記述子ベース)
  y=1..25、d=y+2..y+12、z10サンプル 計962,500点 bad 0。(19) beyond行恒等式
  (実ボディend-to-end) y=1..12、d=y+2..y+6、z=0..40 計287,820点 bad 0。
  (20) R'=0補題 (descrBeyondGen) 計462点 bad 0。y=1/y=2ラダー行 (定理8、追記6): 手証明による
  完全場合分析 (記述子レベル)。機械確認: (21) 記述子レベル恒等式 (6ケース両zp、合流z=y-d込み)
  z=zmin..zmin+200、off=1-z..x+y+80 計343,107点 bad 0。(22) R'=0補題 (descrFam、off'=-z)
  計2,046点 + C-at-R=1補題 (descrFam(y,1-zp,d+1,1-z,x)=0) 計372点 bad 0。
  (23) end-to-end実ボディ恒等式 z=zmin..zmin+80、R=1..x+z+y+60 計70,227点 bad 0。
  (24) descrFam=body (族0,1,2の必要行) 計90,768点 bad 0。(25) ゾーン表の分割被覆・記載
  トリプル・mex照合 (12一般+6合流) 計446,877点 bad 0 ((1,1) zp=1 のoff偶∈[4,x]ゾーンの
  B値の初期誤導出を検出・修正)。
  node移植版 verifier 公開 (ネイティブ未実行、軽量環境制約)。
---

# fit鎖恒等式のmerge領域・対角行・ラダー行・band行・beyond行と上側tail領域の記号証明

## 主張

- 定理1 (深merge行): x <= z-y-2 で恒等式が成立 (全y>=1, 全z, 全x>=y, 全R>=1、無条件)。
- 定理2 (上側tail領域): R >= x+z+y+2 で恒等式が成立 (K3487 tail則に条件付き)。
- 定理3 (境界merge行): x = z-y-1 で恒等式が成立 (全y>=1, 全z>=2y+1, 全R>=1、無条件)。
- 定理4 (対角行): x = z-y (d=-Y) で恒等式が成立 (全y>=1, 全z>=2y, 全R>=1、無条件)。
- 定理5 (ラダー行): -y+1 <= x-z <= y で恒等式が成立 (全y>=3, 全z>=0, 全x>=y, 全R>=1、無条件、記述子レベル)。
- 定理6 (band行): x-z = y+1 で恒等式が成立 (全y>=1, 全z>=0, 全x>=y, 全R>=1、無条件、記述子レベル、tail境界行 R=x+z+y+1 を含む)。
- 定理7 (beyond行): x-z >= y+2 で恒等式が成立 (全y>=1, 全z>=0, 全x>=y, 全R>=1、無条件、記述子レベル、tail領域を含む)。
- 定理8 (y=1/y=2ラダー行): y=1 (d=0,1)・y=2 (d=-1..2) で恒等式が成立 (全z>=0, 全x>=y, 全R>=1、無条件、記述子レベル、x=y合流とz=0 (C不在) を含む)。
- 系: すべての y >= 1 ですべての行 (merge領域・対角行・ラダー行・band行・beyond行) とすべての R >= 1 で恒等式が成立 (y=1/y=2のラダー行は定理8、合流ケースは定理1/3)。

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
- band行では子が A=族y頂行 (T1/T2)・B=族y-1のbeyond行 (d=(y-1)+2)・C=1^族yの
  beyond行 (d=y+2) になる (x=z+y+1>y で合流なし)。beyond行 (d=f+2) の閉形式
  descrBeyond (T-ladder・単点 2f+(1-zp)・bk・帯・tail、P帯上限は zp=1かつf奇のみ
  x+f-1、他は x+f、zp=0にtailなし) を導入し、zp=1 11ゾーン + zp=0 8ゾーン +
  z=0サブケースの場合分析で mex を確認した。tail境界行 R=x+z+y+1 はゾーン Z10/W8
  内で処理され、tail則 (K3487) には依らない。
- beyond行では子が A=族y行d-1 (d=y+2ではband行、d>=y+3ではbeyond行)・B=族y-1行d・
  C=1^族y行d+1 zp反転のいずれもbeyond行 (x=z+d>y で合流なし)。行は (zp, off, X=x+y)、
  A/Bは (zp, off-1, X-1)、Cは (1-zp, off, X) で書け、ゾーンは zp×X偶奇の4表
  (d>=y+3) と d=y+2 の2表 (X=z+2y+2 の偶奇がzpと一致) に整理される。
  単点の一致 (zp=1: A単点 off=2y+1 とC単点 off=2y+1、zp=0: B単点 off=2y とC単点 off=2y)
  が特定ゾーンのmexを支配する。
- y=1/y=2のラダー行では子が A=族y行d-1 (x>y) または族y-1行d (x=y合流でA=B)・
  B=族y-1行d・C=1^族y行d+1 zp反転 (off同一) になる (族0は対角d=0・band d=1)。
  合流z=y-dは各ケース1点で、z=0は合流ケース (1,1)/(2,2) のみ (C不在)。12の一般
  ゾーン表 (6ケース×両zp) + 6つの合流表で mex を確認した。R=1はR'=0補題
  (descrFam は off'=-z で 0) と C-at-R=1補題で処理し、ゾーン表の off=1-z 行と一致する。

## 意義

- K3502 (全y>=1予想) の証明プログラムで、恒等式のケース分解のうちmerge領域が完全に
  閉じた (x <= z-y-1 の全行)。
- A=B の一致はmerge行の単一トークン的振る舞いの機構の解明であり、評価子を1つ省略
  できる枝刈りとして11x11レーンの残余計算にも接続可能。
- 対角閉形式 D_y(S,R')・d=-Y+1閉形式 E_y はラダー行ケース (次の課題、d帰納) の
  直接入力になる。
- tail境界行 R=x+z+y+1 がtail則 (K3487) に依らずband行ゾーン内で処理されることが確定し、
  帰属が閉じた。
- beyond行が閉じ、さらにy=1/y=2のラダー行も閉じた (定理8)。全y>=1で全行・全R>=1の
  fit鎖恒等式が記述子レベルで証明され、K3502 (全y>=1予想) の帰納ステップは記述子
  レベルで完結した。残るは基底y=1とdescriptor=bodyの全称化のみ。普遍閉形式
  descrBeyondGen (d は x=z+d のみを通る) によりbeyond領域は行番号によらず単一の
  (zp, off, x) パターンで支配されることが確定した。

## 限界・残ケース

- y=1/y=2 のラダー行は定理8で証明済み (追記6)。K3502完了に残るのは (a) 基底 y=1
  (K0832帰着 + body_1有限場合分析)、(b) descriptor=body の全称ハンド証明
  (現状は有限機械確認) のみ。
- 定理5・6・7は記述子レベルの全称証明。実ボディへの換算は descrFam=body・
  descrBeyond(Gen)=body (機械確認) を経由する (ラダー行 y<=40 は本体値census、band行
  y<=25・beyond行 y<=12 はend-to-endでも直接確認済み)。
- 定理2はK3487に条件付き (K3487自体は証明済み)。
- 全称閉形式は未証明。11x11 rootはUNKNOWNのまま。
