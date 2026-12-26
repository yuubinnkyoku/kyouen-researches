# log: E16 near-half repairで既知orbit海の2-cover186個を構成、非対称m4 1,962個へ、XOR/spread/closure全数負 — 2026-12-26 round12

開始時 main b1bdfefe45 クリーン。round12新規 **K3416**（E16 repair・全400直線tabuで
186新規explicit2covers、全件既知pseudo orbit移送、非対称2cover未取得）、**K3417**
（全840M pair交差・XOR/spread-splice/2cover trade closureの有限全数負）。
**K3408更新**（round11新236と未分類r10only82のAut完全分類、非対称合計1,962）。
既存K3399/3400/3408/3409等の主張は不変。teammate/AIはcommitせずrootが独立検証。

## 1. K3416: E16 near-half repairの大規模な出力と既知orbit性

- tracked round11検証済H0: round9 10、gen2 146（NEW_ONLY77: class60=50,111=11,
  116=10,134=6; round9profile class37=69）。全156でH0⊂C100直線、loads
  `{1:16,2:368,3:16}`、P=Σdev²=32、D=32、正の過剰16点をroot/worker再検証。
- **局所地形**: H0は全156でstrict single-swap local minimum。最良ΔP=+8、288 ties、
  greedy0歩。ネットワーク全体のenergy定義P=Σ(load−2)²、I=(P+800)/2。
- **tabu search（全400直線・固定size100・16 OpenMP threads）**:
  pilot8候補×2restarts×25s→8 hits。mass1156候補×2restarts×20s→312tasks,
  178 found tasks,178 distinct covers,131/156候補hit。pilotとmassはmask不交
  →**186 distinct valid2covers**、134/156候補が≥1hit。gen2 NEW_ONLY77では
  67/77候補hit・97 distinct covers。r9 8/10候補12covers、class37 59/69候補77covers。
  全186独立検証:100相異なる直線・400点loads全て2・400辺8正則。
  - profiles **H_A136・H_B30・Y0_type20**のみ。新profile0、新orbit0。
    pilot内訳 H_A4,H_B3,Y0type1。overlapY0 13..40（0/100なし）。C由来31..75、
    C外から追加25..69、H0と一致12..41。既知orbitの新explicit実現186個。
- **既知orbit同定**: tracked pseudo_full_240.logからknown1428復元
  （H_A586/H_B428/Y0_type414）。186全件direct known1428=0。しかしrandom Sp
  transvection walk budget2,000,000で**186/186がknown1428 maskに命中**:
  min47/median68301.5/max827518 step、118件≤100k、2件>500k。control12非coverは0命中。
  命中maskも1428有効mask。全186はg(K)であり非自明involution固定Bの共役
  g^-1Bgで固定→**非対称2coverではない**。
- **独立CP-SAT bounded repair**（全400直線、R⊂H0除去/A⊂outside追加、
  |R|=|A|=t、点load式、t最小化）:
  worker: 8 runs8 valid証人。pilot gen2_404 t70 H_A(bound21)はwalk iter63421で1428命中。
  nearest-valid hint7 runs: gen2_4598 t44 Y0type、gen2_1633/4356/8934 t46 H_A、
  gen2_10139 t46 H_B、gen2_5025 t48 H_A、gen2_404 t59 H_B。7件とも固定1428 direct
  member。固定1428へのdistance min44がgen2_4598一意、t46が4件等。新profile0。
  root独立16workers: gen2_404 t48 bound28 Y0type→walk4034、gen2_675 t39 H_A→
  walk92654、gen2_1347 t67 H_A→walk25482、r9_128 t75 H_A→walk112549。
  4件ともdirect固定外だが既知orbit移送。同じH0からH_A/Y0type/H_B等複数既知profileに
  到達可能。t<44不出は探索有界、最適性・非存在は未証明。
- tracked `w37-repair-e16-localsearch-round12-20261226`1.1MB、
  `w37-repair-e16-cpsat-round12-20261226`144KB（root証人/log含む）。

