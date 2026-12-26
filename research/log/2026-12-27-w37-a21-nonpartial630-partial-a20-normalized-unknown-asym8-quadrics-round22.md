# log: a21 nonpartial compact630/630 INFEASIBLE→conditional nonpartial下界a≥22、partial a20は強WLOG正規化でもUNKNOWN、CEGAR8既知orbit・quadrics242450 forms候補0 — 2026-12-27 round22

開始時 main ea0044b7a5。round22新規 **K3478**（a21 nonpartial compact
126 patterns×5 reps=630/630 INFEASIBLE・audit/regression/protocol合格→
conditional nonpartial下界a≥22）、**K3479**（対称二次形式242,450 formsの
tangency-type slice走査、単一型ちょうど100直線の候補0）。既存 **K3390**
canonical下界をround22更新、**K3476** partial a20強正規化/UNKNOWN追記、
**K3458** round22 CEGAR8モデル既知orbit追記。teammate/AIはcommitせず
rootが検証・curate。

## 1. K3478: a21 nonpartial compact630/630 INFEASIBLE

- tracked round21 generalized scriptsをa21へ。a≤23 k≤2、H8 normalization同じ。
  固定4直線Gamma次数positive、各≤a−15=6、隣接和≤a−14=7、
  S∈[4,a−12]=[4,9]。Pc `a0=r0−1,a1=r1d−1,r1=6+s1,r2=6+s2,none=a−12−S`、
  Nc `a0=6+r0,a1=6+r1d,r1=s1−1,r2=s2−1,none=a−12−S`、OTHER19。
- **126 patterns** Sdist4:1,5:4,6:10,7:20,8:35,9:56 ×reps{23,24,26,27,46}
  =**630 cases**。S=9 none=0境界56 patternsを両side許容。
- Fresh audit PASS: brute=derived126、maxentry6/maxpair7、1260 class-count
  checks、630/630 geometry universes（nP/nN98..392,shared49..392,vars603..1184,
  cons3731..24743）。tracked round21 a21 auditとfield一致。
  a18/a19回帰75/75・175/175 exact、common sha256一致。smoke正常。
- OR-Tools CP-SAT9.15.6755 tag c120_w1_p16、16並列×w1、internal120秒、
  seed2026122620、n2≤18 tracked bound（固定せず）。
  **630/630 INFEASIBLE、FOUND/FEASIBLE/OPTIMAL/UNKNOWN/timeout/anomaly0**。
  summary_matches_raw true、errors[] extra_json[]、630/630 raw protocol一致。
  各rep126/126、各pattern全5 reps負。
  - driver wall **1223.04秒（20.38分）**、boxed elapsed1227.11秒（20.45分）、
    02:44:17→03:04:47正常return0・killなし・final grace0。
  - solve_s0.169–34.146 median2.683 sum3049.539
  - build_s0.222–15.634 median1.641 sum1209.319
  - worker wall_s0.395–41.546 median4.668 sum4264.942
  - driver process wall incl start/import7.00–80.43 median26.49
  - conflicts max1306 median2 sum84,189、branches max31,349 sum2,456,109
  - slowest D2311_26 solve34.146(wall40.270)、D1111_23 33.715、
    D2221_23 32.668、D2131_27 31.287、D1111_27 31.233秒。
- a20 nonpartial350負（round21）＋a21 nonpartial630負 ⇒ **a20/a21
  nonpartial不存在conditional computational、nonpartial下界a≥22 conditional**。
  但しpartial-spread a20/a21 n2=0はround9 UNKNOWNのままOPENなので
  **general all-trade computational lower boundはa≥20のまま**。
  Open partial a20,a21,a22,a23＋nonpartial a22,a23。a22/23未実行、
  direct full400 a21未実行、DRAT/独立SAT engineなし、厳密a≥15不変。
- tracked `w37-a21-trade-round22-20261227`1.53MB README/REPORT/scripts/
  output630 JSONs/audit/protocol/regression/boxed summary/logs。

## 2. K3476更新: partial-spread a20の強WLOG正規化とround22もUNKNOWN

