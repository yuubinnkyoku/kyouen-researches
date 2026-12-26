---
id: K3416
title: "E16 near-halfの全400直線repair: tabu searchが156候補中134から186個の新規明示2-coverを構成（NEW_ONLY77では67候補から97個）。全186がプロファイルH_A136/H_B30/Y0_type20で、Sp移送walkが186/186既知pseudo1428 maskに命中→全て既知orbitの移送、新orbit/非対称2coverなし。CP-SAT独立8証人（7固定1428直接、pilotはwalk命中）とroot独立4証人も全既知orbit。H0は全156で単一swap局所最小"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- E16 near-half repairs produce 186 verified 2-covers all in existing pseudo-involution orbits
- tabu search over all400 lines repairs near-halves where H0 is strict1-swap local minimum
- exact bounded CP-SAT repair from E16 finds only known H_A H_B Y0_type orbit members
- no new or asymmetric 2-cover from E16 repair basin
relations:
- type: depends_on
  target: K3408
  note: "gen2新集合は非対称m4 coverを1,646個含む。そのうちE16 new-half候補は77 (NEW_ONLY) あり、全400-line repairで新しい2-cover orbitを狙ったが得られた186個は既知3 profileのみで新2coverの非対称性には至らず"
- type: related
  target: K3294
  note: "既知B疑似不変2cover1428個を再構築し、repairで得た全186個がrandom Sp transvection walkでこのfamilyのmaskに到達。全件既存orbitの移送で、新しい2cover orbitではない"
- type: related
  target: K3399
  note: "Round9/10/11で非対称m4 cover1,962個を明示したが、E16 repairの出力2-coverは全件既知pseudo orbit (非自明involutionで固定される移送) に留まった。非対称2-coverは未取得"
- type: related
  target: K3350
  note: "K3350は既知pseudo2cover移送のlow-overlap周囲のrepair距離壁。本項は逆方向に、非対称m4 coverから得たnear-halfを既知2coversへ修復する多数の経路を示したが、やはり既知orbit basinに落ちることを確認"
- type: related
  target: K3390
  note: "E16 H0と任意2coverの差は一般化trade的repair。対象辺sizeは24固定でなく、a<24明示tradeは依然得られていない。E16修復のtは44..75等で既知固定1428への距離と一致する群がある"
artifacts:
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/README.md
  role: source
  note: "local search実験要約: E16 landscape、tabu、186 unique、profile/ orbit membership、限界"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/REPORT.md
  role: source
  note: "詳細報告:方法、エネルギー、全候補・restart、186証人、known1428 walk、negative controls"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/results_summary.json
  role: certificate
  note: "集計: H0 P32 D32全156検証、H0 strict1-swap local min全156、mass178+pilot8=186 unique、profile H_A136/H_B30/Y0_type20、186/186 Sp-walk hits"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/validated_covers.json
  role: certificate
  note: "186個の独立検証済み2cover証人。100直線loads2、profile/overlapY0/overlap H0/C、source cid/run"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/orbit_membership.json
  role: certificate
  note: "186各maskの既知1428直接所属0、random Sp walk命中186/186、min47/max827518 step/budget2,000,000"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/spwalk_all.tsv
  role: log
  note: "Sp walk membership全証人とcontrol12件の結果ログ"
- path: research/experiments/w37-repair-e16-localsearch-round12-20261226/repair_ls.c
  role: solver
  note: "full-neighbourhood tabu over all400 lines, O(1) swap delta, fixed|S|100, OpenMP16"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/REPORT.md
  role: source
  note: "CP-SAT bounded repair詳細: 156 H0検証、known1428距離min44、8 runs8 witnessed valid2covers、全既知orbit"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/results_summary.json
  role: certificate
  note: "8 valid witnesses: t70 pilot H_A walk63421; t46/46/46/46/59/44/48他7件はdirect known1428固定member。profile H_A/H_B/Y0_type、新orbit0"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/pilot.jsonl
  role: certificate
  note: "pilot gen2_404 t70 valid2cover H_A ovY030, walk hit iter63421"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/batchA_validhint.jsonl
  role: certificate
  note: "nearest known hint batchA4 witnesses t46、全て固定1428へ直接所属"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/batchB_validhint.jsonl
  role: certificate
  note: "batchB3 witnesses t44/48/59、全て固定1428へ直接所属"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/repair_cpsat.py
  role: solver
  note: "binary removals/additions relative H0 all400 point equations, minimize t, hints/nearest known"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/root/repair_idx404.json
  role: certificate
  note: "root独立CP-SAT idx404 t48 bound28 valid2cover Y0_type、Sp walk hit known1428 iter4034"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/root/repair_more.jsonl
  role: certificate
  note: "root独立CP-SAT3追加: gen2_675 t39 H_A/1347 t67 H_A/r9_128 t75 H_A、全valid。walk hits92654/25482/112549"
- path: research/experiments/w37-repair-e16-cpsat-round12-20261226/root/H675_in_known1428.json
  role: log
  note: "root witness675のSp移送既知1428一致証拠。同Hnew/H_gen2_1347/H_r9_128も保存"
