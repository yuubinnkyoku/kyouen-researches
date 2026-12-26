# log: 重なり2移送証人とexact repair距離壁82、m4局所探索のI2412トラップ、全spread1176の素対0 — 2026-12-26 round6

開始時 main 7c7ceb6af6 へ追いつき（他レーンが7hで183コミット前進）、round4–5の
成果は既にoriginにあった。新規仮番号 K3317–K3319 は執筆中に他レーンが取得した
ため、出版直前に **K3350–K3352** へ再採番（自分の新規3ファイル・参照・logのみ）。
K3316は同一命題のround6証拠追加のため更新。K3315/3314不変。teammate全員commitせず、
rootが独立検証・curate・出版。新規実験4本、計約1.4MB。

## 1. round6 2-cover局所探索: 新しい生成60個も既知3 profileのみ（K3316更新・K3350）

### 新2-coverとprofile
- worker new2coversは既知m4 coverのランダム100直線半分をseedにwarm tabu/kick、
  random-start weighted penalty tabu `J=I+λ|S∩Y0|`、Y0線置換、300直線pool等を実行。
- 検証済み65 unique記録中60個が新規生成（他5はY0・round5原稿の再発見）。
  全件100相異なる等方直線・loads{2:400}。profileは既知3型のみ:
  **H_A41・H_B9・Y0-type10**。第4profile0・非対称新軌道0・素2-cover0。
  m4半分seedは新basinとして有効で31/60を生み、Y0-type6個などround5と違う顔触れも
  出たが、既知3型の外へは出なかった。
- 最小Y0重なりがround5の5から**2**へ低下。wpen証人:
  - H_B ov2 `lam5_r1_ten12_bestJ` sha3eb8af6a..., H_A/ Y0型 profile exact一致。
  - Y0-type ov2 `lam5_r7_ten12_bestJ` sha699f3daf...
  - H_A ov3 `lam2_r4_ten12_bestJ`、Y0-type ov3 `y0_lam2_r3_bestJ`、H_A ov4等。
- root独立検証: ov2 H_B loads{2:400}, hist{2296,1744,476,32,2}、ov2 Y0-type
  loads{2:400}, hist{2422,1592,416,104,16}。ov3 Y0-type hist同、ov4 H_A hist
  {2356,1664,456,72,2}。
- **重要: 低重なり証人も全て既知pseudo族のSp移送**。rootは固定pseudo1428 mask集合へ
  ランダムSp移送を照合: H_B ov2は反復832、Y0-type ov2は37,716、Y0-type ov3は
  86,132、H_A ov4は24,100で完全一致。出力round6_*_in_pseudo_orbit.json。
  元証人自身は固定1428に直接無いが既知族の別移送。安定化群は共役位数2元を含み、
  K3293により素になり得ない。ov2はK3290のY0移送軌道min2と同じ水準。
  「新しい生成2-cover」は新規オブジェクトではなく、既知対称族の移送の再発見。
- E3b: Y0を2–30 swap摂動したitabu24本は全て25反復以内にexact Y0へ回帰。
  Y0は非常に孤立。E1 m4内部tabuはbalanced分割なし、E5 pools0、E5b forbidding
  known lines0等worker REPORT参照。SA/大域LNS/完全catalogue repulsionは未実行。

### exact repair距離下限（worker ai-round6 S0 + root）
- **残差S0** = round5 `near_disjoint_I408.json`: Y0外100直線、loads{1:8,2:384,3:8}、
  I408、二乗load偏差16、**有効2-coverではない**。不足8点は全てY0直線103上、
  過剰8点は全てY0直線117上。S0からremoval t・addition t（S0∪Y0外）でloads2へ
  直すexact repairモデル。初等的にt≥8。
  - CP-SAT: **t=8..40全INFEASIBLE**（t8..20 0.13–0.25秒、t21..37 0.20–2.56秒、
    t38/39/40はretry cap15秒で9.91/5.15/6.67秒）。t41..80はcap4秒UNKNOWN。
    → **t≥41、Hamming距離≥82**。HiGHS独立: t8,20,35,36,37 INFEASIBLE、
    t38..40は8秒timeoutで矛盾なし。CP-SAT verdictsでDRAT未生成。
- **rootの有効2-cover中心の距離** H=overlap rの有効2-cover、Z0=H∖Y0。
  素なZはZ0からa本除きH∪Y0外からa+r本加えて100直線で、Hamming=r+2a。
  固定a CP-SAT各1–6秒:
  ```
    center              r   INFEASIBLE          confirmed上限   next UNKNOWN
    H_B ov2 (wpen)      2   a1..39              edits≤80        a40 edits82
    Y0-type ov3         3   a1..36              edits≤75        a37 edits77
    H_B ov5 (round5)    5   a1..35              edits≤75        a36 edits77
    H_A ov4             4   未実行
  ```
  重なり2中心で**Hamming≤80内に素2-coverなし**（距離偶数→存在すれば≥82）。
  重なり3/5中心も≤75排除。これらは各中心の完全INFEASIBLE局所下限で大域定理でない。
- rootのrepair_distance_bound.py、output/repair_overlap{2,3,5}_distance_bound.json。
  ai-round6のs0_repair_summary.json、各probe JSON。→ **K3350**。