- Worker partial-a20-satが明示symplectic transvection5本生成群Gをsympyで計算。
  |G|=138,297,600（Sp4(7)=276,595,200のindex2部分群）、line orbit400、
  ordered intersecting pair orbit22400=400×56。
  line0∩line1={point0}。Stab(line0)位数345,744。
  K1=Stab(line0,line1)位数6174、K1のcandidate line13 orbit49=7points×7lines
  全候補→任意partial tradeの2本目N交差lineをline13へ。
  K2=Stab(line0,line1,line13)位数126、K2のcandidate line19 orbit42=6×7全候補
  →3本目をline19へ。残りStab位数3。
  GQ argument: 未使用point p online0では、既fixed N-crossing linesと交わる
  唯一line0を除く7本全てがskew候補、別point候補同士もskewなのでorbit数が
  候補数全体に一致しtransitivity正当化。Triple orbit1,097,600=22400×49直接BFS一致。
- 従って任意partial tradeは **P0=line0,N1=1,N13=1,N19=1**、
  P1=P13=P19=N0=0、pencils points0,1,2の他line排除、line0各点のN交差
  exactly1、へWLOG正規化可能。
  Tracked a24 partial hintを1 transvectionで正規化し、CP-SAT normalized full
  model w8/60秒 **OPTIMAL26.83秒**（49,960 conflicts/173,645 branches,
  certificate_valid,common.verify ok,hist{0:208,1:192}）。
  独立PySAT/CaDiCaL CNF totalizer **SAT61.414秒**（15152 vars/363216 clauses,
  certificate_valid,verify ok）。両方正control受理、過拘束でない。
- a20 normalized:
  - CP-SAT full norm4 w10/420秒 seed2026122722: **UNKNOWN** wall420.384、
    conflicts0、branches4,554、propagations108,534、LP iterations149,897、
    1200vars/4469cons。
  - CP-SAT channel norm4 w6/150秒 seed2026122723: **UNKNOWN** wall150.111、
    conflicts513、branches582,169、2069cons。
  - PySAT/CaDiCaL intended330秒は03:02:23開始、timer interruptでstatus返らず
    ~03:09:12 process terminated・JSON/modelなし：ABORTEDで証拠にしない。
  - a19 norm4 control w6/80秒はUNKNOWN80.125（shared load、短いcontrolで負でない）。
- Worker partial-backtrackが独立signed-kernel support≤40も試行:
  M 400×400 incidence rank225/nullity175 mod primes確認、任意trade vector
  x=1_A−1_B∈{-1,0,1}^400 Mx=0 support2a。CP-SAT v1 P,N binary Σ≤40 w8/120秒
  UNKNOWN2016conf/21573br。v2 k_p inc P=N∈0..4,a≤20,implied inequalities
  w8/240秒 UNKNOWN2001conf/11541br。HiGHS cutoff≤40 w210秒 time-limit no primal。
  Fixed pure-CNF CaDiCaL reverse totalizers157,326 clauses/150秒未完了。
  **不正prototype**: 最初CNFはtotalizer outputsをreverse implicationsなしで
  exact thresholds扱いしover-estimation。support1のbogus SATを出したが
  pos={0},neg={} loads8 vs0で独立検証不一致、invalid rows/files削除・証拠不使用。
  Fixed encoding sat_signed_fixed.pyは未完了。Binary parity-only minweight
  CP-SATは既知a24支持48 FEASIBLE objective48 bound16のみ（上界、証明でない）、
  weight40 decision UNKNOWN。Backtracking本体は未実装（時間をsigned routeへ）。
  新rigorous boundなし・partial a20はOPENのまま。
- tracked `w37-partial-a20-norm-round22-20261227`0.12MB README/REPORT/scripts/
  symmetry JSON/controls/a20 run outputs（7.3MB control CNFは容量配慮で除外）、
  `w37-partial-backtrack-round22-20261227`0.04MB README/REPORT/results/有効
  scripts/status（bogus debug filesは追跡せず）。general a≥20不変。

## 3. K3458更新: round22 CEGAR multi-iteration8モデルも全件既知orbit

- worker asym-round22がGlucose42/CaDiCaL153/MapleSAT17 configs起動、
  最初14 armsがCPU過剰→rootが<=6へ調整依頼、最終6 cap。
