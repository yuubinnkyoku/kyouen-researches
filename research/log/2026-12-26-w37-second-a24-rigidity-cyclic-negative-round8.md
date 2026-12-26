# log: 第二のa24トレード、支持U内の剛性、catalog差成分≥25、a24拡張/巡回群シードの有界負 — 2026-12-26 round8

開始時 main 7ba5af52e5。他レーンはK3317–K3345等を高速出版、本laneのround7 K3390/91は
originにあり。round8は**新規K3392**（a24拡張・cyclic seed負）と**K3390更新**
（第二a24・支持剛性・catalog差分解・a23探索）。新規K番号は既存最高3391に続く3392。
teammate全員commitせずrootが検証・curate。

## 1. 第二のa24と支持剛性（K3390(6), root + DeepSeek idea）

- root専用CP-SAT（部分spread型各点ΣP≤1、p0=1、a24 hint、8workers600.15秒）:
  FEASIBLE objective48、best_bound30.0。**第一とは別の第二a24**を得た。
  A=[0,77,83,94,100,117,122,153,199,234,246,269,280,282,288,300,305,313,346,352,
  374,379,389,399]、R=[3,14,15,25,35,40,43,56,72,84,97,118,124,232,272,275,281,
  294,306,312,351,378,382,387]。
  独立検証: 各24・部分spread・同じ192点各1回・incidence {0:208,1:192}・
  A-R二部グラフ24+24 8正則192辺単一連結成分[24,24] ⇒ 既約。
  lower bound30は偶数目的→2a≥30⇒部分spread型a≥15で既存定理と同じ。
- **DeepSeek round8 Rank1の提案を実行**: U=A∪Rは192点を各2回覆う。Uに完全に
  含まれる直線を全列挙し、24本でUを各点1回被覆するexact-coverをCP-SATで全数列挙。
  第一a24: 候補線48本（A∪Rのみ）、解はA,Rの2個だけ。
  第二a24: 候補線54本だが解はA,Rの2個だけ。
  **両a24とも支持Uを別の24直線partialspreadへ分解不能、第三分解・支持内の
  小トレードなし**。`a24_{first,second}_decompositions.json`。
- **Muse round8 Rank3提案を実行**: 14,162 coverの高交差≥170全2,900対を点共有
  二部グラフで成分分解。全成分サイズ 25:106,28:148,29:2332,30:314のみ。
  **24未満0**。高交差外も最大交差175で片側≥25。catalog差からa<24なし。
  既知最小差成分はa25（round5）で、第二a24は独立証人。

## 2. round8 探索の有界負（K3392）

### a24トレードのm4拡張
- catalog最大重なりR20/24,A21/24、完全包含0。最近接seedから最小編集:
  * A target p3_01 idx2024: missingA[267,290,343], badR[50,69,372]を入替→
    C0_A size200, loads{3:19,4:362,5:19}, E38。
  * R target p5 idx116: missingR[13,20,48,354], badA[191,373,390]→C0_R size201,
    loads{3:18,4:356,5:26}, E44。1本除く全候補E48でexact m4なし。
- root warm CP-SAT: seed hint/C0 hint各向き300秒16workers、全UNKNOWN incumbentなし。
- replacement a24-ext2のLNS CP-SAT: A orientationで欠損点に触れるselect69+allowed66の
  4/4 trial INFEASIBLE≤0.01s、select98+allowed85の3/3 INFEASIBLE0s。すなわち
  **欠損点に触れる線だけではrepair不能**、どの両立coverも欠損点を避ける線を変更必要。
  全352変数は45.04秒UNKNOWN incumbentなし。
- constrained tabu/SA: A SA3M bestE38、tabu seed11 bestE34 loads{3:17,4:366,5:17}、
  seed12 E36、R tabu seed21 E36、R SA4M bestE32 loads{3:16,4:368,5:16}。
  全出力200直線・target24/24包含・forbid0/24、E0なし。新m4/switch/splitなし。
- 成功sideの不存在は証明されず。UNKNOWN/timeboxは非存在でない。

### 巡回群H=<g>軌道シード+exact repair
- Sp(4,7) transvection2400からrandom product28 generators（小標本、全cyclic類でない）。
  6本はorbit長部分和でsize100不可、22本をHiGHS/scipy milp L1 defect最小化3秒/sample。
  11 optimal、11timeout。optimum defect `{14:1,52:1,100:1,140:8}`。
  excess-form追加再求解はorder21の4本をdefect126 optimal、order25の100再確認。
- **defect0のorbit union0、有効2cover0**。新profile/asymmetric/disjoint0。
- 最良idx11: order7、軌道 `{1:15,7:55}`70軌道、optimum defect14 primal=dual、
  loads{1:7,2:386,3:7}、size100、Y0重なり26、sha256 96c78448...。
  CP-SAT exact repair: tmax8(Hamming≤16)INFEASIBLE0.169s、
  tmax20(Hamming≤40)INFEASIBLE8.438s。**最良seedから40 toggles以内に有効2coverなし**。
  他のdefect52以上はrepair未実行。局所有界。
- tracked `w37-cyclic-round8-20261226` 113KB、`w37-a24-extension-round8-20261226`63KB。

### a23以下
- worker trade-below24: partial-spread fixed a23 8workers600.3秒UNKNOWN
  （967,755 conflicts,2,180,215 branches）、general a23同600.3秒UNKNOWN
  （11,222 conflicts,2,827,889 branches）、witnessなし。a15..22未実行。
  空min-mode trivial結果は隔離・不使用。tracked `w37-trade-below24-round8` 91KB。
- 一般a14..23・部分spread型a15..23は依然未決。a24が最小とは未証明。

## 3. AI round8

- 最初のai-round8 subagentは誤った`--model`等で失敗、`scratch/opencode-round8-ai`は
  入力のみ。既知`-m` CLIで再実行し**Muse・DeepSeek両方回答**:
  Muse60.16秒592語、DeepSeek plain180.78秒723語。tracked `w37-ai-scouting-round8-20261226`。
- Muse提案: 最近接cover warm（root/workerがUNKNOWN/有界負まで実行）、対2cover重なり
  最小化（未実行）、catalog差成分分解（**root実行→成分25以上のみ**）、構造証明（未）。
- DeepSeek提案: Uの第三partialspread分解（**root実行→両a24とも2解rigid**）、
  automorphic trade-switch sweep（未実行）、trade-anchored residual2cover（未実行）、
  F2 low-weight code search（未実行）。両者ともa24拡張はUNSAT未取得で死んでいないと明記。
- モデル案のうち実行した2つは具体的な新構造知見を生んだが、新coverは得ていない。

## 4. 未決

- a24トレードを適用できる新しいm4 coverなし（両向きforced探索は有界負）。
- a14..23トレード存在・a24最小性は未決。a24支持は内部rigid、catalog差も小トレードなし。
- 非対称2cover・素な2cover対・固定Y0拡張は未決。B不変族≥8894の3profile、two-color負、
  cyclic負は前回/本項。Q9.1も未決。
- 全artifact tracked存在、targeted validate後commit/push。scratch/cache削除。
