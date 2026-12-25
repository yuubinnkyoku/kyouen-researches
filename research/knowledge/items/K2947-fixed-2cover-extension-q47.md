---
id: K2947
title: "Q(4,7) の固定 2-ovoid（100 直線）は m=3 に拡張できない: 固定 2-cover CNF（各点で残り 6 本からちょうど 1 本）を cadical195 が 0.26 秒・2,328 衝突で UNSAT。種の違う 3 個の 2-ovoid すべてで m=3 は 0.25–0.33 秒・2,225–2,509 衝突で UNSAT。m=4（残り 6 本からちょうど 2 本）は未決: cadical195 で 1,500 s、glucose4 で 120 s / 257,256 衝突まで未決。m=3 の 3 件の UNSAT は drat-trim で検証済み。拡張の同値: 3-cover は 2-cover + 素な spread、4-cover は 2 つの素な 2-cover。2026-12-26追記: 線側一般 m=4 は K1708 で既知。固定 Y0 拡張は射影像・Singer不変12個・最良射影像近傍≤40を排除したが、任意の非射影同値2-coverは未決（K3290–K3292）"
kind: proposition
status: computed
topics: [geometry, verification, search-methods, maximum-safe]
aliases:
- a fixed 2-ovoid of Q(4,7) does not extend to m=3
- fixed 2-cover extension CNF of the W(3,7) line side
- every tested 2-cover of W(3,7) is spread-blocking
- extending a line-side 2-cover to m=3 asks for a disjoint spread
- extending a line-side 2-cover to m=4 asks for a disjoint 2-cover
relations:
- type: depends_on
  target: K2903
  note: "K2903 の直線側 (7,2) の解（100 直線、output/dual_q7_m2.json）を固定して拡張を試した。K2903 が未決と記録した直線側 (7,3) を、固定 2-ovoid 経由で部分的に前進させる"
- type: related
  target: K1663
  note: "K1663 の直線側国勢調査は (7,3) を time limit と記録した。本項は『与えられた 2-ovoid は 3-cover に拡張しない』ことを示す。3-cover の存在自体は未決のまま"
- type: related
  target: K1642
  note: "補集合対称 m ↔ q+1−m より、m=3 の拡張可能性は m=5 の拡張可能性と同値（3-cover の補集合は 5-cover）"
- type: related
  target: K1680
  note: "K1680 の MILP と同じ直線行 Aᵀy = m·1 を、固定した 2-cover を unit clause にして残り 6 本の cardinality 行に縮約した。q=5 の較正では 2-cover は m=3, m=4 とも拡張しない"
- type: related
  target: K3290
  note: "固定 Y0 の全射影像を決定: 有効写像は GSp 軌道 276,595,200、重なり最小2（PSp 32写像）、0/1無し、Stab次数16、素な射影像なし。ランダム PSp の最小7は標本不足で、真の最小2。射影像という入れ物候補は全て障害"
- type: related
  target: K3291
  note: "Singer 不変な直線側 m=4 cover は同じ巡回部分群 S の12個に重複し、全て 2-cover に不分割（軌道カウント整数性）。Y0 はどの不変 cover にも含まれず、どれとも素でない。Singer 不変な入れ物も全て障害"
- type: related
  target: K3292
  note: "K3290 の最小 overlap-2 射影像 Zfree98 から編集距離≤40 に素な 2-cover は無い（K14..40 bounded SAT 全 UNSAT、全 DRAT VERIFIED）。最良射影像近傍という第三条も局所的に閉じた。大域の任意 2-cover は未排除"
artifacts:
- path: research/experiments/w37-3ovoid-satcl-20261205/extend_cnf.py
  role: solver
  note: "固定 2-cover 拡張 CNF。固定直線は unit clause、各点の残り 6 本にちょうど (m−2) 本の totalizer。--gen2 --seed で種の違う 2-cover も生成。glucose4 は --limit でタイマー中断して衝突数を記録"
