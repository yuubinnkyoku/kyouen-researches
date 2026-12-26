# log: シード付きCP-SATで初のa=24既約トレード、一般下界a≥14・分離可能型a≥15、二色探索負、B疑似2-cover≥8894 — 2026-12-26 round7

開始時 main 8a917ad170 クリーン同期。他レーンはK3317–K3354等を高速出版していたため、
本laneの新規Kは衝突回避で **K3390**（a24トレード・下界）と **K3391**（二色探索負）。
同一命題census拡張のK3294とa25既約トレードK3315を更新。K3350–52は不変。
teammate全員commitせずrootが独立検証・統合・出版。scratch削除前提のcurate。

## 1. 主成果: 明示a=24既約トレードと下界（K3390, root + small-trades）

### 発見
- 任意の非零incidence trade t=1_A−1_Rは正辺Aに直線を持つ。Aut(W(3,7))は直線上
  推移的なので正辺の1本をline0へ移送しp0=1,n0=0に正規化できる。400×2 binaries,
  p+n≤1,各点Σ(p−n)=0、目的Σ(p+n)=2aをCP-SAT最小化（root `min_trade_cpsat.py`）。
- シードなし180.66秒: FEASIBLE a=28（目的56）、双対下界24.0。後で重要な反例。
- round5 a25トレードをランダムSp移送でline0∈正辺に正規化したhintで300.84秒:
  目的50→**48**へ改善し **a=24の明示トレードを発見**、下界25.0。
- a24 hintで601.71秒再実行: 同じa24を再確認、**best_bound27.0**。
  目的Σ(p+n)は整数かつ偶数（両辺同数）なので、任意の非零トレードで
  2a≥28 ⇒ **a≥14** のソルバ双対下界。a≤13を一般に除外。
  CP-SAT verdict/boundは独立DRAT証明書ではない。HiGHS独立は240秒primal/boundなし。

### a24の明示と独立検証
- A=[0,70,90,94,143,154,158,167,169,182,191,231,240,267,287,290,307,312,343,351,
  371,373,382,390]、R=[7,13,20,27,34,40,48,50,69,87,150,160,162,172,177,226,269,
  281,305,314,354,369,372,380]。各24本・disjoint。
- 点別incidence完全一致 `{0:208,1:192}`。両辺24直線は互いに素な部分spreadで、
  同じ192点を丁度1回覆う。A-R共通被覆点を辺とする二部グラフは24+24頂点・
  8正則・192辺（単純）・連結成分[24,24]のみ ⇒ **a=24はインデコンポーザブル**。
- `verify_a24_trade.py` exit0、`output/a24_verification.json`・`.log`。
  worker small-tradesも独立検証 `verify_root_trades.json`。
- a25はround5初の明示既約例として有効だが、明示最小は25→24に更新。

### 下界の厳密な切り分け（誤証明を2回棄却）
- 当初「任意のtradeは両辺部分spread」は誤り。rootのa28実例が
  incidence `{0:192,1:192,2:16}` を持ち、k_p=2が存在。a28を明示反例として保存。
- 一般には k_p∈{0,1,2,3,4}、Σk_p=8a。A-R交差二部グラフの辺数E=Σk_p²。
  deg(l)=Σ_{p∈l}k_pは8以上だがaまで取り得て、8以下とは限らない。
  よってE≤8aは一般に不成立。一般の下界はCP-SAT a≥14のみ主張。
- **条件付き定理（分離可能型 k_p∈{0,1}）**: 両辺が同じsupportの部分spreadなら
  A-R二部グラフはa+a頂点8正則。各R直線の8本のA隣接直線はpairwise skewで
  Rを共通transversalに持つ。全6,722,800 skew tripleを列挙すると共通等方
  transversal数は`{0:2881200,2:3841600}`、存在すれば常に2本。skew pairは8本
  （68,600対）。二重数え上げ `a·C(8,3)=56a ≤ 2·C(a,3)` ⇒ `(a−1)(a−2)≥168`
  ⇒ **a≥15**（a14:156<168,a15:182≥168）。a24/a25はこの型で条件を満たす。
  一般a14はこの定理の対象外、a15..23分離可能型は未決。
- **a=8は一般にも不可能**（条件定理でなく全trade）: a=8なら各A直線は8点で
  k_p≥1だから 8≤deg(l)≤a=8。全A直線deg8かつ各点k_p=1で両辺部分spread、
  二部グラフはK8,8。各R直線が任意skew tripleの共通transversalとなり8本必要だが
  幾何の最大2本に矛盾。a1..7は自明/K3296。
- 以上まとめ: 一般にa≤13除外（a8は幾何、他はCP-SAT下界とK3296）、明示a24、
  一般未決a14..23。分離可能型は厳密にa15..23が未決でa24最小候補。

### 適用・catalog
- 既知14,162 m4 cover（相補込み）の全pair約1.004億の交差をrootが計算。
  最大はp5-p5=175（次にp3_01-p3_01=172）。175超は0で、catalog差からa<25なし。
- a24を片側包含し他側回避する既知coverは向き両方で0。catalog外の新kernel trade。
- a24片側強制m4探索（両向き各180秒16workers）はUNKNOWN、新coverなし。
  よってa24は新しいトレードだが、新しい/非対称m4 coverやsplittable coverは未生成。
