---
id: K3350
title: "Y0重なり2の明示2-coverから素な2-coverまでHamming距離≥82: wpen局所探索がH_B型・Y0型の重なり2証人を発見（既知1428のSp移送と同定）。重なり3/4/5証人からも編集≤75は全INFEASIBLE、重なり0非cover残差I=408からは最近接素2-coverまで≥82編集（t=8..40全INFEASIBLE、一方t≥41不明）。CP-SATによる局所有界で大域非存在ではない"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- no Y0-disjoint 2-cover within 80 edits of observed overlap-2 2-cover
- weighted penalty tabu finds overlap-2 2-covers of profiles H_B and Y0-type
- exact Hamming neighborhood repair lower bound distance 82 from residual I408
- closed neighborhoods around low-overlap witnesses do not contain a disjoint 2-cover
- new basin random halves of known m4 covers yields 60 new transport certificates
relations:
- type: depends_on
  target: K3316
  note: "K3316の重なり5 H_B移送証人を開始点に、round6は重なり3 Y0-type/重なり4 H_A/重なり2 H_B,Y0-typeなどより近い明示2-coverを発見。いずれも既知pseudo族のSp移送と同定し、素な解までの編集距離をCP-SATで下から抑えた"
- type: related
  target: K3292
  note: "K3292は別のoverlap2 seedからZfree98の近傍編集≤40排除。本項は新しい明示overlap2 coverを中心にHamming≤80排除、さらに非cover残差I408からdistance≥82。中心・モデルが異なり互いに代替しない局所有界"
- type: related
  target: K3293
  note: "重なり2の証人も既知pseudo族のSp移送で共役位数2安定化群を持つ。K3293により素になり得ず、観測される最小重なり2はK3290のY0移送軌道min2と同水準。非対称一般2-coverの非存在は未決"
- type: depends_on
  target: K3314
  note: "round6は新2-cover 60個をランダムな既知m4 coverの半分から探索し、全件既知3 profileに留まった。重なり5以下の証人も全てpseudo族移送。新しい非対称2-coverはm4対称catalogからは出ていない"
- type: related
  target: K3296
  note: "K3296のDトラックは編集近傍で素な2-coverを否定した有界結果。本項はHamming距離モデルで異なる中心・距離82の局所下限を与える。固定Y0のm4拡張の非存在やtrade a≥8の非存在は主張しない"
artifacts:
- path: research/experiments/w37-orbit-local2cover-20261226/README.md
  role: source
  note: "round5 orbit結果と限界。round6の新証人・境界は本Kとround6 logを参照"
- path: research/experiments/w37-orbit-local2cover-20261226/repair_distance_bound.py
  role: solver
  note: "任意の重なりr=2,3,5の100直線2-cover Hについて、Z0=H∖Y0からa本除きY0外からa+r本加えて素2-coverにする固定a CP-SAT。Hamming=r+2a、各点load式。実行時間付きでINFEASIBLE/FEASIBLE/UNKNOWNを記録"
- path: research/experiments/w37-orbit-local2cover-20261226/output/repair_overlap5_distance_bound.json
  role: certificate
  note: "重なり5 H_B witness: a=1..35がINFEASIBLE（Hamming7..75）、a=36以降5秒UNKNOWN。最大化 confirmed edits75"
- path: research/experiments/w37-orbit-local2cover-20261226/output/repair_overlap3_distance_bound.json
  role: certificate
  note: "重なり3 Y0-type witness: a=1..36がINFEASIBLE（Hamming5..75）、a=37以降UNKNOWN"
- path: research/experiments/w37-orbit-local2cover-20261226/output/repair_overlap2_distance_bound.json
  role: certificate
  note: "重なり2 H_B witness: a=1..39がINFEASIBLE（Hamming4..80）、a=40以降6秒UNKNOWN。素なcoverまで≥82の直接証拠"
- path: research/experiments/w37-orbit-local2cover-20261226/output/round6_HB_ov2_in_pseudo_orbit.json
  role: certificate
  note: "重なり2 H_B witnessのランダムSp移送が反復832で既知固定pseudo1428 maskに一致。既知族移送の証明"
- path: research/experiments/w37-orbit-local2cover-20261226/output/round6_Y0type_ov2_in_pseudo_orbit.json
  role: certificate
  note: "重なり2 Y0-type witnessのSp移送が反復37,716で既知1428 maskに一致"