- path: research/experiments/w37-3ovoid-satcl-20261205/sample_extend.py
  role: solver
  note: "種 1..5 の 2-cover 生成（ランダムに 2 本を 1・2 本を 0 に固定）と拡張テストの反復。output/scan_extend.json に集約"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_extend_m3.json
  role: certificate
  note: "K2903 の 2-ovoid を固定した m=3 拡張 CNF（6,800 変数 / 13,300 節）の UNSAT 記録: 0.26 s、2,328 衝突（cadical195）"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_extend_m4.json
  role: certificate
  note: "同じ 2-ovoid の m=4 拡張 CNF（13,200 変数 / 25,700 節）: 300 s 打ち切り、301.12 s、462,169 衝突（glucose4）"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_seed1_m3.json
  role: certificate
  note: "種 1 の 2-ovoid（100 直線、{2:400} 検算済み）の m=3 拡張: UNSAT 0.33 s、2,509 衝突"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_seed2_m3.json
  role: certificate
  note: "種 2 の 2-ovoid（100 直線、{2:400} 検算済み）の m=3 拡張: UNSAT 0.25 s、2,225 衝突"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_seed2_m4.json
  role: certificate
  note: "種 2 の 2-ovoid の m=4 拡張: 300 s 打ち切り、302.37 s、620,369 衝突（glucose4）"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/scan_extend.log
  role: log
  note: "種 1, 2 の 2-cover 生成の記録（種 1 は 100 直線 {2:400}、種 2 は 980.7 s・3,321,160 衝突で生成）と拡張結果"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/extend_q7_m2_m3.drat
  role: certificate
  note: "K2903 2-ovoid の m=3 拡張 UNSAT の DRAT 証明（16,424 行、406,797 B）"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/extend_q7_m2_m3_drat_trim.log
  role: log
  note: "drat-trim による検証成功ログ: s VERIFIED, 0.242 s"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/extend_q7_m2_seed1_m3_drat_trim.log
  role: log
  note: "drat-trim による検証成功ログ: s VERIFIED, 0.261 s"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/extend_q7_m2_seed2_m3_drat_trim.log
  role: log
  note: "drat-trim による検証成功ログ: s VERIFIED, 0.232 s"
- path: research/experiments/w37-3ovoid-satcl-20261205/output/m4_obstacle.json
  role: data
  note: "m=4 の障害数値（cadical 50k/500k 衝突、glucose4 257,256 衝突、kissat segfault、1,500 s で未決）"
- path: research/experiments/w37-3ovoid-satcl-20261205/exact_cover_m4.py
  role: solver
  note: "点行と平面行を列にした exact cover with multiplicity (XCC)、unit propagation 付き。m=3 は 10,008 ノード・12.18 s で UNSAT を再現、m=4 は 244,145 ノード・180 s で未決"
- path: research/experiments/w37-3ovoid-satcl-20261205/local_search_exact.py
  role: solver
  note: "同じ instance の局所探索 (SA)。120 s・47 restart・5.98M 反復で最良 L1 コスト 112（0 が解）、解なし"
- path: research/experiments/w37-3ovoid-satcl-20261205/ga_exact.py
  role: solver
  note: "同じ instance の遺伝的アルゴリズム。120 s・5,349 世代・pop 40 で最良 L1 コスト 360、解なし"
- path: research/experiments/w37-3ovoid-satcl-20261205/maxsat_exact.py
  role: solver
  note: "同じ instance の MaxSAT (RC2+Glucose4)。60 s でタイムアウト、最適値なし（構築 0.09 s、25,600 hard / 800 soft）"
- path: research/experiments/w37-3ovoid-satcl-20261205/README.md
  role: source
  note: "拡張 CNF の定義、対照 3 件、3 個の 2-cover の m=3/m=4 の表、限界"
- path: research/experiments/w37-frame-pgl-orbit-20261225/README.md
  role: source
  note: "2026-12-26追記分: 固定 Y0 射影像の完全監査。旧フレームプログラムの正準リフト欠陥、有効写像=GSp の証明、全重なり分布、全216ツイスト素検索 NONE、独立検算"
- path: research/experiments/w37-singer-m4-split-20261225/README.md
  role: source
  note: "2026-12-26追記分: Singer 不変直線側 m4 cover 12個の抽出・非分割の整数性証明・Y0 との交差・独立483項目監査"
- path: research/experiments/w37-near-repair-overlap2-20261226/README.md
  role: source
  note: "2026-12-26追記分: 最小 overlap-2 射影像 Zfree の欠損16点構造と編集距離≤40の DRAT 検証済み近傍排除"
