---
id: K3393
title: "自己同形a=24トレードスイッチで既知catalog外の新m4 cover 1,670個（835相補対）を発見: 100,000 random Sp(4,7)画像→1,714 valid switches。全件200直線loads4、厳密skew-CN profileは76種で保存既知catalog27,480の383 profileと全て不一致＝少なくとも76の新グラフ型・新射影軌道群。全1,670個CaDiCaLで分割不能、Y0重なり28..72で非包含。最初のcanonical coverは非自明グラフ自己同型を持ち非対称性は未証明"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- automorphic switching of a24 trades produces 1670 new m4 covers outside the tracked catalog
- random Sp(4,7) images of explicit partial-spread trades switch tracked covers
- 76 new skew-common-neighbour graph profiles among switched m4 covers
- all switched m4 covers are unsplittable by direct CaDiCaL exactly-2-of-4
- 1714 valid switch events from 100000 symplectic images
- first discovered switched m4 cover has a nontrivial graph automorphism
relations:
- type: depends_on
  target: K3390
  note: "round7/8の明示a24トレード2種（各A,R24部分spread・同じ192点）をランダムSp画像に移し、既知m4 coverへ印加して新coverを得た。第二a24も716 eventsと有効に働く"
- type: depends_on
  target: K3314
  note: "round4の最大既知catalog27,480（五源closed27,426+known48+zero2+extra complements2）を照合・sourceに使用。新1,670 maskはどれもcatalog外で、保存既知のprofile383種のどれにも一致しない。K3351『新exact m4なし』は局所探索の範囲に限定され、本項が別操作で正例を初発見"
- type: related
  target: K3351
  note: "K3351のrandom swap局所探索は新exact解0だった。本項は局所スワップでなく自己同形trade switchingという離散操作で、1,058個の既知対称coverから新profile76種のm4 coverを1,670個生成。探索法の対照"
- type: related
  target: K3293
  note: "K3293はY0と素な2-coverならtrivial stabilizerと示した。本項の新m4 coverはY0と28..72本重なり非包含・非素ではない。最初のcanonical hitはグラフ自己同型を少なくとも1つ持つため非対称m4の正例ではない。stabilizer自明性は未主張"
- type: related
  target: K3350
  note: "K3350は既知pseudo族2-cover移送のY0重なり下限観測とrepair壁。本項はm4 coverの新しい族を発見したが、全1,670個分割不能で新しい2-cover/素な対は得ていない。固定Y0拡張は依然未解決"
- type: related
  target: K3352
  note: "既知spread全数やm4分割不能の負結果とは独立に、trade switchingで既存対称m4の外へ出る新しい生成法を確立。新coverの分割可能性も全数否定されたが、新trade適用先の拡大自体が新知見"
artifacts:
- path: research/experiments/w37-automorphic-switch-round9-20261226/README.md
  role: source
  note: "root統合要約: 手法、catalog reconciliation、root独立profile383 vs新76 ALL NEW-ONLY、全1670分割UNSAT、Y0重なり、最初のaut非自明、限界"
- path: research/experiments/w37-automorphic-switch-round9-20261226/REPORT.md
  role: source
  note: "worker最終報告: 100k sweep、1714 events、1670 masks/835 pairs、台帳、source/trade/orientation統計、canonical witness、profile/軌道監査、限界"
- path: research/experiments/w37-automorphic-switch-round9-20261226/sweep_round9.py
  role: solver
  note: "Sp(4,7) random transvection walk16画像で両a24 trade両辺を写し、既知catalog cover bitsetへ包含/非交差を厳密判定してC'を生成"
- path: research/experiments/w37-automorphic-switch-round9-20261226/output/new_covers_all1670_masks.txt.gz
  role: certificate
  note: "発見した全1,670の相異なる400-bit mask hex（835相補対）。catalog27,480に0件"
- path: research/experiments/w37-automorphic-switch-round9-20261226/output/new_covers_canonical835.jsonl.gz
  role: certificate
  note: "835相補対の代表各1件。hex/SHA256/200直線/2400辺24正則1600三角形/skew hist/spectrum/profile id/overlapY0/g transvection列/trade/orientation/source cover"
- path: research/experiments/w37-automorphic-switch-round9-20261226/hits_bench100k.json.gz
  role: data
  note: "全1,714 VALID_SWITCH event記録。両辺trade検証・C,C' loads4・C'非catalog・g列・source coverを含む"
- path: research/experiments/w37-automorphic-switch-round9-20261226/compare_known_profiles.py
  role: verifier
  note: "rootが既知全27,480のprofileを並列再計算し383種を得る。新1670 masksのprofileを同条件で計算し76種すべて既知383種と不一致、1670/1670 NEW-ONLYをassert"
- path: research/experiments/w37-automorphic-switch-round9-20261226/profile_comparison.json
  role: certificate
  note: "known_catalog_masks27480,known_distinct_profiles383,new_unique_masks1670,new_mask_events1714,new_distinct_profiles76,new_profiles_also_known[],new-only該当1670全件、既知profile counts"
- path: research/experiments/w37-automorphic-switch-round9-20261226/output/root_split_final1670.json
  role: certificate
  note: "全1670についてCaDiCaL195 direct exactly2of4 CNF（200変数4000節）が1670/1670 UNSAT、split witness0、overlapY0 histogram min28 max72"
- path: research/experiments/w37-automorphic-switch-round9-20261226/output/first_new_cover_graph_automorphisms.json
  role: data
  note: "canonical first hit coverのNetworkX GraphMatcher: identity+196頂点移動4固定の非自明auto計2個。非対称でない実例"
