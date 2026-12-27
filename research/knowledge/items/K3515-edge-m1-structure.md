---
id: K3515
title: "EDGE-M1: has-1族band端 (行s-3) の逸脱構造完全決定 (連続奇数Rブロック・末端R=2s-3・値(s%2)/2・s=6..16完全)・子簡約 (A/B子=lad1_1でband1との差はB子v差+C子に局所化)・(S2,1^ones)崩壊仮説反証・全等族dist表拡張 (a=5,7: 2w-2[w奇]・a=6,8: 散在-1外れ)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "EDGE-M1 STRUCTURE (2026-12-27 0445z; CONJECTURE with complete machine verification s=6..14 (343 fams) + s=15,16 complete (307 fams), all n>=3 has-1 non-all-ones): at the band edge row z=s-3 (=zstar-1, zstar=s-2 per K3514), the deviations of X vs (s-1,1) are (a) a CONTIGUOUS block of ODD R with step 2 (no gaps), (b) ending EXACTLY at R=2s-3 (650/650), (c) with values EXACTLY (s mod 2)/2 at every deviation (X carries the PM tail value where the body band1 row has a 2), (d) start odd with s+1+(s mod 2) <= start <= 2s-3, (e) NO zero-deviation family for s>=6 (zstar=s-2 is exact; the only full-fiber sporadics (2,1,1)@4 and (2,2,1)@5 live at s=4,5, consistent with K3514 B5). Block sizes 1..6 observed. The START position rule remains open (family-dependent). This settles the m=1 instance of the K3513 band-edge program (its log next-task 1): for has-1 the end, values and shape are determined; only the start is open. CHILD REDUCTION (hand; C3 machine guard s=6..12, 118 generic families, 6,408 pts bad 0): for generic X (ones>=2 and (some token>=3 or >=2 tokens>=2)) every A-child (a>=2 -> a-1) and the B-child (remove a 1) at row z=s-3 is a sum-(s-1) has-1 non-all-ones family at ITS row (s-1)-2 = s-3, hence collapses by BAND-M1 (K3514) to (s-2,1) at row s-3 = lad1_1(s-3,s-2,R-1) - the SAME u as the body's A-child; therefore H(R;X;s-3)=mex{u,B_X,C_X} while band1=mex{u, v(s-1,s-2,R-1), C_Y}, localizing the deviation block to the B-child difference (single token (s-1) at z=s-2, PROVED v) and the C-child (row s-4, below band). Exceptional classes: X=(2,1^k) (A-child becomes all-ones; observed with exceptional start s+3) and ones=1 (B-child becomes a 1-free body row). REFUTATION (C5): the natural hypothesis that row s-3 collapses to the one-big-token family (S2,1^ones) with the same non-1 sum and 1-count is REFUTED (337 counterpoints s=6..14; first: (3,2,1)@6 vs (5,1)@6 at R=9) - the start rule does not reduce to a single-token family invariant. ALL-EQ DIST EXTENSION (data freeze, alleq-dist.js, a=3..8, w=2..8, s<=42, 47 points, recomputation-matched): a=3: dist=2w-2 and a=4: dist=2w-1 (K3513 confirm, w=2..8); a=5 (w=2..8) and a=7 (w=2..6): dist = 2w - 2[w odd] on ALL computed points; a=6 (w=2..7): dist=2w EXCEPT (5,6)->9 and (7,6)->13; a=8 (w=2..5): dist=2w EXCEPT (3,8)->5. No closed form claimed for even a>=6 (scattered -1 deviations; possible mod-4 alignment with the body band row, unanalyzed). Machine: C0+C1 8,838 + C2 10,454 + C3 6,408 + C5 7,302 + TAMPER 3/3 detected, three verifiers ALL-PASS, deterministic byte-identical outputs. ERRATUM vs the first publication of this item (2nd edition, corrected by K3516): the child-reduction prose claimed the B-child option equals lad1_1(s-3,s-2,R-1); the B-child option is the sum-(s-1) family X-1 at row s-2 (the B move raises z), which by BAND-M1 is the body (s-2,1) d=0 row lad1_0(s-2,s-2,R-1). The published C3 machine statement (the B-family at row s-3 equals lad1_1) is TRUE but is not the B-child option value. The correct three-option decomposition H(R;X;s-3)=mex{lad1_1, lad1_0, 1^C} and the full START RULE (generic maximal block; other: start=s+1+m-((m+s)%2)) are established in K3516. The EDGE-M1 structure conclusions of this item are unaffected (verified directly against the engine)"
relations:
- type: extends
  target: K3514
  note: BAND-M1 (行[s-2,s]崩壊・zstar=s-2) の直下の行s-3の逸脱構造を決定。子簡約はBAND-M1を和s-1で適用する構成。零逸脱族なしはK3514 B5 (全ファイバー2族) と整合
