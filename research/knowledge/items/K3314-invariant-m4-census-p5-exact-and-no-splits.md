---
id: K3314
title: "対称m=4直線coverの大規模国勢調査: p5_02不変族は完全網羅で872個・36 graph profiles（Singer型3類12個以外の860個が33非Singer profile）と確定。p5全872分割不能、p3_00 2683個・p3_01 10583個の部分列挙と補集合を含むclosed 27,426個の分割をHiGHS/CaDiCaL全否定、pair交差は相補対r=0のみ。B疑似closed10・C外部closed12も発見し全分割不能。zero-fixed疑似不変parentは追加の新profileで通常・反転分割不能。A内部2類・D第4類は不明"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- exact enumeration of 872 p5_02-invariant m=4 line covers of W(3,7)
- 36 skew common-neighbour profiles among 872 p5-invariant m4 covers
- no p5-invariant m4 cover splits into two 2-covers
- invariant m4 census p3_00 2683 and p3_01 10583 partial covers
- B-pseudo and C-outer invariant m4 covers found by long MILP
- no pair of tested symmetric m4 covers has constant pointwise intersection 1 2 or 3
- zero-fixed pseudo-involution m4 parent is a new graph profile
relations:
- type: depends_on
  target: K3310
  note: "K3310の初期4証人とヒストグラム法を継承。本項はp5_02証人idx449を含む完全族872個を全数化し、全872分割不能・36 profilesを確定。zero-fixed parentはK3310旧4個・p536類とも異なる追加profile"
- type: depends_on
  target: K3294
  note: "疑似対合不変2-cover 1428個以上とは別に、本項はpseudo含む各式のm4直線coverの対称族を調べる。B MILP closed10個とroot zero-fixed parentの通常分割は全否定"
- type: related
  target: K3293
  note: "K3293はY0と素なg不変2-coverは全14素数位数類で0。本項は任意の対称m4 container自体の分割不能性を多数の明示coverで強く支持するが、非対称m4全体の非分割性・非存在は主張しない"
- type: related
  target: K3311
  note: "K3311はY0を含む対称m4 containerが全14類で0。本項のp5 exact872・p3部分・B/C発見coverもY0と重なり非包含（p5 overlap範囲29..71等）。固定Y0拡張はなお非対称m4のみが残る"
- type: related
  target: K3313
  note: "K3313のFMX位数96群はQ点m4不変解0。本項のm4対称解はp5(位数5)・p3(位数3)・素数位数2対合など別の部分群に由来し、より大きい群全体の不変解とは矛盾しない"
- type: related
  target: K3292
  note: "K3292は既知overlap2 seed近傍≤40編集のdisjoint2-cover非存在。本項は新しい対称m4 containerやその対の交差から2-coverが出ないことを大域的候補集合について示すが、固定Y0のm4拡張の非存在は示さない"
artifacts:
- path: research/experiments/w37-invariant-m4-census-20261226/README.md
  role: source
  note: "全セルのexact/partial/time-limited区分、p5 exact872のC/CP-SAT/MILP、36 profiles、分割・対交差、B/C/A/D結果、限界"
- path: research/experiments/w37-invariant-m4-census-20261226/output/census_summary.json
  role: certificate
  note: "全セル集計。p5 872 fully verified/436 pairs/36 classes; p3_00 2683 C partial; p3_01 10583 C partial; B closed10; C_outer closed12; all splits0; global pairs376,079,025。候補・witnessなし"
- path: research/experiments/w37-invariant-m4-census-20261226/split_all.py
  role: solver
  note: "closed cover集合の全分割検査。HiGHS 0/1 200vars400eq sum2とCaDiCaL direct exactly-2-of-4 CNFを各候補で実行"
- path: research/experiments/w37-invariant-m4-census-20261226/milp_enumerate.py
  role: solver
  note: "B疑似/C外部/A内部/DのHiGHS no-good-cut列挙、600s time budget。B/Cは部分発見、A/Dは0発見time out"
- path: research/experiments/w37-invariant-m4-census-20261226/cpsat_enumerate.py
  role: verifier
  note: "p5_02の独立OR-Tools CP-SAT全解列挙。OPTIMALで872 mask、C列挙と同一集合"
- path: research/experiments/w37-invariant-m4-census-20261226/output/p5_02_c_analysis.json.gz
  role: certificate
  note: "p5完全872の各直線集合mask/SHA/loads検証/profile class/補集合idx/overlapY0等。C解とCP-SAT mask同一性の照合、36 hist/spectrum classes"