scope: "W(3,7) の直線側（Q(4,7) の直線、400 本の等方直線）。固定した 2-cover（K2903 の 100 直線と、種を変えた 2 個）の m=3・m=4 への拡張可否。一般の線側 3-cover は K1692、一般の線側 m=4 は K1708 で既知であり本項の未決事項ではない（旧末尾の『一般の m=4 存在は未決』は本追記で訂正）。固定 Y0 の m=4 拡張は、射影像の入れ物（K3290）・Singer 不変な入れ物（K3291）・最良射影像近傍≤40（K3292）を排除したが、任意の非射影同値 2-cover を入れる一般問題は未決のまま。"
evidence: |
  符号化（extend_cnf.py、厳密な 0/1 cardinality、緩和なし）
    固定 2-cover Y0（100 直線、全 400 点がちょうど 2 本の上）を unit clause にする。
    各点 p について、p を通る 8 直線のうち Y0 に無い 6 本から ちょうど (m−2) 本。
    これは拡張問題と厳密に同値:
      m=3: 3-cover = Y0 ∪ Z, Z は spread（50 直線、各点 1 本）で Y0 と素。
      m=4: 4-cover = Y0 ∪ Z', Z' は 2-cover（100 直線、各点 2 本）で Y0 と素。
    モデルから直線変数だけを取り出し、全 400 点の荷重を再計算して検算。

  **(1) 対照（すべて期待どおり）**
      ```
        q=7 Y0 を m=2 に拡張（必要 0 本）  SAT  0.01 s  0 衝突   100 直線 {2:400}、Y0 を含む
        q=5 2-cover（52 直線）を m=3 に拡張 UNSAT 0.01 s  30 衝突
        q=5 2-cover（52 直線）を m=4 に拡張 UNSAT 0.05 s 475 衝突
      ```
      q=5 では直線側 m=3（78 直線）は存在するが、この 2-cover はそこに含まれない。

  **(2) q=7: 3 個の種独立な 2-cover の拡張（各 2-cover は全 400 点の荷重 {2:400} を再計算）**
      ```
        2-cover                  m=3           m=3 秒  m=3 衝突   m=4        m=4 秒   m=4 衝突
        K2903 dual_q7_m2.json    UNSAT          0.26    2,328      limit      301.1    462,169
        種 1 q7_m2_seed1.json    UNSAT          0.33    2,509      limit      304.2    467,015
        種 2 q7_m2_seed2.json    UNSAT          0.25    2,225      limit      302.4    620,369
      ```
      m=3 は cadical195（6,800 変数 / 13,300 節）、m=4 は glucose4（13,200 変数 /
      25,700 節、300 s タイマー中断）。K2903 の 2-cover は m=4 を cadical195 でも
      700 秒試して未決。
      結論: **調べた 3 個の 2-ovoid はどれも m=3 に拡張しない。** m=4 は 300 秒では
      どれも決まらない（SAT も UNSAT も出ない）。

  **(3) 実装の知見**
      glucose4 は use_timer=True の Solver に solve_limited(expect_interrupt=True) を
      使うとタイマースレッドの interrupt() で止まり、accum_stats() で中断時の
      衝突数が読める。cadical195 は同じ方法で止まらないので、時間制限は外側の
      timeout で行い衝突数は取れない（K2903 の記録を更新する）。
            m=3 の 3 件の UNSAT は drat-trim で検証済み（各 0.23–0.26 s、
      16,182–16,693 行、393–422 KB）。m=4 は 1,500 s まで未決。
      新恒等式: m-cover の等方直線は各平面 p^⊥ にちょうど m 本入る
      （50m 本 + 7*s = 57m → s = m）。固定 2-cover があると各平面の残り 6 本の
      合計は m−2 = 2。この冗長行は cadical の衝突率を 4 倍にしたが決着はしない。
      障害の数値: cadical195 1,500 s / glucose4 120 s (257,256 衝突) / MILP HiGHS
      150 s で primal なし / local search 最良残差 48 (27 restart, 152 s) /
      kissat404 は segfault。XCC 244,145 ノード・180 s で未決。対称性: 1,000 個の
      ランダム PSp(4,7) 元のうち Y0 を固定するものは 0 個。
      追加 (CP-SAT): OR-Tools CP-SAT で点行+平面行 (300 bool, 800 行) を 300 s
      解いたが UNKNOWN (m=3 は 0.17 s で INFEASIBLE)。LP 緩和 (HiGHS) は 0.17 s
      で実行可能 (224 個の分数変数, 合計 100) で、大きな整数ギャップを示す。
      LP 丸め warm-start の tabu 探索は 90 s で最良 L1 コスト 240。
      GF(2) 解析: 点行+平面行の 0/1 係数行列 (800×300) の GF(2) 階数は 225、
      連通成分は 1 個、mod 2 解の数は 2^75。
      Singer/自己同型探索: F_7 上のランダム symplectic 行列 100 個のうち最大位数は 56
      (位数 400 の Singer 元は未発見; 高位数元の発見が阻害要因)。
      決定的構成: 既約 degree-4 多項式の companion 行列 588 個と、それらの 20 個の
      ランダム共役を標準 symplectic form J に対して検査したが、いずれも symplectic で
      なかった (candidates 0)。block-diagonal 族は位数 <= 48 で 56 を超えない。
      したがって標準 form に対する Singer cycle はこの構成族では得られない。
      数え上げ/parity bound: mod-2 係数行列 (800×300) の階数 225・nullity 75 を再確認。
      自由直線ハイパーグラフは 1 連結成分; 各成分で E_free >= V/4 を満たし、
      点部分集合 (random 2000 個) の deficiency 比は最小 3.0 (>=1) で不足なし。
      order 56 元の軌道サイズ gcd は 4。これらの数え上げ/parity 検査では新規 obstruction は
      見つからず、m=4 は未解決のまま。
      Kernel-lifting: 係数行列の Q 上階数は 225 (F_2 と同じ)、有理解は全 300 自由直線に
      1/3 (和 100)。0/1 解は、成分が {-1/3,2/3} の null vector、すなわち {-1,2} 整数
      null vector (2 がちょうど 100 個) に帰着する。この構成でも 4-cover は見つからず、
      m=4 は未解決。
      Kernel-lifting obstruction half: 素数 2,3,5,7,11 について b=2 は列空間に含まれ
      (augmented rank = 225)、モジュラー obstruction は無し。有理解 1/3 と nullity 75 から、
      {-1,2} null vector の非存在が唯一の obstruction であり、これは元問題と同値。
      よってこの reduction からは新規の exact certificate は得られず、m=4 は未解決。
      追加試行: CP-SAT 600s (UNKNOWN) と Glucose4 580s+ (timeout, 26000 vars/51300 clauses)
      でも 4-cover も UNSAT proof も得られず。m=4 は計算的に未解決。
      Kernel CP-SAT: 75 変数/300 制約の {-1,2} インスタンスでも CP-SAT 280s UNKNOWN。
      したがってこの reduction からも exact certificate は得られず、m=4 は未解決。
      新構造 (plane_redundancy.py): 点行 Ap (400×300) と平面行 Aq (400×300) について
      rank(Ap)=rank(Aq)=rank([Ap;Aq])=225 かつ Aq = C Ap、C·1 = 1 が成立。
      よって Ap x = 2·1 を満たす任意の 0/1 x は自動的に Aq x = 2·1 を満たす。
      m=4 は点行だけの 2-cover 問題 (400 制約、300 変数) に厳密に縮約できる。
      等価な 2 次形式: ApᵀAp = 8I + B (B は直線交差グラフの隣接行列) で、
      Cauchy–Schwarz より実行可能 <=> xᵀ ApᵀAp x = 1600。
      点行のみの CP-SAT は 240s UNKNOWN、SA 110s で最良コスト 238 (0 が解)。
      0/1 制約付き mod 3 緩和 (各行の和 ∈ {2,5}) と mod 4 緩和 (c=1−x で各行 ∈ {0,4})
      はともに CP-SAT で OPTIMAL (実行可能) — 新規 obstruction なし。
      spread 構成 (spread_m4.py): 全 400 直線には spread (50 本) が存在するが、
      Y0 にも 300 自由直線にも spread は存在しない (CP-SAT UNSAT)。
      したがって 4-cover を Y0 + 2 個の素な spread として作る構成法は不可能。
      m=4 は依然として未決で、exact certificate も 4-cover も得られていない。
      SAT 符号化 (point_sat.py): 点行のみの直接 CNF (補助変数なし、300 変数、
      各点行 6 本の exactly-2 を C(6,3)=20 の 3-節と C(6,5)=6 の 5-節で符号化、
      計 10,400 節)。CaDiCaL153/195 を DRAT proof logging 付きで走らせたが
      60 分以上未決 (proof 出力なし)。kernel パラメータ SAT (kernel_sat.py):
      GF(2) カーネル 75 ビットを決定変数とし x_i を XOR 連鎖で表す CNF
      (7,594 変数 / 40,326 節) でも未決。drat-trim 検証系は小さな UNSAT 例で
      VERIFIED を確認済み。スペクトル (spectral_analysis.py): G=ApᵀAp の固有値は
      0 (重複度 75)、14 (重複度 125)、48 (重複度 1)、8 (重複度 1) ほか。
      実行可能 x は (1/3)1 + ker(G) に限られ、14-固有空間に直交するが、これは
      Ap x = 2·1 から Q 上で従うため新規のスペクトル obstruction は無し。
      m=4 は未決、exact certificate も 4-cover も未取得。
      PSp(4,7) 軌道探索 (random_automorphism_search.py): symplectic transvection と
      torus の積でランダムな PSp(4,7) 元を 34,000 個生成し Y0 の像を調べた。
      Y0 と素な像 (overlap 0) は見つからず、最小 overlap は 7 (4,000 回と 30,000 回の
      両方で 7)。よって orbit 内の像から 4-cover を作る道は未発見。
      整数カーネル格子 (lattice_m4.py): 列 HNF で ker_Z(Ap) の完全な整数基底
      (75 本) を計算し Ap による零化を検証したが、基底成分が数千桁に膨張し、
      float/LLL では扱えなかった (巨大 .npy は削除)。短い {-1,2} ベクトルは未発見。位数 56 の元の
      直線軌道は 10 個 (サイズ 4/28/56); Y0 と自由直線集合のいずれも軌道の和集合
      ではないため、この対称性では m=4 問題は縮約できない。代数的構成の試行: W(3,7) の
      対角自己同型 diag(a,b,a^{-1},b^{-1}) (a,b in F_7^*) と自明な座標置換の
      いずれも Y0 を disjoint 2-cover に移さない (全 36 対 + 5 置換を検査)。
      m=3 の UNSAT は幾何的に説明可能: 固定 2-cover の 3 への拡張は disjoint な
      spread を要求するが、Q(4,7) (q 奇数) には totally singular line の spread が
      存在しない。