scope: "Sp(4,7) randomized walk16×100,000 imagesによるboth a24 tradesのautomorphic switching。1,714 valid events/1,670 distinct new masksは観測された下界で全軌道ではない。新profile76は既知保存catalog27,480のprofile383と照合したnew-only相対主張。全1670の分割不能は直接CNF UNSAT。非対称/stabilizer自明・全Aut軌道分類・新しい2-cover・固定Y0拡張は未主張/未解決。"
evidence: |
  **(1) 操作と台帳** a24 trade `t=1_R−1_A`は両辺R,A24直線が同じ192点を各1回覆う
  部分spread。既知m4 cover CがR⊂C,A∩C=∅なら `C'=(C∖R)∪A` は再びloads4、
  逆も同様。固定画像ではround7/8適用0だったが、Symplectic群Sp(4,7)の
  random transvection walk16でtrade両辺を写すと、既知catalogへの包含が頻繁に起こる。
  maximal既知catalog27480 masks=五源closed27426（p5 872+p3_00 closed5366+
  p3_01 closed21166+B10+C12）+NONS known48+zero-fixed2+p3 invariant complements2。
  各gについて各trade両辺4通りを巨大bitsetで既知cover全件と照合し、含むcoverに
  対して反対辺との非交差をexact判定。
  ```
    samples100,000 random Sp images (seed20261226)
    valid switch events                 1,714
    distinct new masks                   1,670 (=835 complement pairs)
    events whose C' in catalog           0
    distinct source catalog covers hit   1,058
    trade1 / trade2 events               998 / 716
    R_in_C / A_in_C                      857 / 857 (complement pairing)
    source primary p3_01/p5/p3_00/known48 1122 / 216 / 200 / 176
  ```
  全eventで画像辺は部分spread・trade等・C,C' loads4・200直線を検証。
  identity画像はvalid0（R1は1coverに含まれるがA1と交差）。発見下界でありSp全軌道でない。

  **(2) 独立profile監査で全件が新profile**
  rootは最終hitsからunique1,670 masksを再構成し、wplane座標で全件200直線・
  全400点loads4を確認。line-collinearity graphは全件2,400辺・24正則・1,600三角形、
  隣接共通近傍は常に2。skew pair17,500の共通近傍数分布を厳密整数で計算。
  - 既知catalog全27,480個のprofileをrootが8プロセスで再計算: **既知は383種のみ**。
  - 新1,670個は **76種**のprofileに分かれ、**76種全てが既知383種に無い
    NEW-ONLY**。新1,670個全部がNEW-ONLY profileに属する（共有0）。
  - 厳密ヒストグラムはcollinearity graph非同型の十分条件。よって新1,670個は
    互いに少なくとも76の非同型graph型・射影軌道に分かれ、既知保存対称catalog
    27,480個のどのGSp軌道ともprofileが異なる。
  - したがって **既知catalog外の新しいm4 cover族を初めて明示発見**。K3351の
    random swap局所探索が新exact解0だったのとは別の離散的自己同形trade操作。
    例: canonical first hit hex
    `e7362bd14eb68e09e70b3b58d2a2fe22e69b246f2d81db5ac439cd586f2768175b9253b3ac0be2ba34d6d329348c546e463`。
  - **非対称性は未証明**。canonical first hitのgraph自己同型をNetworkX
    GraphMatcherで列挙するとidentityと196頂点を動かし4頂点固定する非自明元の
    計2個（少なくとも位数2）。よって同coverは非対称ではない。全1,670の
    stabilizer/aut分類は未実行。profileが保存catalogに無いことは、未保存の
    対称族でないことを証明しない。

  **(3) 全1,670個が分割不能**
  新unique1670各Cについて、C中200直線から100直線Hを選び各点C中4直線から
  ちょうど2本選ぶdirect exactly-2-of-4 CNF（200変数・各点の4直線から、
  合計4,000節）をCaDiCaL195で判定。**1670/1670 UNSAT、split witness0**、
  総時間36.1秒。Cの相補対も集合に含まれるので全pair両側を網羅。
  よってこの新m4族のどのcoverも2つの2-coverに分割されず、新しい2-coverは
  本項から得られていない。K3314の既知対称catalog分割不能性とは別の新cover群。

  **(4) Y0・固定拡張** 新1,670個のY0重なりは最小28・最大72（39種）、
  overlap100=0。Y0を含む新containerなし、Y0と素でもない。全件分割不能なので
  Y0∪Z候補もない。固定Y0拡張・非対称2-cover問題は依然未決。

  **(5) round10追記: complement-profile補正** skew-CN histogramは相補coverで
  不変でない。round10が全mask個別計算で確認した（canonical835 pair0の
  complement histはcanonicalと異なる）。round9 REPORT内の「complements preserve
  this profile」等の表現は誤り。本項の1,670 masks/76 classes/全件NEW-ONLYは
  各maskを個別計算した結果で影響なし。詳細はK3400と
  `w37-switch-closure-round10-20261226/README.md`。
---

## 要約

a=24トレードの自己同形画像を既知m4 coverへ切り替える操作で、**既知catalog外の
新m4 coverを1,670個（835相補対）発見**した。100,000 random Sp画像から1,714の
有効切替えが起き、全件200直線・loads4。厳密な線交差グラフprofileを計算すると
新1,670個は76種に分かれ、最大既知catalog27,480個の383 profileのどれとも一致しない
**全件NEW-ONLY**。よって少なくとも76の新graph型・新射影軌道群であり、既知の
対称m4 cover中心だった状況を初めて破った。全1,670個はdirect CNFで分割不能、
Y0重なり28..72で非包含・非素。最初のcanonical coverは非自明graph自己同型を持ち、
非対称性・stabilizer自明性は未証明。新しい2-coverや固定Y0解決は未到達。

詳細・証人・検証は [round9 switch README](../experiments/w37-automorphic-switch-round9-20261226/README.md)。