- K3316のround5記述「観測最小5」はround6で更新: 5はround5移送samplesの観測で、
  wpen直接探索が2を発見。ただし同じ既知族移送。K3316 title/evidence/artifact更新。

## 2. 対称性なしm4局所探索: 新exact解0、I2412の深いトラップ（K3351）

worker m4-local + root独立適応のC SA/tabu/ILS。I(S)=ΣC(load,2)=交差対数、
exact m4 iff I=2400（Σ(load−4)^2=2I−4800）。random200期待I≈2793。
- worker SA16 schedules・1,113 cooling cycles・**2.35B swap提案**、bestI2414、exact0。
  tabu best2418、ILS best2425。root独立tabu6 seeds×90秒もbest2412–2414。
- 既知8 exact coversをseedにk=1..40 random swaps→steepest descent
  **63,686 trials**、I2400到達63,389回は**全て初期seed自身**、他exact0。
  worker C HIT32記録は重複除去8 unique（既知seedのみ）、独立検証8/8既知・新規0。
- near-m4 I2412状態（root t202/t301/t305・worker best）はloads `{3:12,4:376,5:12}`、
  E=24。全396,010,000個の2-out/2-in swapをexact評価し最小ΔI=+4(t202)/+3(t301,t305)、
  負・ゼロなし。warm SA861 cycles毎回I2412へ、zero-delta plateau118,464 moves・
  sampled93状態の全2-swapも出口なし。
- CP-SAT Hamming近傍: t301 D=32 INFEASIBLE→距離≥34、t202 D=40 INFEASIBLE→≥42、
  t305 D=40 INFEASIBLE→≥42。各16.54/34.22/67.47秒。より大DはUNKNOWN。
  独立DRATなし。rootのCP-SAT repair60秒もUNKNOWNで整合。
- exact新m4は0なのでsplit test対象なし。**非対称m4の非存在ではなく局所アルゴリズムの
  有界負**。新しいm4が対称MILPで得たK3310/K3314との対照。→ **K3351**。
- 成果物 `w37-m4-local-round6-20261226` 約0.3MB、README/REPORT, ls4.c, repair_cpsat.py,
  verification.json, cpsat_repair_*.json。root scratch lead-m4lsは削除。

## 3. DeepSeek Muse round6とspread-packing棄却（K3352）

- **DeepSeek V4.1 Flash**は今回は回答成功: plain model（#maxなし）183.09秒、exit0、
  answer5205文字。提案Rank1 exact LNS around overlap5/残差、Rank2 a8..24 trades、
  Rank3 4 disjoint spreads、Rank4 two-colour joint SA。Muse Ember #maxは57.94秒、
  answer4914文字。両者ツールなし完走。AI記録 `w37-ai-scouting-round6-20261226`
  にraw/answer/meta/S0 repair/ANSWER_SUMMARY保存。モデル案は未検証扱い。
- **DeepSeek Rank3「4個の互いに素なspread」は既知結果で不可能**。spread-pack workerが
  root指示で独立検証:
  - W(3,7)の全spreadをbitset exact-cover DFSで完全列挙: **1176個**（=49·48/2）、
    各50直線loads{1:400}、独立2回同node数1,425,967・同集合。
  - 全690,900対の交差: 0が**0対**、1が176,400対、8が514,500対。互いに素なspread対0。
    固定spreadから残り350直線に第2spreadなしもnodes94,269でexhausted。
  - CP-SAT k2完全無対称800vars1200cons **INFEASIBLE24.04秒**、k2 x00=1 INFEASIBLE
    11.05秒、k4 x00=1 1600vars2000cons **INFEASIBLE13.16秒**。timeoutなし。
    よって任意k≥2のspread-packing、特に4-spread分割m4は不可能。
  - 既知2-cover catalog15047 entry監査: 完全100直線2-coverは15のみ
    （Y0+round5 14）、Y0-type1/H_A8/H_B6、全て非二部・balanced split0。
    4-spread和なら二部8正則になるはずで監査も整合。
  - 既知repo K1663/K1717・Ball–Govaerts–Storme素数q楕円ovoid相互交差と整合。
    worker新規objectなし。DeepSeek案の前提を独立に否定。→ **K3352**。
  - 成果物 `w37-spread-pack-round6-20261226` 約0.65MB。
- Muse/DeepSeek Rank1 repairはroot/S0 workerで実行し距離壁82。Muse S0を非対称と
  仮定していたが未検証。Trade a8..24・two-colour joint search・anti-profile heavy
  CP-SAT等は未実行。round6の新規非対称2-cover/新exact m4/素解は0。

## 4. その他・未決

- 他レーンがround6中にK3317–K3338を出版したため本laneはK3350–K3352で出版。
- 未決: 真に非対称な新2-cover、固定Y0をm4に拡張するZ、新exact/非対称m4。
  今回の重なり2証人も既知対称族、素になり得ない。残差S0の距離≥82は非coverを
  中心とする近傍壁で、t41+の距離や別basinの探索は未開拓。
- K3316更新、K3350–K3352新規ともtargeted validate 0エラー0警告。全artifact tracked存在。
  scratch・cache削除、容量確認後出版。