---

調べた 3 個の 2-ovoid（K2903 のものと種を変えた 2 個）は、どれも m=3 に拡張しない
（0.25–0.33 秒で UNSAT）。m=4 は 300 秒では決まらない（46–62 万衝突で打ち切り）。
［当時の記述］3-cover の存在と m=4 の存在は未決のまま。

### 2026-12-26 追記: 射影軌道・Singer 不変 cover・近傍排除

上記は 2026-12-25 時点の一次記録である。その後、固定 Y0 の m=4 拡張を三方向から
切り分けた。一般の線側 m=3 は K1692、一般の線側 m=4 は K1708 で既に実在が示されて
おり、当時の『一般の m=4 存在は未決』は誤りなので訂正する。未決なのは K2903 の
特定 2-cover Y0 が第2の素な 2-cover Z を持つか（Y0 を含む m=4 cover の存在）である。

1. **射影像（K3290）** 旧フレーム探索は枠あたり正準リフト1個だけで、216 対角ツイストを
   見落としていた。全 7,683,200 枠・216 ツイストを扱う有限計算で、Y0 を全等方直線に
   移す PGL(4,7) 写像はちょうど GSp(4,7)（276,595,200 写像）。重なり全分布の最小は 3 で
   なく **2**（PSp 32写像、相異なる像2個）、0 と 1 は無し、外側最小4、Stab は次数16。
   overlap-2 witness M2=[[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]、共有 {103,117}（素）。
   旧正規化切片の最小3、旧ランダム PSp の最小7はいずれも全数最小ではない。
   素な射影像は全216ツイスト検索で NONE（1,963,296 自由枠×216=424,071,936）。
2. **Singer 不変 4-cover（K3291）** K1708 の 5 類の代表は同じ巡回部分群 S の生成元で、
   60 ラベルは 12 個の相異なる直線集合に重複。各 C の任意の 2-cover 部分集合 H の
   軌道別本数 u は M u=50·1 を満たすが、全12で少なくとも1座標が 25/2 に強制され整数
   不能。相異なる像は12、分割可能は0。Y0 は各 C と 46–54 直線で交わり、含まれず素でもない。
3. **近傍排除（K3292）** 最良 overlap-2 像 Zfree98 は 16 点欠損。編集距離≤40 の
   2-cover は境界 SAT 全14件（K=14..40偶数）UNSAT、DRAT 全件 drat-trim VERIFIED。
   次距離は42以上。K42/44 は証明なし UNSAT 観測に留める。

これらは「入れ物」候補を閉じたが、任意の非射影同値 2-cover Z の存在は排除しない。
従って固定 Y0 の m=4 拡張可否（K2947 の主未決）は依然として開いている。
