# root独立検証・追加結果（newtrades-round10）

workerのREADME/REPORT/final_summaryに加え、rootが独立に検証・補完した結果。

## 162 base新m4 covers
- new162_profiles.jsonのmaskを独立再構成: 162 distinct、全件200直線loads{4:400}。
- **CaDiCaL195 direct exactly2of4全162件: 162/162 UNSAT、split0**（9.3秒）。
  `split_summary_new162.json`。
- overlapY0独立: 35..65、overlap100=0。workerのprofile内訳:
  known-profile22 covers/12 classes、round9-profile40 covers/12 classes、
  UNSEEN100 covers/**29 distinct profiles**（known383∪round9 76に無い）。
- workerのtriangle集計初期値800は誤り。rootが厳密再計算: line-collinearity
  graphは2400辺24正則、pairwise-intersecting clique triangles **1600**、全1600が
  400点上のconcurrent triple（各点C(4,3)=4）、nonconcurrent triangle0。
  workerはfinalで`triangles=1600`に修正済み。

## closure extra12
- workerはextra12を「未profile/未分割」としていたがrootが独立検証:
  - `extra12_split_profiles.json`: 12 distinct masks全件loads4、**CaDiCaL12/12 UNSAT**、
    ovY0={44,46,48,48,49,49,51,51,52,52,54,56}。8 distinct skew profiles。
- profile和集合（既知383、round9 76、gen2全147、newtrades162全53、extra12全8を
  厳密ヒストグラム照合、`profile_union.json`）:
  - newtrades162は既知12+r9 12+gen2 41に加え**gen2にも無い新規2クラス**。
  - extra12は既知4+r9 2+gen2 2、残り**新規2クラス**（newtrades162にも不在）。
  - 明示profile合計528、既知383を除く新profile **145**。
- cover和集合 `cover_union.json`:
  - gen2 11,524、trade162のうち78はgen2と重複・84はgen2外、extra12はgen20/1620で
    全12新規。gen2∪trade系の新cover **11,620**。
  - gen2全11,524 UNSAT（worker split_gen2_result）、trade162 UNSAT（root）、
    extra12 UNSAT（root）→新11,620全件分割不能。
- したがってround9新1670＋round10新11,620 = **catalog外新m4 13,290個**を明示。
  gen2はrandom下界、profile等号は同型を意味しない。
