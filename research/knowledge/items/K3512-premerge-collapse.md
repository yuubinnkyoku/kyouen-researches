---
id: K3512
title: "Pre-Merge Collapse増分: 2トークンfar-2個数規則のK3502抽出証明 (K3511個数規則の条件付き定理化)・1-free band崩壊 (行s-1/s-2)・zstar census・PM-COLLAPSE独立交叉検証"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "INCREMENT to K3511 (simultaneous independent run 0445z; overlap adjudicated): (1) TWO-TOKEN FAR-2 COUNT RULE is PROVED (not conjectural) by extraction from the PROVED K3502 two-token closed form (d=-y T-region of the body, 4 symbolic cases in y; machine guard E1 y<=16 x<=44 540 fams 38,040 pts bad 0): the 2s of the pre-merge row z=s of (x,y), y<=x, are exactly PM's 2s (odd R<=M, M=q(s+1)) plus a CONTIGUOUS far-2 block at R=M+2k, k=1..c, c=floor((y-1)/2)+[y even and x odd]. Since c equals K3511's K=floor((m+(s mod 2)-1)/2) at m=y, and K3511's PRE-MERGE COMPLETE (conjecture) collapses the pre-merge row of ANY X to the two-token family (s-m,m), the GENERAL far-2 count rule of K3511/K3510 upgrades from conjecture to a THEOREM CONDITIONAL on PRE-MERGE COMPLETE. (2) BAND (1-free only; NEW, not in K3511): the collapse H(R;X;z)=H(R;(s-m,m);z) also holds at rows z=s-1 AND z=s-2 for 1-free X (complete per X, all partitions 6<=s<=14, 119 fams each row, bad 0) — has-1 FAILS at row s-1: exactly the all-ones families deviate, at R=s+2 (h=2 vs 1), and the deviation POSITION IS PROVED for every odd k>=3: H(k+2;(1^k);k-1)=2 by the K3509 CF (z=k-1 even, j=(k-1)/2, far=2k-2j+1=k+2) and H(k+2;(k-1,1);k-1)=1 by the K3502 y=1 body (d=0, off=3 -> P region) — both sides from PROVED closed forms; uniqueness of the deviation point machine-verified complete per X k<=19 (odd k: exactly one deviation; even k: none; consistent with K3511's D5 two-form law, s odd only). ERRATUM vs the first publication of this item: the prose said R=2s-3, which coincides with s+2 only at k=5; the audit.json raw data was always correct. The band is direct input for K3511's descent program (L2(s) constraints live on row s-2). (3) ZSTAR CENSUS (NEW data; 1-free s<=12, 63 fams): collapse-band lower edge zstar(X) has dist=s-zstar distribution {2:1,3:1,4:29,5:1,6:6,7:3,8:4,9:3,10:5,11:5,12:5}; (2,2,2) narrowest band [s-2,s], (2,2,2,2) [s-3,s]; the 3+-token z=0 families are (3,2,2),(3,3,2),(4,3,3),(4,4,3) — Z0-forms (w+1,w,w)/(w+1,w+1,w) with w=2,3 (ERRATUM #2 vs the first publication, which misquoted them as (5,3,3),(6,3,3),(5,4,3),(4,4,4); those are dist=6 mixed families; the audit raw data was always correct; the full determination rules are established in K3513). (4) CROSS-VALIDATION: PM-COLLAPSE H(R;X;s)=H(R;(s-m,m);s) (weaker form of K3511's PRE-MERGE COMPLETE, obtained independently before K3511 was visible) verified completely per X for ALL partitions s<=18 (1-free 367 fams 12,144 pts, has-1 1208 fams 43,913 pts) + 213 structured extras on an independent battery/code path (typed-array two-token engine cross 198,680 pts vs published engine). REDUCTION THEOREM (hand, proved; functionally subsumed by K3511's R/F/N/G finer reduction to L1-descent, retained as an independent proof): row-s collapse for all sum-s families + MERGE-GENERAL below sum s implies MERGE-GENERAL at sum s (A-children v(s-1,z,R-1), B-children v(s-1,z+1,R-1), decomposition-independent; C-child chains the row; premises direct-enumerated E6 58,125 pts bad 0). Machine total: 505,470 pts bad 0 (2nd edition with E3b; 1st edition 504,886), tamper 4/4 detected, deterministic byte-identical audit"
relations:
- type: related
  target: K3529
  note: has-1行s-1崩壊観測 (E3b s<=14) が全称でproved (Theorem B)。行s-2崩壊も同時に全称proved
