# w37-orbit-local2cover-20261226

Round5: ローカル探索が再発見した2-coverを対称群の移送で調べた実験。
**重要な帰結: 新候補は既知の疑似対合不変2-cover族のsymplectic移送であり、
新軌道・非対称2-coverではない。** ただし移送でY0との重なりが最小観測5まで下がる。

## 出発点と検証

`w37-local-2covers-round5-20261226` のC tabu探索が最初に見つけた2-cover
`probe_tabu_0_candidate`（100直線・loads{2:400}、Y0重なり17）をHとする。
Hは固定g=B_pseudo不変ではない（g(H)∩H=29）が、グラフprofile
`{0:2296,1:1744,2:476,3:32,4:2}` は既知1428個のうち428個と同じ型。

rootは追跡 `pseudo_full_240.log` の1428解を `quotient.model_for(B_pseudo,m=2)` で
復元し、3 profileを得た: H_B型428個、H_A型586個、Y0型414個。
さらにHとILS候補`probe_ils_0_best`のランダムSp(4,7)移送を走査し、それぞれ
反復77,312・18,796で**ログの既知1428 maskに完全一致**した
（`output/Htabu0_in_pseudo_orbit.json`, `output/Hils0_in_pseudo_orbit.json`）。
よってこれらは既知疑似不変coverの symplectic transport であり、安定化群は
固定B_pseudoの共役（位数2元）を含む。K3293により、この移送軌道のどのcoverも
Y0と素にはなれない（素なら安定化群自明でなければならないため）。

## Symplectic orbit sampling

任意のsymplectic transvection `T_v,t(x)=x+t<x,v>v` を2400個用意（全て
`M^T J M=J` assert）。Hにランダムな積を12回作用させる。各結果は自動的に
2-cover（100直線・loads{2:400}）であり、グラフprofileはH_Bのまま。
目的は固定Y0との交差直線数最小化。**確率的探索で軌道の全数ではない。**

| run | samples | walk | 最小重なり | 観測したY0重なり5,6,7,8,9,10の個数 |
|---|---:|---:|---:|---|
| seed12345 (initial) | 20,000 | 12 | 8 | 0,0,0,3,13,27 |
| seed20261226 | 250,000 | 12 | **5** | 5,1,18,40,94,235 |
| seed7 | 600,000 | 12 | **5** | 5,12,42,109,279,610 |
| seed8 | 600,000 | 12 | **5** | 3,10,28,98,288,632 |
| seed9 | 600,000 | 12 | **5** | 4,16,30,99,277,611 |
| seed10 | 600,000 | 12 | **5** | 2,7,29,99,246,611 |
| 合計 | 2,650,000 | | **5** | 19,46,147,445,1184,2699 |

- 重なり5の明示証人19件を観測、重なり4以下は0件（stochastic、非存在証明なし）。
  分布の裾は5→4で約1/3の減少に対し観測0なので、この移送軌道の最小値が5である
  可能性が高いが、証明していない。
- `output/best_orbit_candidate.json`（主250k run）は重なり5の有効2-cover。
  root独立検証: 100相異なる等方直線、loads{2:400}、Y0重なり5、
  seed1重なり32、seed2重なり25、H_B profile。SHA256は下記ログ参照。
- seed7–10のbestもそれぞれ重なり5（s7,s8,s9,s10 files）。合計反復2.65M。
- 追加のadaptive hill-climb150秒（seed555、低重なりhitをrestartに使用）は
  最小5のまま改善せず。`output/orbit_hill.json.gz` と `orbit_hill.log`。
- raw hit listsは `output/orbit_hits*.json.gz`、各run summaryは `orbit_random*.json`、
  生stdoutは `orbit_random*.log`。再現は `orbit_search.py`。

## 意義

1. **新規2-coverは初めて見つかったが、既知族の移送だった。** ローカル探索の
   14個（workerの別実験）は全てH_A/H_B型で、rootは最初の2個を既知1428への
   Sp移送として明示一致させた。よって「非対称2-cover」「新Aut軌道」は主張しない。
2. それでも **明示的なY0重なり5の2-cover** は新しい記録: 固定B疑似族の最小9を
   移送で5まで改善した。Y0自身の移送軌道が最小2（K3290）と別に、既知対称族の
   移送で5を観測した明示証人である。
   ただし対称安定化群を持つため、この軌道から素なZは原理的に出ない（K3293）。
3. 固定Y0拡張の探索には、このような既知対称軌道ではなく**自明安定化群の真に
   新しい2-cover**が必要という境界を厳密化した。次はH_A/H_B以外のprofileを
   持つcoverを局所探索で狙うか、非対称m4の分割から得るしかない。

## 限界

- 2.65M samplesはGSp全軌道のごく一部。min=5は観測最小で、非存在ではなく
  ヒルクライム改善なしも確率的手法。
- H_A候補のnontrivial graph automorphismをworkerのCP-SATが発見、H_Bは
  CP-SAT30秒UNKNOWN。少なくともHtabu0,Hils0は既知族への移送一致で非新軌道。
- 重なり5のcoverは対称なのでK3293により素ではあり得ない。非対称一般の
  非存在・存在は本実験で何も決まらない。

## Round6追記: 重なり2移送証人とexact repair距離境界

別実験 `w37-new2covers-round6-20261226` の random-start weighted penalty tabuが
Y0重なり2の有効2-coverを発見した。rootが独立検証し、Sp移送の既知1428 mask一致を
確認:

- H_B型 ov2: `output/round6_HB_ov2_in_pseudo_orbit.json`（反復832）
- Y0-type ov2: `output/round6_Y0type_ov2_in_pseudo_orbit.json`（反復37,716）
- Y0-type ov3、H_A ov4も一致（反復86,132、24,100）。

よって観測最小重なりは5から2へ下がったが、証人は全て既知pseudo族の移送で
共役位数2安定化群を持つ。K3293によりこの種のcoverはY0と素になれない。

`repair_distance_bound.py` は重なりrの有効2-cover Hから素なZへのHamming距離
`r+2a`を固定a CP-SATで判定する。出力:

- `repair_overlap2_distance_bound.json`: H_B ov2中心でa=1..39 INFEASIBLE
  → **Hamming≤80の近傍に素2-coverなし**、次点82（a40）はUNKNOWN。
- `repair_overlap3_distance_bound.json`: Y0-type ov3中心でa=1..36 INFEASIBLE（≤75）。
- `repair_overlap5_distance_bound.json`: round5 H_B ov5中心でa=1..35 INFEASIBLE（≤75）。
- 残差S0（重なり0非cover I408）は `w37-ai-scouting-round6-20261226` の
  exact repairでt=8..40全INFEASIBLE → **距離≥82**。詳細はK3350。

これらは各中心の局所有界。大域的な素2-cover非存在や固定Y0拡張の非解決。