- worker small-tradesのCP-SAT: general a8 smoke8秒UNKNOWN、general a23 hint a24
  120秒UNKNOWN。`mode=min`が非零制約なく空a0を返した誤結果はINVALID隔離・不使用。
  triples列挙、verify_claims exit0。`w37-small-trades-round7-20261226` 47.6KB。

## 2. 二色同時探索・直接CP-SATは候補0（K3391, two-color）

- 直接CP-SAT800 binaries x,y、各点各色sum2、各直線x+y≤1、sum x=sum y=100、
  x0=1。x0=1は色swapでなくSp直線上推移性（transvection orbit400計算）で
  存在保存。12workers300.239秒 **UNKNOWN**、conflicts921,543・branches3,407,351・
  propagations103,727,820、候補なし。x0なしモデルや長時間は未実行。
- 独自C二色エネルギー E=Σ[(LX−2)^2+(LY−2)^2]、色0/X/Y、増分をfull rebuild照合。
  E=0 iff 素な有効2-cover対。既知75 unique covers（H_A49,H_B15,Y0type11）の
  全2775対、最小重なり2・3以下6対全てY0絡み・素な対0。
- 重なり2既知cover対overlayは初期E=16（sizes100/98,99/99）のnear-cover。
  balanced move全49,796非改善（minΔ+10）。greedy padding744 seeds最小E24。
  pilot12 runs×25秒bestE=24（10本）・28（2本）、最終E74..102へ漂いE0なし。
  メッセージ通り、初期E26/28→24改善9本。E16は有効解でない。
- 単一色固定tabu10既知anchor×25秒: I(Y)最小414→E28、0解。以前のI407/E14は
  自runで再現せず主張せず。候補なし・有界負。tracked86.7KB。

## 3. B疑似対合不変2-coverを少なくとも8894個へ拡張（K3294更新, sym2-census）

- old1428とbit一致の204変数系を再構築。root変数x0,x1,x2で8 cube分割。
  6 cube（001,010,011,100,101,110）全数exhausted、解数1808,2128,512,2128,512,192
  =7280（111の3 cubeは根でinfeasible）。残cube000は900秒timeoutで1614解・
  19,582,153 nodes。**union≥8894 distinct verified covers**（旧1428全包含、
  新7466）。既定C1200秒もtimeout4430解でこれに包含。
- 全8894 profiles: H_A3548,H_B2680,Y0type2666。新7466のみ H_A2962,H_B2252,
  Y0type2252。**4th profileなし**。最小Y0重なり全8894で5（cube000新cover1個）、
  cube minima000:5,001:8,010:8,011:11,100:8。旧1428 min9。
- round6の重なり2証人は固定B不変でなくSp移送と同定済みなので固定B min5と整合。
  1428は既知B不変族の全数でなく、少なくとも8894。cube000 timeoutで全数未決。
- A内部2類・D第4類: CP-SAT210秒2workers0解UNKNOWN、HiGHS70秒incumbentなし。
  非存在でない。C外部0不変。小数profileは known3のみ。
- tracked `w37-sym2-round7-20261226` 78KB（REPORT、compact union JSON、src）。
  K3294 title/evidence/artifact更新。round2 body先頭の余分な'+'記号と末尾の
  パッチ残骸もこの際cleanup。

## 4. AI round7

- Muse Ember#maxはattempt1 transport failure13秒後に再実行し108.656秒exit0、
  answer3919文字（526語）。DeepSeek V4.1 Flashはtransport failure2回、240秒timeout
  3回（うち2回はhidden reasoning32,001 token上限・output0）で最終回答なし。
  raw/meta/最終未完成reasoning由来session exportをtracked `w37-ai-scouting-round7-20261226`
  に保存。root要約READMEとworker詳細 `WORKER_AUDIT.md` を併存。
- Muse提案: cross-association Delsarte ILP against Y0、spread-pair Δ-switching、
  exhaustive DLX disjointY0、cyclic-orbit ILP seeds+repair。worker評価:
  Rank1 Delsarte不等式は内部分布x^T A_i x用で、Y0とZの交差分布y^T A_i zには
  そのまま使えず不成立（粗交差数も1600/8400と固定）。**棄却**。
  Rank2 Δ-switchingは全spread対交差1/8でK3352既知。AΔBに補完Tを加えるには
  |T|=2k必要、k16ならAと42本共有するspreadが生じ既知交差{1,8}に矛盾。**棄却**。
  Rank3 exhaustive DLXは理論上soundだが重い未実行のlong shot。Rank4 cyclic seed+
  repairは低優先・未実行。DeepSeek未完成のalgebraic leadはPlücker scalingで
  square characterがprojectively well-definedでなく不成立。新規実行価値ある
  モデル提案は今回得られず、実前進はroot/workerの計算から。

## 5. 未決

- 一般trades a14..23存在か。分離可能型a15..23存在か。a24が最小か未証明。
- a24/a25トレードを適用できるm4 coverは既知catalogになく、新cover生成には
  未到達。既知対称m4/2-coverの非対称性・素解問題はround6から不変。
- B疑似対合不変2-cover全数・A/D対称class、非対称新2-cover・fixedY0拡張は未決。
- 全artifact tracked存在、targeted validate0エラー0警告、scratch/cache削除後出版。