- type: depends_on
  target: K3502
  note: 全y>=1の2トークン閉形式 (proved)。far-2個数規則はそのbodyのd=-y領域からの抽出でPROVED。E1が抽出の誤読ガード
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行z=s比較のR<=2s+n-2完全性の根拠
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (proved)。還元定理の子値・交差検査の基準
- type: extends
  target: K3511
  note: 増分関係 (重複判定済み)。K3511のfar-2個数規則 (conjecture) が2トークンPROVED抽出+PRE-MERGE COMPLETEで条件付き定理化。band (1-free行s-1/s-2) とzstar censusはK3511に未収録の新観測で、降下プログラム (L2(s)) への直接入力。PM-COLLAPSEはK3511 PRE-MERGE COMPLETEの弱形として独立交叉検証
- type: extends
  target: K3510
  note: K3510の未解決課題far-2個数規則: 2トークンケースがPROVED、一般版はPRE-MERGE COMPLETE条件下で定理化
- type: related
  target: K3503
  note: 2トークンmerge (x<=z-y-1 -> single_token) の証明チェーン。還元定理で2トークン行>=s+1=vの根拠
- type: related
  target: K3509
  note: 全1族CF (proved)。has-1行s-1の反例がちょうど全1族 (1^奇数) で、逸脱位置R=s+2がCFのfar-2 (far=2k-2j+1=k+2) からPROVED。K3511 D5の2形法則 (s奇で全1族=CF形) と整合
- type: related
  target: K1311
  note: T-DB境界行。pre-merge行のR=2s+n-2点と交差。接続は未調査
artifacts:
- path: research/experiments/premerge-collapse-0445z-20261227/verify.js
  role: verifier
  note: 主検証器 (E0-E7+E3b・TAMPER・fail-closed・決定的)。505,470点 bad 0・改ざん4種全検知
- path: research/experiments/premerge-collapse-0445z-20261227/report.md
  role: proof
  note: 正本記録 (K3511重複判定・K3502抽出の4場合分け・還元定理手証明・band・zstar census・教訓)
- path: research/experiments/premerge-collapse-0445z-20261227/output/audit.json
  role: data
  note: 実測値正本 (ALL-PASS・zstar census 63族・has-1反例4点収録・2回実行byte-identical)
- path: research/experiments/premerge-collapse-0445z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (全1族キットとbyte一致・git blob 563e361f...)
- path: research/experiments/premerge-collapse-0445z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (全1族キットとbyte一致)
- path: research/experiments/premerge-collapse-0445z-20261227/cf.js
  role: verifier
  note: K3509全1族閉形式CF (E0交差検査用・git blob 1e15a6bd...とbyte一致)