- **8 distinct valid100-line2covers**、loads{2:400}、既知1428/10080 literal非member。
  Exact complete ir_aut_m2 line/bip両方:
  **Y0_type Aut16が5モデル、H_A Aut4が3モデル**。trivialAut1=0、新profile/orbit0、
  Y0-disjoint/container0。
- 全8 random transvection walkでknown1428命中
  steps18267,132418,481620,12800,29570,84687,38354,65992。各transportから
  h=gBg^-1を回収・独立検証: h²=-I mod7、h_perm=行列、h(D)=D、
  8fixed lines/196pairs。overlapY0 {20,21,22,23,24,25,25,29}。
- 2 armsが各2 CEGAR iterations完走:
  g42_p1621_p0_i0_s6109 solves56.4秒・558.7秒（2ndもY0_type Aut16系）、
  g42_p1621_p0_i0_s6110 solves65.1秒・270.6秒。各新モデルのexact no-good＋
  復元hのNAE+785 clauses/+196aux追加。他 s6111 231.8秒、s6112 360.4秒、
  s6103 687.8秒、s6104 866.8秒。3 arms own1200秒deadline interrupted、
  zero-model arms externally stopped/censored、UNSAT arm0。
  6 productive armsは全てinit_h=0だが因果とは限らない。
- 累計（各round内distinct）random297＋SAT11＋round19 2＋round22 8=318新explicit
  検証、全て既知pseudo orbit・非自明Aut。TrivialAut/asymmetricは依然0。
  CEGAR multi-iterationはbounded sampling negative、非存在証明でない。
- tracked `w37-asym-round22-20261227`0.22MB REPORT/README/src/results/models/
  arms/quadrics（生logs一部容量配慮で省略）。

## 4. K3479: 対称二次形式242,450 forms走査、単一tangency型100直線候補0

- Muse round21提案のsemisimple algebraic quadric slice。非零対称S、
  Q(v)=v^T S v。各等方直線8射影点上の零点数t_l∈{0,1,2,8}。
  t=1/2等の単一型集合がちょうど100本なら2cover候補なので全400直線histogram走査。
  elapsed148.665秒、OR-Tools/Python worker asym-round22。
- Raw `quadrics_scan.json` family実数:
  ```
    random_uniform_allsym 120,000 forms   t1 range0..96(max96) count100 all t =0
    all_diagonal           2,400 forms   range0..392           count100 all t =0
    circulant_4x4          2,401 forms   range0..392           count100 all t =0
    all_block2x2         117,649 forms   range0..392           count100 all t =0
    合計                  242,450                              全型0
  ```
  Worker報告/README/REPORTの合計242,050は内訳和242,450と400不一致の算術typo。
  Rootがtracked copyを242,450へ修正、raw artifactが正本。
- 全family・全t∈{0,1,2,8}でちょうど100本のform0件。degree check以前に
  候補0、all_valid_covers[]。Random典型範囲 t1max96,t2 modes224/175/168,
  t0 modes126/175/168,t8ほぼ0/小。Histogram全保存。
- 限界: random120kは決定論seed標本、全7^10形式/合同類網羅でない。
  diagonal/circulant/block2x2は限定family。単一型100以外の重み付き混合・
  別代数品種未探索。候補0でprofile/Aut解析なし。新2cover非存在の証明でない。
- tracked `w37-asym-round22-20261227`のresults/quadrics_scan.json,
  quadrics_digest.json,src/quadrics_scan.py,REPORT/README。

## 5. AI・検証・容量

- AI round22: 両モデルともtransport/quota失敗で提案0。Muse attempt1 12.18秒
  ETIMEDOUT・retry16.70秒ETIMEDOUT exit1 text0。DeepSeek attempt1 42.00秒
  HTTP429 provider.free-limit「Free usage limit reached」retryAfterMs4,357,000
  (~72.6分)、retry10.76秒ETIMEDOUT、text0。数学的負でない。Scout fallback:
  partial transversal count、E=0のeigenspace reformulation等を未検証記録。
  tracked `w37-ai-scouting-round22-20261227`。
- K3390/K3458/K3476/K3478/K3479 validation errors0/warnings0、artifact欠落なし。
- 新非対称2cover・固定Y0 witnessは依然未取得。partial a20/a21未決、
  a22/23未探索。全worker停止・scratch/cache削除後commit/push。
