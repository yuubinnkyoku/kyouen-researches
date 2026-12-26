# log: 非対称m4 cover 164個の証明・切替カスケードで新m4 11,620個・新profile145類 — 2026-12-26 round10

開始時 main 201ac93a4d クリーン。fetch時originがK3395まで先行していたため本lane新規は
当初K3396/K3397としたが、統合時originで同番号が他laneに使用済みだったため
**K3399**（非対称m4 census）、**K3400**（第2世代switch＋trade差による新m4大量生成・
profiles）へ再採番。**K3393にcomplement-profile補正追記**。K3390–94等の既存主張は不変。
teammate/AIはcommitせずrootが独立検証・curate。

## 1. 主成果: 非対称exact m4 cover 164個の初証明（K3399）

- round9新m4 cover1,670個（835相補対）を全件、200頂点line-collinearity graphと
  colored bipartite incidence graph（200 line degree8 color0 +400 point degree4 color1）
  の両方でexhaustive individualization-refinement分類。custom enumerator全件完走、
  line vs bip位数 **1670/1670一致**、truncationなし。
- mask Aut位数: **|Aut|=1が164 masks=82相補対**、位数2が1340 masks=670対、
  位数4が166 masks=83対。全class内均一。trivial164は10 skew classes
  [14,15,24,25,28,29,44,45,48,51]（相補5対）、Y0重なり36..64、0/100なし。
- **独立検証**:
  - root NetworkX GraphMatcher full enumeration（early stopなし）:
    canonical row2 class44 hex `0xeab89ccd...` autos=1 identityのみ58.37秒。
    row100 class24 hex `0x1f6b0b5a...` autos=1 24.91秒。対照row1/row500 autos2。
    元row2近傍のclass mappingはskew profile補正でrow100 trueclass24。
  - worker自身のNetworkX full exhaustionも8/10 trivial classes
    （row2,17,180,100,28,34,122,183）でidentityのみ確認。row104(class48)・
    row189(class51)はcustom IR両graphのみでNetworkX未完了と明示。対照row15 order4。
  - **証明**: g∈Aut(W(3,7))がCを保つ→line graph自己同型。trivialなら200直線を
    個別固定、全400点はC中4直線の交点なので全点固定→g=id。Stab={1}。
    よって非対称m4 coverの初明示。位数2/4自己同型の幾何由来は別問題で非対称性に不要。
- K3393の「最初のhitは非自明autoで非対称未証明」を更新する別命題。
- tracked `w37-asymmetric-m4-census-round10-20261226` 3.1MB:
  README(root統合)・WORKER_README・REPORT、results/summary.json・全1670 TSV・
  164証人gz/hex・ir_scan_fixed・nx_row*.json、10 class witnesses JSON、root autログ。

## 2. 第2世代automorphic switchingで新m4 11,524個（K3400）

- worker switch-closureが既知27,480＋round9新1,670=**augmented29,150**を再構築。
  8 seeds20261227..20261234×100,000、walk16、両trade・両向き**800,000 samples**。
- **17,112 valid events**全件再検証bad0。augmented外15,360 events→
  **新distinct11,524 masks=5,762相補対**、augmented外・相補閉。
  rediscovery1,752 events（known872/544 masks、round9880/692 masks）。
  source known13,762 events/2,790 covers、round9新3,350 events/1,284 covers、
  round9→outside2,470 events（真の第2世代）。trade1 10,650、trade2 6,462、
  orientation各8,556。
- profile（全11,524個別計算）:147 classes=round9 profile一致76（9,960 masks）+
  known383 profile一致6（54 masks）+**NEW-ONLY65（1,510 masks=755 pairs）**。
  既知・round9に無い新profileが65類追加。既知profile一致54もcatalog外の新mask。
- **全11,524 direct CaDiCaL UNSAT、SAT0、46.15秒**。root独立seed28新1,894件も
  loads4全数・UNSAT、ovY027..73。全体Y0重なり27..73、47値、0/100なし。