- path: research/experiments/w37-invariant-m4-census-20261226/output/B_pseudo_milp_enum.json.gz
  role: certificate
  note: "B疑似MILP、5 unique covers（tracked含む）発見、exhaustion false/time budget。補集合を加えclosed10。各解exact equations/load/invariance検証済み"
- path: research/experiments/w37-invariant-m4-census-20261226/output/C_outer_milp_enum.json.gz
  role: certificate
  note: "C外部MILP、9 unique covers発見、exhaustion false。補集合を加えclosed12・8 profiles。全分割不能"
- path: research/experiments/w37-zero-fixed-involution-20261226/README.md
  role: source
  note: "疑似対合で固定直線0の不変m4 parent Cを独立発見。C graph profile新規、C,D通常分割不能、tau-swapped半分UNSAT。A内部2類根矛盾、D infeasible、C外部limit"
- path: research/experiments/w37-zero-fixed-involution-20261226/output/verification.json
  role: certificate
  note: "zero-fixed parent C,Dのloads4/200直線、固定直線8本非選択、g不変、グラフヒストグラム、分割不能、100変数反転CNF UNSATの独立検証"
scope: "W(3,7)直線側m=4 cover（200等方直線・各点4本）。p5_02不変族は完全全数。p3_00/p3_01は12分打切の部分列挙、B疑似/C外部は600秒MILP発見部分、A内部2代表・D第4類は各600秒で0発見timeoutのため存在・非存在不明。非対称m4、固定Y0拡張、全Aut軌道分類、反転で入れ替わらない一般分割の全候補分類は対象外。"
evidence: |
  **(1) p5_02不変m4は完全に872個（K3310 idx449を含む）**
  - 軌道商C列挙が1.20sで exhaustive: 872 0/1解、ノード92,191、872個の
    相異なる200直線集合、436補集合対。独立OR-Tools CP-SAT全解列挙もOPTIMALで
    872 mask、C列挙と完全同一集合。全872を200相異なる等方直線・loads{4:400}・
    保存行列による直接g不変で独立検証。
  - 全872のskew common-neighborヒストグラムは **36類**、粗スペクトルも36類で1:1。
    クラスサイズ多重度は `3×4, 23×20, 10×40 = 872`。サイズ4の3類（12個）は
    Singer3型histogramに一致するが、保存known48 line setとは872個どれも一致しない。
    残り860個は33の非Singerヒストグラム類。厳密整数ヒストグラムは射影コーションの
    不変量なので、少なくとも **33の新射影軌道** がp5不変族だけで確定。
    p5 overlapY0は29..71の全整数値（43値）を取る。K3310のp5証人はidx449。
  - 補集合対436は列挙内で閉じる。全872 C（従ってC,D全件）を分割検査:
    HiGHS 200変数・400等式Σ=2が872/872 infeasible、CaDiCaL195 direct
    exactly-2-of-4 CNF（4000節）が872/872 UNSAT。witness0・timeout0。
    **p5_02不変m4 coverは1個も2-coverに分割されない。**
  - p5内全379,756 unordered pairsの点別交差loadを走査: 379,320非定数、
    定数は436相補対のr=0のみ。r=1,2,3は0。2つのm4 coverの交差が定数rなら
    union荷重8−r、差4−r等も定数になるが、r=1,2,3が無いのでp5内の集合和・差・
    対称差から新しい定数m2等は生じない。

  **(2) p3_00/p3_01は部分列挙、closed集合の分割は全否定**
  ```
    cell     valid C found  status              profiles(C)  closed covers 分割(HiGHS/CaDiCaL)
    p3_00       2683       partial,cut ~12min       12           5366      5366 infeasible/UNSAT
    p3_01      10583       partial,cut ~12min      317          21166     21166 infeasible/UNSAT
  ```
  C列挙は手動12分打切でログにexhaustedなし。killで途切れた最終行を除く有効解数。
  C単独では補集合未列挙なので、明示的に補集合を加えたclosed集合で全分割を検査。
  どちらもwitness0・不一致0。profileは全件Singer型に一致せず新規。数は下界であり
  全数ではない。C/D点数検証・直接g不変・グラフ2400辺/1600三角形は全件PASS。
  p3_00 closed5,366の全14,394,295対、p3_01 closed21,166の全223,989,195対の
  点別交差も走査: 定数は各2,683/10,583相補対のr=0のみ、r=1,2,3は0。

  **(3) B疑似・C外部の長MILP発見とA内部・Dの不明**
  600秒time budgetのHiGHS no-good-cut列挙（exhaustionではない）:
  ```
    cell         発見unique C  補集合込みclosed   hist profiles  Y0重なり範囲   分割
    B_pseudo         5              10                10          33..67      closed10全不能
    C_outer          9              12                 8          38..62      closed12全不能
    A_inner_diag_a   0              -                  -             -         unknown(timeout)
    A_inner_diag_b   0              -                  -             -         unknown(timeout)
    D_class4         0              -                  -             -         unknown(timeout)
  ```
  B疑似の5個はtracked K3310 witness(idx0, overlap58) + 新4個（overlap33,41,52,53）。
  C外部の9個は全て保存knownに無い新発見。closed10/12個はHiGHS・CaDiCaL双方で
  全件infeasible/UNSAT、witness0。A/DはC12分・MILP600秒とも0発見だがtimeoutであり
  非存在の証明ではない。K3310のp3_00/p3_01証人は今回の部分集合・補集合には未到達だが
  既にK3310で独立検証済み。

  **(4) 検査した全closed対称m4 27,426個の大域対交差**
  上記closed sourcesの相異なるm4 coversは合計27,426個（p5 872 + p3_00-closed5366 +
  p3_01-closed21166 + B-closed10 + C-closed12、重複0）。全376,079,025 unordered pairs:
  376,065,312非定数、13,713定数交差。定数は全て相補対r=0で、r=1/2/3は0。
  従ってこの27,426個のclosed集合を出発点とする2つのm4 coverのintersection・union・
  差・対称差・補集合交差から、定数荷重1,2,3の新coverは得られない。
  これは検査した候補集合に対する厳密走査で、全対称/非対称m4にわたる定理ではない。

  **(5) zero-fixed疑似不変parentは追加の新profile（K3310 (5)・zero-fixed README）**
  対合の反転で入れ替わる2-cover対H⊔g(H)を探すMuse round4提案のPhase0で、
  固定直線を除外したg不変m4を解いた。正しい強制0処理で:
  - B疑似: 固定直線8本を全て避ける有効m4 Cが存在（行列位数4,射影位数2）。
    200直線・loads{4:400}・g不変・固定直線選択0。Y0重なり59、D重なり41。
  - Cのskew histogram `{0:332,1:2034,2:4493,3:5256,4:3636,5:1442,6:291,7:16}`は
    K3310旧4個・p5 36 profilesのどれとも異なる。D `{301,1992,4651,5282,3489,1428,335,22}`も
    p5 36類と一致しない。B MILP closed10のoverlap59個(idx7)ともprofileが異なり、
    **MILP発見5個とは別の追加B疑似不変m4**（少なくともC,D）。
  - C,D各々の通常分割はHiGHS infeasible+CaDiCaL UNSAT。反転半分C=H⊔g(H)を聞く
    100変数（100個の2元軌道から1本選択）・4000節direct CNFもUNSAT。
    よってこのzero-fixed parentは完全非分割で、反転ペアHを与えない。
  - 他対合: A内部2代表は固定直線64本を0にすると点軌道荷重式が根矛盾→zero-fixed
    A不変m4なし。D第4類はHiGHS infeasible→zero-fixed D不変m4なし。
    C外部は120秒limitで不明。Bも見つけた1個以外のzero-fixed parent全数は未調査。
    従って反転ペア経路はA内部・Dで閉じ、B・C外部は未決。

  **限界** p5_02不変族のみ完全。p3_00/p3_01/B疑似/C外部は部分、A内部/Dは不明。
  全m4が対称とは主張しない。非対称m4・非対称2-cover、固定Y0がm4に拡張するかは
  依然未決。定数交差による新cover否定は明示27,426 closed集合の範囲。
---

## 要約

p5_02 に不変な直線側 m=4 cover は完全に **872個**（436補集合対）で、36個の
厳密な交差グラフプロファイルに分かれる。Singer型プロファイル12個を除く860個が
33の非Singerプロファイルをなし、少なくとも33の新射影軌道を確定する。
全872個は HiGHS・CaDiCaL の両方で分割不能（2-cover対を与えない）。
p3_00 の2,683個・p3_01の10,583個は部分列挙だが、補集合を含むclosed集合の全分割と
全対交差も否定された。B疑似・C外部では長MILPが新coverを発見し、closed10個・12個は
全分割不能。A内部2類・D第4類は不明。zero-fixed疑似不変parentはさらに別の新profileで、
C,Dとも通常分割不能、反転半分もUNSAT。検査したclosed合計27,426個の交差で定数は
相補対r=0のみ。固定Y0拡張・非対称m4の存在は未決のまま。

詳細は [census README](../experiments/w37-invariant-m4-census-20261226/README.md) と
[zero-fixed親 README](../experiments/w37-zero-fixed-involution-20261226/README.md)。
