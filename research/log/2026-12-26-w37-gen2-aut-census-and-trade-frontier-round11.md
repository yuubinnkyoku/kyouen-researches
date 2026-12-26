# log: gen2全11,524の自己同型完全分類（非対称1,646追加）、抽出トレードのgen2適用で新m4 222追加、固定Y0 hybrid全数負 — 2026-12-26 round11

開始時 main df17725882 クリーン。round11新規は当初K3401/K3402としたが、統合時originで
K3402が他laneに使用済みでmax3407まで先行していたため **K3408**（gen2全Aut census・
非対称1,646追加）、**K3409**（全2955トレード×gen211524→新m4 222追加・
gen2差高交差全connected・Y0二親hybrid73対全mixed）へ再採番。既存K3399/3400等は不変。
teammate/AIはcommitせずrootが独立検証・curate。

## 1. gen2全11,524自己同型census（K3408）

- worker asym-gen2がgen2新m4 covers11,524 masks=5,762相補対を全件、200頂点
  line-collinearity graphとcolored incidence graph両方でexhaustive分類。
  `all_rows_complete_line/bip=true`, `incomplete_rows=[]`。
- **位数分布（両graphで11524/11524一致）**:
  |Aut|=1 **1,646 masks=823相補対**、2が8,382、4が1,296、6が54、8が146。
  相補対も両員同位（1+1:823,2+2:4191,4+4:648,6+6:27,8+8:73）。147 classes全均一。
- trivial1,646の内訳:
  - gen2 NEW-ONLY65 classes中 **14 classes・598 masks=299 pairs**がtrivial
    `[22,23,50,51,56,57,83,85,119,120,122,123,125,126]`、sizes105,105,65,65,
    63,63,40,40,9,9,9,9,8,8、ovY034..66。
  - round9-profile-match76 classes中10 classes・1,048 masksがtrivial
    `[16,17,18,19,34,35,38,39,40,41]`、ovY028..72。
  - known-profile-match6 classes54 masksは全て位数6でtrivial0。
  - 新位数8はNEW-ONLY classes[60,61,111,112]計146。位数6はknown-matchのみ。
- 検証: tracked Python IR gen2 NEW-ONLY1510両graph完走663.5秒16workers一致。
  C exact port `ir_aut.c`はround9 round10 census1670とcount/complete/nodes/order
  完全一致検証後、gen2全11524を12threads256.2秒failures0。Python vs C NEW-ONLY
  1510/1510一致。24 trivial class witnessをtracked Pythonへ再入力24/24 identity。
  **root独立NetworkX GraphMatcher full enumeration**: gen2 mask0 hex
  `0xe1f41b6b...` line graph2400edges degree24、autos=1 identityのみ110.95秒、
  early breakなし（`root/gen2_witness0_nx.json/log`）。
- よってgen2から新たに**1,646個の非対称（trivial stabilizer）exact m4 cover**。
  Round9の164と不交なので明示的非対称m4証人 **合計1,810個**。
- tracked `w37-asymmetric-gen2-census-round11-20261226` 5.37MB:
  README/REPORT、census_summary/全TSV、trivial1646 hex/aut gz、24 class witnesses、
  C/Python/検証コード・ログ、root NX証人。

## 2. 全2955抽出トレードをgen2 11,524へ適用（K3409）

- worker trade-gen2がround10 distinct_trades2955（sizes24..50）をgen2全11524へ
  bitset適用。**34,053,420 tests、3,258 valid events**。naive独立再列挙も完全一致。
  target region known8/r9 154/gen2 2844/outside252 events→**outside236 distinct
  masks=118相補対**。全loads4・相補閉検証。
  - うちbase162再発見12、extra12再発見2、**brand-new222**（過去の
    known+r9+gen2+base162+extra12全部と異なる）。event multiplicity222×1,12×2,2×3。
    first-witness trade sizes24:188,28:10,39:4,41:2,43:2,44:4,50:26。
  - source gen2のうちany event2540 covers、outside event248 covers。
- 明示catalog外新m4 cover: round9 1,670 + round10新11,620 + round11新222
  = **13,512個**。既知+r9外11,842個。
- profiles全236個別厳密hist:36 distinct。status:
  gen2-new-only65類一致174、round9 76類一致48、known383一致2、extra12-only2類12、
  newtrades-only2類0、**UNSEEN beyond明示528=0、新class0**。brand-new222は28 profiles
  （gen2-only164,r9-profile46,known2,extra12-only10）。既知外profile class145のまま、
  既知383含む明示総数528のまま。extra12-only2類に新mask10追加。