- 新cover自体がsourceに3,350 events寄与し、round9→outside2,470 events。
- **重要補正**: skew-CN histogramは相補不変でない。round9 pair0もcanonical/complement
  でhist異なる。round9 REPORTのcomplements preserve表現は誤り。round10は全member
  個別profile化し、相補対は同status bucketだがclass id異なり得る。K3393数値影響なし。
- tracked `w37-switch-closure-round10-20261226` 4.7MB:
  REPORT/README/WORKER_README、全11,524 masks gz、5,762 pairs gz、profiles gz、
  17,112 events gz、profile/split summary/log、root独立seed28検算、profile/cover union。

## 3. round9新1670の差からtrade発掘→更に新m4 174個（K3400）

- worker newtradesが既知27480・新1670を再構築し全交差**47,285,215**（new-new
  1,393,615、new-known45,891,600）。最大交差176、s>176=0（a<24直接tradeなし）。
  s176 new-known1670（各新coverに既知source1つ）、new-new16。
- s≥150全6,264対、s140..149全34,492対を二部graph成分分解: 全対単一連結、
  s≥140計40,756対で最小成分24、24未満0、outside中間0。異なるtrade**2,955種**
  （size24..50、a24が729種、a28 10、a31 2等）。
- 2,955 tradesをcatalog29,150全coverへ適用:12,930 events→outside310 events→
  **新m4 162個=81相補対**。root独立全162 loads4・**162/162 CaDiCaL UNSAT**、
  ovY035..65 none100。worker profile53類: known一致22/12類、r9一致40/12類、
  UNSEEN100/**新29類**。triangle初期800は誤り、rootが正値1600（全concurrent）
  を確認しworker修正済み。
- 同tradeを162 frontierへclosure: wave1で**新12 covers**（6対）、wave2飽和0。
  rootがextra12も全件loads4・**12/12 UNSAT**・ovY044..56・8 profiles確認。
  base162+extra12=174 outside covers。
- 独立発見統合（root）:
  - gen2新11,524とtrade162は78重複、trade-only84、extra12はgen2/162と不交12。
    **round10新規和集合11,620**。各pool全UNSATなので新11,620全件分割不能。
    round9新1,670と合わせcatalog外新m4 **13,290個**を明示。
  - profile厳密和集合: 既知383＋r976＋gen2-only65＋trade追加2＋extra12追加2
    =**明示528類、既知383を除く新145類**。
- tracked `w37-newtrades-round10-20261226` 2.24MB: README/REPORT/final_summary、
  outside174 gz、new162 profiles/closure証人、root検証/addendum/profile/cover union。

## 4. AI round10・近分割探索

- AIは初回で両方回答: Muse42.57秒505語、DeepSeek plain92.68秒372語。
  提案はAut全数分類・pairwise differences・near-split defect・fixedY0 anchored。
  Aut全数分類→K3399、差分解→K3400の正結果に実際つながった。AIオッズ未校正。
  tracked `w37-ai-scouting-round10-20261226`。
- near-defect探索: exact minimum split defect証明できず。SA上界D32..96（241/835
  部分、D=32がidx35,128,190,229の4件、負荷{1:16,2:368,3:16}）、CP-SAT tight bound
  弱くtimeout、D0なしは既存UNSATと整合。CP-SAT repairが有効2cover1個見つけたが
  profile H_A・Y0重なり28・Sp移送が既知1428 maskに到達→既存pseudo orbit memberで
  新しくない。近分割上界は未証明なので主要Kにせず tracked
  `w37-near-split-round10-20261226`へ負の補助記録。新しい2coverなし。
- trade差のconstant-load交差検査も全候補0、新しい2coverなし。

## 5. 状態と次

- **非対称m4 cover164個の厳密存在証明**と、**m4 cover空間の爆発的拡大
  （catalog外新13,290、新profile145類）**がround10の成果。固定Y0・新2cover・
  a<24トレードは未解決のまま。
- round10新11620のstabilizer/Aut分類・非対称個体数、gen2からの更なるswitch、
  near-split D32候補からの修復、新cover交差/合成による新2coverが次の探索軸。
- tracked化・targeted validate後commit/push。scratch/cache削除。