- path: research/experiments/w37-orbit-local2cover-20261226/output/round6_y0type_ov3_in_pseudo_orbit.json
  role: certificate
  note: "重なり3 Y0-type witnessのSp移送一致（反復86,132）"
- path: research/experiments/w37-orbit-local2cover-20261226/output/round6_HA_ov4_in_pseudo_orbit.json
  role: certificate
  note: "重なり4 H_A witnessのSp移送一致（反復24,100）"
- path: research/experiments/w37-new2covers-round6-20261226/README.md
  role: source
  note: "round6局所探索・探索数・全60証明書のprofile・最小重なり表・負結果。詳細はREPORT.md"
- path: research/experiments/w37-new2covers-round6-20261226/candidates_round6/lam5_r1_ten12_bestJ.json
  role: certificate
  note: "重なりY0=2のH_B型2-cover証明書。100直線loads{2:400}"
- path: research/experiments/w37-new2covers-round6-20261226/candidates_round6/lam5_r7_ten12_bestJ.json
  role: certificate
  note: "重なりY0=2のY0型2-cover証明書。100直線loads{2:400}"
- path: research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json
  role: data
  note: "重なり0非cover残差: 100直線全てY0外、loads{1:8,2:384,3:8}、I408、二乗偏差16。素2-coverではなく、ここからdist≥82の出発点"
- path: research/experiments/w37-ai-scouting-round6-20261226/s0_repair_summary.json
  role: certificate
  note: "残差S0のexact repair: t=removals=additions、Hamming=2t。CP-SAT t8..40全INFEASIBLE、t41..80 UNKNOWN。HiGHSはt35..37独立INFEASIBLE。t≥41つまり距離≥82"
- path: research/experiments/w37-ai-scouting-round6-20261226/ANSWER_SUMMARY.md
  role: source
  note: "Muse/DeepSeek round6回答、S0 repair詳細、既知負結果の評価、未実行案"