scope: "Round11 SAが上界として得たE16 H0（P32,D32,loads1:16,2:368,3:16）を初期解としたrepair探索。186はtabu heuristicの観測出力で全解空間・最適tの証明ではない。全186/8/4 witnessesが既知orbitへ到達した事実は新2cover不存在の大域証明ではない。非対称2cover・新profile・固定Y0解は未取得。"
evidence: |
  **(1) E16 near-halfの検証と局所地形**
  Round11のSA上界データ `gen2_quick_low.json`/`r9_quick_low.json` から
  E=16候補: round9 10個、gen2 146個（NEW_ONLY77: class60=50,111=11,116=10,
  134=6; round9-profile-match69: class37）。全156でH0は対応するm4 cover Cの
  100直線部分集合、全400点loads `{1:16,2:368,3:16}`、P=Σ(load−2)²=32、
  D=Σ|load−2|=32、正の過剰は16点を検証。
  **H0は全156で単一swap局所最小**: 任意の1本除去+1本追加の最良ΔP=+8、
  288 tie、改善swapなし。greedy急降下はP32から動かない。

  **(2) tabu searchによる多数の有効2-cover**
  状態は全400直線から固定size100選択。energy P=Σ(load−2)²、I=(P+800)/2。
  full-neighborhood tabu（O(1) swap delta, tenure8/12/16/20, perturb0/8,
  stagnation cap,16 OpenMP threads）を全156候補に適用。
  ```
    pilot: 8 candidates ×2 restarts×25s → 8 hits
    mass1: 156 candidates ×2 restarts×20s → 312 tasks,178 hits,
           178 distinct valid2covers,131/156 candidates hit
    pilot∪mass1: 186 distinct valid2covers (overlap0),134/156 candidates hit
    gen2 NEW_ONLY77: 67/77 candidates hit,97 distinct valid2covers
  ```
  全186を独立検証: 100相異なる直線、400点loads全て2、line graph400辺8正則。
  profileは **H_A136・H_B30・Y0_type20**。overlapY0は13..40で0/100なし。
  C由来の直線は31..75本（平均約50）、外から追加25..69本、H0との一致12..41。
  多数の新規explicit maskだが、全件が既知3 profile。

  **(3) Orbit membership: 全186が既知pseudo-involution familyのSp移送**
  既知B_pseudo-invariant2cover1428（H_A586,H_B428,Y0_type414）をtracked
  pseudo_full_240.logから復元。186のうち固定1428に直接一致するものは0。
  しかし各maskにrandom symplectic transvection walk（budget2,000,000 step）を
  適用すると **186/186が既知1428 maskに命中**:
  min47 step、median68301、max827518、118個が≤100k。命中先も1428有効mask。
  負の対照12件（非cover）は0命中。よって全186は既知pseudo-involution familyの
  Sp移送であり、新profile・新orbitではない。移送元は非自明involution固定なので、
  移送後も共役な非自明stabilizerを持ち非対称2coverでもない。
  新しい2-cover orbitの証拠は得られず、既知orbitの新explicit実現186個の構成。

  **(4) 独立CP-SAT bounded repair（worker8＋root4）**
  全400直線でH0からの除去binary R⊂H0・追加binary A⊂outside、|R|=|A|=t、
  各点loadH0−inc(R)+inc(A)=2、t最小化。worker CP-SAT8 workers:
  E16全156検証、既知固定1428へのHamming(removal)距離はmin44がgen2_4598一意、
  次46が4件。pilot H0 hint gen2_404 t70 H_A（bound21）はwalkでiter63421に
  known1428命中。nearest-valid hintの7runsは最小t44(gen2_4598,Y0_type)、
  t46×4、t48、t59で、いずれも返ったcoverは固定1428のdirect member。
  すなわち近傍hintは既知memberをそのまま返す挙動。新profile0。
  root独立CP-SAT16 workers120-150sでも4証人:
  `gen2_404 t48 bound28`→Y0_type、Sp walk iter4034でknown1428命中。
  `gen2_675 t39`→H_A、walk92654。`gen2_1347 t67`→H_A、walk25482。
  `r9_128 t75`→H_A、walk112549。全件direct fixed1428外だが既知orbit移送。
  同一E16 H0から異なる既知profile（H_A/Y0_type/H_B等）の解に到達し得る。
  tの下界はsolver報告で独立証明でなく、t<44のrepair不出は探索範囲の有界観測。

  **(5) 解釈** E16 near-halfは局所的に深い偽盆地（strict1-swap local min）だが、
  大域swapで容易に有効2coverへ修復可能。ただし得られた全解的標本は既知
  pseudo-involution orbit家族に落ち、非対称2coverや新profileは未発見。
  非対称m4 coverの存在（K3408の1,962個）と、そこからnear-halfを修復して
  新しい非対称2coverを得ることは別段階であり、今回その出力は得られていない。
---

## 要約

検証済みE16 near-half全156（NEW_ONLY77含む）は全件strict1-swap局所最小だが、
全400直線tabu repairで134候補から**186個の新規explicit有効2-cover**を構成した。
profilesはH_A136・H_B30・Y0_type20のみ。186/186がSp移送walkで既知固定1428
pseudo-involution maskに命中し、既知orbitの移送と判明。独立CP-SAT8証人と
root4証人も全て既知orbit（7直接+walk）。新profile・新orbit・非対称2coverは
今回得られていない。t最小性や非存在は未証明の有界観測。
詳細は [local repair README](../experiments/w37-repair-e16-localsearch-round12-20261226/README.md) と
[CP-SAT repair REPORT](../experiments/w37-repair-e16-cpsat-round12-20261226/REPORT.md)。