- path: research/experiments/premerge-collapse-0445z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-premerge-collapse.md
  role: log
  note: 実行記録 (選定・K3511番号衝突と重複判定・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)のpre-merge行 z=sum(X) 周辺の増分3点と交叉検証。
  (1) 2トークンfar-2個数規則 c=floor((y-1)/2)+[y偶∧x奇]・連続ブロックk=1..c が
  K3502 (proved) bodyのd=-y領域からの抽出でPROVED (4場合分け・y記号的・E1が誤読ガード)。
  K3511のPRE-MERGE COMPLETE (予想) の下で一般個数規則K=floor((m+(s%2)-1)/2)は条件付き定理。
  (2) 1-free族のband: 崩壊は行s-1・s-2にも及ぶ (s<=14全分割・各X完全・bad 0)。
  has-1は行s-1で反例 (ちょうど全1族 (1^奇数)・逸脱位置R=s+2は全odd k>=3でPROVED:
  K3509 CFのfar-2とK3502 y=1 bodyのP領域から。K3511 D5と整合)。
  (3) zstar census (1-free s<=12・63族・dist分布・z=0まで完全崩壊4族)。
  (4) PM-COLLAPSE (K3511 PRE-MERGE COMPLETEの弱形) の独立交叉検証: s<=18全分割+
  追加族213族で各X完全 bad 0 (独立バッテリ・型付き配列エンジン交差198,680点)。
  還元定理 (PM-COLLAPSE⟹MERGE-GENERAL・手証明) はK3511のR/F/N/Gより粗い独立の証明。
  標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  機関: 出版エンジン (git blob照合byte一致) + cand25キット型付き配列2トークンエンジン
  (E1aで出版エンジンと198,680点交差検査 bad 0)。E0: 単一 vs v・全1 vs K3509 CF・
  H vs Hraw (空ファイバーshortcutなし) bad 0。E1b: 個数規則 y<=16 x<=44 (s<=60) 540族
  38,040点 bad 0 (生値 vs PM+ブロック式、R<=2s完全)。E2: 崩壊 行z=s、s<=18全分割、
  1-free 367族 12,144点・has-1 1208族 43,913点 bad 0 (各X完全: R<=2s+n-2、tailは
  K1312 T-CSUMで両側 s mod 2)。E3: 1-free band 行s-1 (119族 2,960点)・行s-2 (119族
  2,841点) bad 0 (s<=14)。has-1行s-1 census 191族 4,433点: 反例4点 = (1^5),(1^7),(1^9),
  (1^11) の R=s+2 (h=2 vs 1) を記録 (bandの1-free固有性)。E3b: 全1族逸脱補題の機械
  ガード - odd k=3..39で H(k+2;(1^k);k-1)=2 (engine+CF)・H(k+2;(k-1,1);k-1)=1
  (engine) 57点 bad 0、行z=k-1完全比較 (k=3..19, R<=3k-3) 17族 527点 bad 0
  (odd kは逸脱1点ちょうど・even kは0)。位置は両側証明済み閉形式からPROVED。E4: 一般far-2個数
  c(m,s)、s<=18全1-free分割 367族 12,144点 bad 0。E5: 追加族213族 ((1^a,x) a<=14 x<=12,
  (2^n) n<=12, (2^a,x), (3^a,x), (w^a)) 崩壊7,187点・far-2 1,566点 bad 0。
  E6: 還元定理の前提の直接列挙: 行s+1/s+2で H(R;X;z)=H(R;Y;z) 492族 28,522点 bad 0、
  A子=v(s-1,z,R-1)・B子=v(s-1,z+1,R-1) 258族 29,603点 bad 0。E7: zstar census 63族。
  TAMPER: 第二最小トークン崩壊 (26違反)・c+1 (121)・ブロックシフト (148)・ボーナスy奇数化
  (236) 全検知・fail-closed。決定性: audit.json 2回実行 byte-identical (第2版 sha256 ab07e18c...・第1版 00d84ca4...)。
  手証明: 個数規則のK3502 d=-y領域抽出 (4場合分け・y記号的・report §2)、還元定理
  (A/B子のmerge値の分解非依存性とC子の行連鎖・report §3)。K3511のD2/census-ext
  (s<=18全1,085族) と本キットE2 (s<=18全分割の独立バッテリ) が同範囲で一致。
  check.py/build.py 未実行 (慣例開示)。
---

# Pre-Merge Collapse増分 (K3512)

本itemは同日の並走実行 (0505z) が出版した K3511 (PRE-MERGE COMPLETE) との重複判定を
経た増分キットである。K3511が pre-merge行の (s, min(X)) 完全決定・還元定理群R/F/N/G・
個数規則K式・has-1行s-1の2形法則を出版済みのため、それらの再出版はせず、
K3511に**含まれない**成果と**証明の厳密化**、および**独立交叉検証**を出版する。

## 1. 2トークンfar-2個数規則 (PROVED・K3511個数規則の条件付き定理化) 【新厳密化】

**定理**: (x,y), y≤x, s=x+y, M=q(s+1) に対し、行 z=s の値2の位置は
PMの2（奇数R≤M）∪ {M+2k: 1≤k≤c}, c = floor((y-1)/2) + [y偶 ∧ x奇] で
ブロックは連続。

**証明**: K3502（全y≥1の2トークン閉形式・**proved**）のbodyのT領域の d:=x-z=-y
分支（=行z=s）から抽出。4場合（y偶奇×s偶奇、report §2の表）でいずれも
far位置は o=R-s ∈ {3,5,...} または {2,4,...}、k=1から連続。
ラダー分支+o=1点が正確にPMの2を与える。y記号的であり全y≥2で成立。
E1が y≤16 x≤44（540族 38,040点）の誤読ガード（bad 0）。∎

**系 (K3511の個数規則の昇格)**: c は K3511の K=floor((m+(s%2)-1)/2) と
2トークンで一致する（m=y）。K3511の PRE-MERGE COMPLETE（予想）が全称成立すれば
任意Xの行は (s-m,m) に崩壊し、**一般far-2個数規則は定理になる**
（予想→条件付き定理）。K3510の未解決課題は2トークンで閉じ、一般は
PRE-MERGE COMPLETEのみに保留される。