- type: extends
  target: K3513
  note: band端の奇数Rブロック決定則 (K3513 log次課題1) のm=1側: 終端R=2s-3・値(s%2)/2・連続性が確定し開始のみ未解決。全等族dist表 (ALL-EQ-3/4) をa=8まで拡張
- type: depends_on
  target: K3502
  note: body (s-1,1) の行s-3 = band1 (d=2行・proved)。子簡約のu = lad1_1 (d=1行・proved)
- type: depends_on
  target: K0832
  note: 単一トークン閉形式v (proved)。bodyのB子 v(s-1,s-2,R-1) が子簡約の差の一方
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行比較のR<=s+z+n-2完全性規約の根拠
- type: related
  target: K3511
  note: 子簡約は降下プログラムのm=1版: C子 (行s-4) が次レベルの未知で、L1降下と同型の構造
artifacts:
- path: research/experiments/edge-m1-structure-0445z-20261227/verify.js
  role: verifier
  note: 主検証器 (C0/C1/C3/C5+TAMPER・fail-closed・決定的)。ALL-PASS
- path: research/experiments/edge-m1-structure-0445z-20261227/edge-spot-s15-16.js
  role: verifier
  note: C2: s=15,16完全スポット (307族・10,454点・構造法則全成立)
- path: research/experiments/edge-m1-structure-0445z-20261227/alleq-dist.js
  role: verifier
  note: 全等族dist表凍結検証 (a=3..8・47点・再計算一致)
- path: research/experiments/edge-m1-structure-0445z-20261227/report.md
  role: proof
  note: 正本記録 (EDGE-M1構造・子簡約の手構成・反証記録・全等族データ・限界)
- path: research/experiments/edge-m1-structure-0445z-20261227/output/audit.json
  role: data
  note: 主検証器実測値正本 (ALL-PASS・byte-identical)
- path: research/experiments/edge-m1-structure-0445z-20261227/output/edge-spot-s15-16.json
  role: data
  note: C2実測値正本
- path: research/experiments/edge-m1-structure-0445z-20261227/output/alleq-dist.json
  role: data
  note: 全等族dist表正本 (凍結値+再計算)
- path: research/experiments/edge-m1-structure-0445z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (公開キットとsha256一致 865b2f71...)
- path: research/experiments/edge-m1-structure-0445z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (公開キットとsha256一致 0be18a3d...)
- path: research/experiments/edge-m1-structure-0445z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (公開キットとsha256一致 cc006de0...)
- path: research/experiments/edge-m1-structure-0445z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-edge-m1-structure.md
  role: log
  note: 実行記録 (K3514後の継続探索・開始則探索の失敗仮説・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1族band端 (行s-3) の構造決定と全等族データ拡張。
  (1) EDGE-M1構造: 逸脱=連続奇数Rブロック・末端R=2s-3・値(s%2)/2・
  開始は奇数でs+1+(s%2)以上・s≥6で零逸脱族なし (s=6..16完全・予想)。
  K3513 log次課題1 (band端の奇数Rブロック決定則) のm=1側で、終端・値・
  形状確定・開始則は未解決。(2) 子簡約: 一般族のA/B子がBAND-M1で
  lad1_1に落ち、body band1との差はB子 (単一トークンv) とC子 (行s-4) に
  正確に局所化 (手構成・C3機械ガード)。(3) (S2,1^ones)崩壊仮説の反証
  (337反例点)。(4) 全等族dist表: a=5,7は2w-2[w奇]が計算点すべてで成立、
  a=6,8は2w+散在-1外れ ((5,6),(7,6),(3,8))・閉形式なし。標準11×11の
  空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・3検証器とも2回実行で出力byte-identical):
  C0: 交叉 (v・CF・lad1_1 x=3..30 vs 機関) bad 0。C1: EDGE-M1構造
  s=6..14全343族 (n≥3) 各族完全 (8,838点): 連続奇数ブロック343/343・
  末端2s-3が343/343・値(s%2)/2が343/343・開始境界343/343・零逸脱0。
  C2: s=15 (133族・4,356点)・s=16 (174族・6,098点) 完全・全法則成立。
  C3: 子簡約ガード s=6..12・118一般族・A子/ B子 vs lad1_1 (6,408点) bad 0。
  C5: (S2,1^ones)仮説 337反例点 (s=6..14)・反証確定。TAMPER 3/3検知
  (T1誤末端2s-5・T2誤値・T3端行全面崩壊誤主張)。alleq-dist: a=3..8・
  47点の凍結値と再計算一致 (ALL-PASS)。