- **全236 CaDiCaL195 direct exactly2of4 UNSAT236/SAT0/witness0**7.05秒。新222含め
  新2coverなし。ovY0 range33..67/33値、0/100なし→固定Y0容器なし。
- tracked `w37-trade-apply-gen2-round11-20261226` 439KB:
  README/REPORT、apply_summary/outside236 masks/events/profiles/split、naive独立
  検証・input監査ログ、scripts。

## 3. 小トレード・既知2cover・固定Y0 recomb（root/worker）

- **gen2新同士・r9新との全交差**: rootがgen2-gen2全66,395,526対、
  gen2-r9全19,245,080対をbit_count走査。最大s=176、177超0。s≥140ヒスト取得。
  s≥166全gen2-gen2 3,292対・gen2-r9 2,614対を差の二部交差graph成分分解:
  全対単一連結、サイズ24/28/31/32/34のみ。s160..165もgen2-gen2 7,776対・
  gen2-r9 2,412対全単一連結サイズ35..40のみ。**s≥160全対connected、最小24**。
  a<24新trade証人なし。s159以下未分解。
- **既知2cover1428へ2955トレード適用**（root）: 全3.34秒、有効切替え2 eventsのみ、
  2 targetsとも固定1428外・Y0_type profile(ovY0 21,24)。Sp移送walkで既知1428
  maskに103,007/35,062 step到達→既知pseudo orbit移送で新orbitなし。新2coverなし。
- **forced-Y0二親hybrid全数負**（Muse AI rank1、worker y0-recomb＋root独立）:
  明示m4 covers全40,910（known27480∪gen2 11524∪r9 1670∪new236）の
  `Y0⊂P∪Q` pairを全走査: ORfull20,528、complement20,455、genuine noncomp**73**
  （k-k2,k-g45,k-r7,g-g8,g-r11）。73対全部が単一連結成分でY0のP側・Q側両方を含む
  mixed→**Y0含有hybrid0**。二親成分切替法では固定Y0容器は得られない厳密負。
  workerはさらに一般balanced sub-trade MILP（P\Qから除去x、Q\Pから追加y、
  Y0のP側は除去禁止・Q側は追加強制、全400点incidence等）をHiGHSで73対に実行:
  **73/73 INFEASIBLE、witness0**15.1秒。二親の任意部分tradeでも容器化不能を
  solver報告（独立CP-SAT未確認）。多親・一般SATは未証明。
  tracked `w37-y0-recombination-round11-20261226` 2.12MB、root独立ログ。
- **近分割SA上界（worker near-gen2、補助）**: C fixed100 SA2restarts×500k、
  uint16 export修正・独立Pythonで全record geometry一致。round9全1670 minE16
  (D32) on10 covers、gen2全11524 minE16 on146 covers（77NEW_ONLY+69r9match）。
  E16 loads{1:16,2:368,3:16}。あくまでheuristic上界、E<16未評価・最適性未証明。
  repair CP-SAT/local searchはtimeboxで未実行、新2coverなし。tracked負の補助記録
  `w37-near-split-gen2-round11-20261226`。次は検証済E16 new-only coloringsから
  reservoirを使ったrepair。
- AI round11: Muse103.23秒345語、DeepSeek plain154.89秒363語、両方初回回答。
  提案のforced-Y0 hybridsを全数負で検証、trade switching onto known2coversも
  既知移送のみ、D32 repairは未実行、intersection c=3等は未。tracked
  `w37-ai-scouting-round11-20261226`。モデル推定オッズ証拠にしない。
- y0-push最初のworkerはtransport failureで成果なし、replacement y0-recombで検証。

## 4. 状態・次

- 正の蓄積: 非対称m4 cover明示 **1,810個**、catalog外新m4 cover **13,512個**、
  明示profile **528類**（既知383＋新145）。Round11は新profile classなし、
  新2cover・固定Y0容器・a<24tradeもなし。
- 未決の核心は変わらず: 新しい2cover（非対称含む）、素な2cover対、固定Y0拡張、
  a16..23トレード。E16 new-only near-half 77 covers/146 gen2からのrepairが次の現実的試行。
- 新K3408,K3409、targeted validate後commit/push。scratch/cache削除。