scope: "W(3,7)直線側2-cover。wpen局所探索が生成した明示3プロファイルの低重なり証人と、残差S0のCP-SAT編集モデルに限る。観測最小overlap2は非対称新軌道の存在を意味しない。距離下限は特定中心のHamming近傍についてのソルバ判定（DRAT/LRAT証明書なし）で、大域的最近接距離や素2-cover非存在の証明ではない。"
evidence: |
  **(1) round6局所探索と低重なり証人**
  worker new2covers はC incremental energy I(S)=ΣC(load,2)のweighted-penalty tabu
  `J=I+λ|S∩Y0|`や、既知m4 coverのランダム100直線半分をseedにしたtabu/kickを実行。
  検証済み65 unique記録のうち60個が新規生成（他5はY0とround5原稿の再発見）、
  全件100相異なる等方直線・loads{2:400}。profileは既知3型のみ:
  H_A41、H_B9、Y0-type10。**第4profile・非対称新軌道・素な2-coverは0**。
  最小Y0重なり:
  ```
    ovY0  profile   証人（tracked candidates_round6）
    2     H_B       lam5_r1_ten12_bestJ.json   sha 3eb8af6ad63380cc...
    2     Y0-type   lam5_r7_ten12_bestJ.json   sha 699f3daf5e7295bf...
    3     H_A       lam2_r4_ten12_bestJ.json   sha 2a01babd84ed16b4...
    3     Y0-type   y0_lam2_r3_bestJ.json       sha 433bed5e8bc711ad...
    4     H_A       y0_lam4_r2_bestJ.json       sha fdaac8f931b3a56e...
    5     H_B       round5 best_orbit_candidate
  ```
  root独立検証: ov2 H_B `lam5_r1...` は100直線loads{2:400}、hist
  `{0:2296,1:1744,2:476,3:32,4:2}`、ov2 Y0-type `lam5_r7...` hist
  `{0:2422,1:1592,2:416,3:104,4:16}`。seed m4 halvesから31/60生成、Y0-type6個など
  新しいseed basin自体は有効だったが、出力は既知profileのみ。
  wpenはround5の観測最小5を2まで下げた。ov=0,1の有効coverは今回0。

  **(2) 重なり2/3/4の証人も既知pseudo族のSp移送**
  rootは追跡1428固定pseudo invariant coversのmask集合へ、各証人のランダム
  symplectic transvection移送画像を照合した（全件直接は固定1428に無い）:
  ```
    witness             profile  M=分子 一致反復
    H_B ov2             H_B      1428   832
    Y0-type ov2         Y0-type  1428   37,716
    Y0-type ov3         Y0-type  1428   86,132
    H_A ov4             H_A      1428   24,100
  ```
  出力 `round6_*_in_pseudo_orbit.json`。したがって重なり2証人は既知pseudo不変
  coverの移送で、共役位数2安定化群を持つ。K3293によりどの移送もY0と素になれない。
  overlap2はK3290のY0移送軌道min2と同じ値だが、別の既知対称族の移送でも2に届いた。
  wpenが直接異なるprofileを出したわけではなく、60個全て既知3型。

  **(3) 重なりr証人から素2-coverまでのfixed-a Hamming近傍**
  Hを重なりr=|H∩Y0|の有効2-cover、Z0=H∖Y0（100−r直線）とする。素なZは
  Z0からa本除き、H∪Y0外からa+r本加えた形。Hamming(H,Z)=a+(a+r)=r+2a。
  各点pで `load_Z0(p)−deg_R(p)+deg_A(p)=2`、|R|=a,|A|=a+r のCP-SAT
  0/1 feasibilityを固定aで解いた（workerのs0と同モデル; root独立実行）。
  ```
    center              r   INFEASIBLE範囲  Hamming上限  UNKNOWN下限
    H_B ov2             2   a=1..39         edits≤80     a=40 edits82
    H_A ov4             4   (未実行)         —            —
    Y0-type ov3         3   a=1..36         edits≤75     a=37 edits77
    H_B ov5 (round5)    5   a=1..35         edits≤75     a=36 edits77
  ```
  最大の明示的排除は重なり2証人中心で **Hamming≤80の全近傍に素2-coverなし**。
  距離は偶数なので次は≥82。ov0,1が見つかっていないので、これが現時点で最良の
  局所下限。各判定は1–6秒程度、INFEASIBLEはCP-SATの完全判定。DRAT/LRATは無し。

  **(4) 重なり0非cover残差S0のexact repairで距離≥82**
  `near_disjoint_I408.json`は100直線全てY0外、loads{1:8,2:384,3:8}、I408、
  二乗load偏差16。有効2-coverではない。S0からremovals t・S0∪Y0外へのadditions t
  でloads2にするモデル（Hamming=2t）。不足8点は全てY0直線103上、過剰8点は
  全てY0直線117上で、各追加直線は不足点を高々1つしか覆えないため初等的にt≥8。
  - CP-SAT: **t=8..40全INFEASIBLE**、t=8..20は0.13–0.25秒、t21..37は0.20–2.56秒、
    t38/39/40は9.91/5.15/6.67秒。t=41..80は各約4秒でUNKNOWN。→ **t≥41、距離≥82**。
  - 独立HiGHS: t=8,20,35,36,37 INFEASIBLE、t=38..40は8秒TIMEOUTで矛盾なし。
  - よって残差S0からHamming82未満に素2-coverは存在しない（局所有界）。
    S0はcoverでないが、近傍に素な有効解がない強い孤立残差である。

  **(5) 未決** 上記は特定の明示的中心についての厳密な有界結果。大域的に素2-coverが
  無いことは示さない。round6では新しい非対称2-coverも新m4 coverも見つからず、
  重なり2の既知移送証人が最接近。残差S0 to成功解間の距離は≥82で、t≥41の改良や
  別basinの非対称cover、m4対称性破りは今後の課題。
---

## 要約

round6の重み付き罰則tabuはY0重なり**2**の明示2-coverをH_B型とY0型で発見した。
これは既知pseudo不変族のSp移送と同定され（反復832、37,716で1428 maskに一致）、
新しい非対称軌道ではない。重なり3/4の証人も同様に既知族移送。
しかしこれらの近傍をCP-SATで厳密に調べると、**重なり2証人からHamming≤80編集の
どこにもY0と素な2-coverは存在しない**。重なり3/5証人は≤75編集で不可能、重なり0の
非cover残差I408からは**距離≥82**（t=8..40全INFEASIBLE、t≥41 UNKNOWN）で、いずれも
同じ距離82の局所壁を示す。大域非存在や固定Y0拡張の解決ではない。

詳細は [new2covers README](../experiments/w37-new2covers-round6-20261226/README.md)、
[repair script](../experiments/w37-orbit-local2cover-20261226/repair_distance_bound.py)、
[AI S0 repair記録](../experiments/w37-ai-scouting-round6-20261226/ANSWER_SUMMARY.md)。