## 2. band崩壊 (1-free固有) 【K3511未収録・新観測】

1-free X では崩壊 H(R;X;z)=H(R;(s-m,m);z) は行 z=s-1 と z=s-2 でも成立する
（s≤14全分割・各行119族・各X完全・bad 0）。has-1 は行 s-1 で反例:
census 191族中ちょうど全1族が逸脱し、その位置と値は**証明済み**:

**補題（PROVED・E3b）**: 全odd k≥3 で
H(k+2;(1^k);k-1) = 2（K3509 CF: z=k-1偶 → j=(k-1)/2, far=2k-2j+1=k+2, R=far）
かつ H(k+2;(k-1,1);k-1) = 1（K3502 y=1奇body: d=0, off=3 → P領域）。
両側とも証明済み閉形式のみからの手証明。逸脱点の一意性は k≤19 で各X完全検証
（odd k: 逸脱ちょうど1点・even k: 0点）。

**ERRATUM**: 初版本文は反例位置を「R=2s-3」と記載していたが、k=5でのみ R=s+2 と
一致する誤読（audit.jsonのbadList実データ R=7,9,11,13 = k+2 は初版から正しい）。
正しくは **R=s+2**。census範囲外だった (1^3) にも成立（E3bで確認）。

K3511 D5の2形法則と整合（s奇でのみ2形・s偶で単一形）。

降下プログラム接続: K3511の L2(s) 制約は行 s-2 に生きる。bandは
「1-free族では行 s-2 まで2トークンbodyが一般マルチセットを支配する」ことの
各X完全証拠であり、L2(s) の検証・一般形導出の足場になる。

## 3. zstar census 【K3511未収録・新データ】

zstar(X) = 崩壊が成り立つ最小行（band下限）。1-free s≤12 の63族:
dist=s-zstar 分布 {2:1, 3:1, 4:29, 5:1, 6:6, 7:3, 8:4, 9:3, 10:5, 11:5, 12:5}。
(2,2,2) が最狭 [s-2,s]、(2,2,2,2) は [s-3,s]、
z=0まで完全崩壊する3トークン以上の族は (3,2,2),(3,3,2),(4,3,3),(4,4,3)
（Z0-form (w+1,w,w)/(w+1,w+1,w) の w=2,3）。

**ERRATUM #2**: 初版は z=0 族として (5,3,3),(6,3,3),(5,4,3),(4,4,4) を挙げていたが
誤り（これらは dist=6 の mixed 族。audit.json の zstar 実データは初版から正しい）。
正しい z=0 族は上記の4族。zstarの決定則は K3513（ZSTAR-2M・Z0分類）で確立。

## 4. PM-COLLAPSE独立交叉検証（K3511の弱形）

H(R;X;s)=H(R;(s-m,m);s)（全R）: s≤18全分割（1-free 367族・has-1 1208族）+
追加族213族で各X完全 bad 0。K3511のD2/census-extと同範囲で一致するが、
バッテリ・実装経路は独立（型付き配列2トークンエンジン交差198,680点・
出版エンジン交差・TAMPER 4種）。K3511 PRE-MERGE COMPLETEは本予想に
明示形（PM+far-2ブロック）を与える強形である。

還元定理（手証明）: PM-COLLAPSE(全称) ⟹ MERGE-GENERAL(全称)
（A子=v(s-1,z,R-1)・B子=v(s-1,z+1,R-1) は分解非依存、C子が行を伝播。
E6が前提を直接列挙 58,125点 bad 0）。K3511の定理群R/F/N/Gはより細かく
L1降下に局所化するため、本還元は機能的に包含される独立の証明として記録。

## 検証

505,470点 bad 0（E0-E7+E3b・第2版）・改ざん4種全検知・決定的 byte-identical。
正本は [実験report](../../experiments/premerge-collapse-0445z-20261227/report.md) と audit.json。

## 限界

- band・zstarは有限範囲の各X完全検証（s≤14 / s≤12）。全称は予想。
- 2トークン個数規則のP領域（0/1パターン）全称一致はbodyの場合分け書き下ろし要
  （E1有限検証で担保・2の位置は全yで証明済み）。
- 標準11×11の空盤UNKNOWN不変・verdicts不消費 (adoption-pending)。
- check.py/build.py 未実行・generated/README再生成なし（慣例開示）。