## 2. K3408更新: round11新236＋未分類r10only82のAut census

- round11 new236全件両graph完全分類、line/bip236/236一致。
  orders `{1:136,2:72,4:26,24:2}`、相補118対両員同位。
  trivial136=68対は既知gen2 trivial classes {22,23,125,126,56,57}のみ、
  新trivial class0。134 brand-new＋2 base162再発見。ovY033..67。
  order24新最高2masks=1対（known-profile pair42、brand-new）は新自己同型型。
- optional r10only82 = round10 outside174からgen2・r11new236を除く
  base162由来72+extra12由来10。同じC portで82完走、line/bip82一致。
  orders `{1:16,2:34,3:4,4:6,6:2,24:10,60:10}`。trivial16=8対は全てbase162由来で
  既知classes {22,23,50,51,56,57}内、新trivial class0。order3/6/24/60出現、
  order60が新最高10masks5対・complete cap64未到達。optional82はCのみ・
  direct Python再列挙未実行（Cは25 held-out gen2+36 r11newで検証）。
- 4不交明示集合の非対称m4 cover合計 **164+1646+136+16=1,962個=981相補対**。
  trivial profile classesは引き続き既知24 classesのみ。
- tracked `w37-asymmetric-new236-round12-20261226`373KB（summary/236証人/
  r10only82 summary・証人/scripts/logs）。

## 3. K3417: 交差XOR・spread splice・2cover trade closure全数負

- **全40,992 m4 covers・全840,151,536 unordered pairs** C/OpenMP scan1.46s:
  max交差176、s>176=0 →全catalogからa<24 trade読めず。
  s150 pairs84692。全pair400点intersection load厳密計算→**constant load3は0**、
  190署名全て非constant →c3 XOR 2cover0。既知known1428 profile self-test一致、
  pure Python audit23/23一致。gen2/r9/新236/r10only82/known全pool。
- **spread-complement splice**: W(3,7) tracked全spread1176本を使用。
  明示新m4 cover全13,512（gen211524+r9 1670+new236236+r10only82）について
  M内含有spread0、M^c内含有spread0、both候補0。S⊂M,T⊂M^cならS∪Tが2cover、
  (M∖S)∪Tでc3 XOR例だが、そもそもspread含有が全件0。DeepSeek提案経路不成立。
- **既知2cover1428のtrade-switch closure**: 抽出2955tradeを反復適用。
  wave1有効切替え2 events→族外target2（Y0_type、ovY0 21,24）、wave2新0で
  **1430飽和**。2 targetsともSp walkでfixed1428へ103007/35062 step命中、
  既知pseudo orbit移送。新2cover/orbitなし。root初回scanと同結果。
- **root補助** gen2-new同士/r9差s≥160全対connected最小24はround11 K3409に既記載。
  c3 s150 root独立80 pairs(new236関与)もconstant3=0でworker全数と整合。
- tracked `w37-xor-intersections-round12-20261226`128KB＋root evidence。

## 4. AI round12・状態

- Muse55.41秒341語、DeepSeek plain146.59秒311語、両方初回回答。
  Muse E16 exact ε-trade/targeted c3/triple Boolean/distance pair、DeepSeek
  spread-complement splice/E16 exact repair/triple parity/direct split。
  E16 repair→K3416、spread splice→K3417全数負、targeted c3→K3417全数負。
  E16 small-t parity t1/t2未実行、多親Boolean未実行。tracked
  `w37-ai-scouting-round12-20261226`。
- 正の前進: 非対称m4 cover明示 **1,962個**（最高order60含む新自己同型型）、
  E16 repairで既知orbitの新explicit2cover **186個**、新最高order60 m4。
  新2cover orbit・非対称2cover・固定Y0拡張・a<24tradeは未取得。
- K3408更新、K3416,K3417新規、targeted validate後commit/push。scratch/cache削除。
