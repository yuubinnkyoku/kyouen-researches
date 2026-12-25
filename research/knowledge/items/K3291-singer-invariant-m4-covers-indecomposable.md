---
id: K3291
title: "W(3,7) の順序25 Singer 部分群 S に不変な直線側 4-cover は 5 類の代表が同じ S の 12 個に重複し、そのいずれも 2 つの 2-cover に分割できない。線軌道カウント M u=50·1 が座標 25/2 を強制する厳密な整数性障害が 12/12 を排除（rank 8/7/6 が各4個、任意の2-cover部分集合・不変でなくても不可）。Y0 は各 cover と 46–54 直線で交わり、含まれることも素であることもない。GSp(4,7) 移送で非 S 不変な明示 cover 36 個も得られるが同じ射影軌道内で全て不分割、Y0 と37–63交差し含む/素なし。非自己同型な unfixed 探索は有界負のみ"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- none of the 12 Singer-invariant m=4 line covers splits into two 2-covers
- 60 labelled Singer covers collapse to 12 distinct covers
- orbit-count integrality obstruction 25/2 for splitting a Singer 4-cover
- no Singer-invariant 4-cover contains or is disjoint from Y0
- known 2-covers meet every Singer-invariant 4-cover in 35 to 65 lines
relations:
- type: depends_on
  target: K1708
  note: "K1708 の 5 類（a=1,2,3,6,9）の直線側 census と 16×16 軌道カウント N を再生成・照合した。5 類の代表は同じ交代形式 J・同じ点/直線集合で、g2=g1², g3=g1³, g6=g1⁶, g9=g1⁹。よって同じ巡回部分群 S=<g1> の相異なる生成元で、60 のクラス付き cover は 12 個の相異なる線集合に重複する"
- type: related
  target: K2903
  note: "K2903 の Y0 を census 添字へ明示等長写像で移して比較。Y0 は 12 cover のどれにも含まれず、どれとも素でない（intersection 46–54）。seed1/2 も同様（41–59、35–65）"
- type: related
  target: K2947
  note: "固定 Y0 の m=4 拡張に対し、Singer 不変な 4-cover を入れ物にする道は全て排除される。ただし任意の非 S 不変 4-cover が Y0 を含むかは未決のまま。K2947 の一般 m=4 存在には関係しない"
- type: related
  target: K3290
  note: "もう一方の入れ物候補『Y0 の射影写像』も全て素にならない。本項は Singer 不変 4-cover 側の排除。両者とも任意の非射影同値 2-cover は排除しない"
- type: related
  target: K3293
  note: "固定 Y0 と素な任意の2-coverは安定化群自明。本項のSinger不変GSp移送はすべて安定化群を持つので、そもそもY0と素になり得ない（交差37–63の観測と整合）"
- type: related
  target: K3294
  note: "非Singerの直線側2-coverは擬対合不変族に実在する。非自己同型な4-coverや素な2-coverが対称性を持つとは限らないことの対照"
artifacts:
- path: research/experiments/w37-singer-m4-split-20261225/README.md
  role: source
  note: "抽出の重複解消、rank 8/7/6 の整数性証明、HiGHS 検算、構造、添字対応、限界、再現方法"
- path: research/experiments/w37-singer-m4-split-20261225/extract_covers.py
  role: solver
  note: "5 類の J・軌道・N を再生成し census と照合、12 個の S 不変 m4 cover を線添字で抽出。各 200 直線・全点荷重 {4:400} を検証"
- path: research/experiments/w37-singer-m4-split-20261225/split_test.py
  role: solver
  note: "任意の 2-cover 部分集合 H⊂C の軌道別本数 u_k に対する M u=50·1 の有理解空間と整数性、HiGHS 生モデル 200 binaries/400 eq と 8 変数集約モデルによる独立検算"
- path: research/experiments/w37-singer-m4-split-20261225/structure.py
  role: solver
  note: "12 cover の相互交差、既知 3 個の 2-cover との交差、S 軌道、唯一不変 spread、Y0 の導出グラフスペクトル"
- path: research/experiments/w37-singer-m4-split-20261225/verify_all.py
  role: verifier
  note: "別実装・別プロセスの監査。census、被覆、整数性証書、MILP 状態、構造、添字対応を再計算し 483/483 PASS"
- path: research/experiments/w37-singer-m4-split-20261225/output/invariant_m4_covers.json
  role: certificate
  note: "12 cover の明示 400-bit 線集合・8 軌道部分集合・補集合・N/incidence/hash"
- path: research/experiments/w37-singer-m4-split-20261225/output/split_verdicts.json
  role: data
  note: "cover 別の有理 rank・固定座標 25/2・全 MILP status/timing（生 12/12 INFEASIBLE、集約 12/12 INFEASIBLE、残差最小8）"
- path: research/experiments/w37-singer-m4-split-20261225/output/structure.json
  role: data
  note: "交差ヒストグラム {0:6,25:6,100:48,175:6}、補集合ペア、Y0/seed 交差、S 軌道"
- path: research/experiments/w37-singer-m4-split-20261225/output/verification.log
  role: log
  note: "独立監査 483 項目全 PASS のログ"
- path: research/experiments/w37-nonsinger-m4-20261226/README.md
  role: source
  note: "round2追記: census→wplane 移送、Singer 12個の再検証、GSp外側移送36個、48個のHiGHS/CaDiCaL分割試験、unfixed探索の有界負、自己同型でないことは非射影同値と別"
- path: research/experiments/w37-nonsinger-m4-20261226/output/orbit_psp_outer_sample.json
  role: data
  note: "36個の明示GSp移送cover（200直線・g行列・出所Singer cover・全重なり）。各 g^T J g=λJ を検証済み"
- path: research/experiments/w37-nonsinger-m4-20261226/output/cover_analysis.json
  role: certificate
  note: "48 coverの明示線集合・hash・S不変性・グラフスペクトル・分割solver状態。HiGHS presolve on/off 48/48 INFEASIBLE、CaDiCaL direct 48/48 UNSAT、timeout0"
- path: research/experiments/w37-nonsinger-m4-20261226/output/unfixed_search_summary.json
  role: data
  note: "ブロック節なしのunfixed m4/pair探索の時間上限付き負。新規非自己同型cover0、disjoint pair0、UNKNOWN/timeoutのみ"
scope: "W(3,7)、round1では順序25巡回部分群 S=<g1> に不変な直線側 m=4 cover（相異なる12個）の非分割と既知2-cover交差。round2追記では12個のGSp(4,7)移送36個（非S不変だが同一射影軌道）、それらの不分割とY0交差37–63、および非自己同型unfixed探索の有界負を加える。任意の非自己同型4-coverの存在・非存在、固定Y0を一般4-coverが含むか、既知2-cover完全分類、一般qは対象外。"
evidence: |
  **(1) 12 個への重複解消** 5 つの順序25 生成元 a=1,2,3,6,9 を
  class_census.py と同じ手順で再生成し、特性多項式・不変形式解空間次元2・16×25 軌道・
  16×16 N・両側 census を全件照合。得られた不変形式 J は全類同一で、点/直線/軌道/N も
  同一。行列として g2=g1², g3=g1³, g6=g1⁶, g9=g1⁹。従って 5 類は同じ巡回群
  S=<g1>（位数25）の相異なる生成元。クラス×cover の 60 ラベルは同じ 12 個の
  線集合（200 直線）に重複し、相異なる S 不変 m4 直線 cover はちょうど 12。
  全 12 で 200 直線が相異なり等方、点荷重ヒストグラムは {4:400}。

  **(2) 分割不能性の厳密証明（軌道カウントの整数性）**
  C を S 不変 m4 cover、H⊂C を任意の 2-cover（S 不変を仮定しない）とする。
  S は直線を 16 軌道 O_k（各25本）に分ける。C はそのうち 8 軌道の合併。
  u_k=|H∩O_k|∈{0..25} と置く。点軌道 j の代表点の H 被覆数は 2、これを点軌道の
  25 点で足すと 50。C に含まれる線軌道だけが寄与するので
  ```
    Σ_{k∈Cの8軌道} N[k][j] u_k = 50   (j=0..15),  すなわち M u=50·1.
  ```
  ここで M は 16×8 の整数行列（列 k は N の列 k）。各有理解空間を厳密計算すると
  12 cover は次の3型に分かれる:
  ```
    rank 8: c00,c06,c07,c08           → 唯一解 u=(25/2,…), 全面 25/2
    rank 7: c01,c02,c09,c10           → e0−e1 または e3−e4 方向の1次元、6 座標が 25/2
    rank 6: c03,c04,c05,c11           → 2 方向、4 座標が 25/2
  ```
  各型とも解空間の少なくとも一つの座標が有理数体上で恒等的に 25/2 に固定され、
  u_k∈Z と矛盾。よって任意の C に対し 2-cover 部分集合 H は存在しない。
  これはソルバ非依存の有限線形代数証明で、H の S 不変性を使わない。
  なお 25/2 非整数は全 C で同じ機構。8 整数変数の残差最小化は全12で最小 L1 残差 8。

  **(3) ソルバ独立検算** scipy.optimize.milp(HiGHS) で
  - 生の 200 binary 変数・400 等式（点ごとの H 被覆=2）: 12/12 status 2 INFEASIBLE、
    presolve on/off 各 <0.25 s。
  - 8 整数変数の集約 M u=50·1: 12/12 status 2 INFEASIBLE、各 <0.04 s。
  タイムアウト・不明 0。verify_all.py は抽出を再実行し 483/483 項目 PASS
  （別実装・別プロセス、5.18 s）。0 分割なので半分の witness や半分 vs Y0 の
  PSp 同値判定は存在せず実行対象外。

  **(4) 構造と既知 2-cover との関係**
  - 12 cover の相互交差は常に S 軌道の合併で、ヒストグラムは
    {0:6, 25:6, 100:48, 175:6}。素な unordered pair は 6 個ちょうどで、
    全て補集合ペア (c00,c11),(c01,c10),(c02,c09),(c03,c08),(c04,c07),(c05,c06)。
  - 既知の線側 2-cover Y0, seed1, seed2を census 添字に明示等長写像で移すと
    （census J は wplane J0 と異なり、線添字一致は 3/400 のみ。T=[[1,1,0,0],
    [0,1,0,0],[0,4,5,1],[0,0,1,0]], T^T J0 T=J、置換を保存）3 個とも {2:400}。
    |C∩Y0| の sorted 値は [46,47,49,49,50,50,50,50,51,51,53,54]、
    seed1 は 41–59、seed2 は 35–65。どれも C に含まれず C と素でない。
  - Y0,seed1,seed2 は S 不変でなく（|gY∩Y| は 18/23/18）、各 25 個の S 像は
    相異なる。その 25 像どうし・異なる既知 cover の像どうしの 625 順序対を全検査し、
    素な対は 0（225 pair types）。既知 orbit 合併から 4-cover を作る道も無い。
  - S 不変 spread は一意（軌道 [3,15] の 50 直線、{1:400}）。各不変 m4 cover と
    ちょうど 25 直線で交わり、含まれない。各 C の 256 個の S 軌道合併部分集合のうち
    2-cover になるものは 0。Y0 コリニアリティグラフは 100 頂点・8-正則・400辺・
    連結・三角形0、非隣接共通近傍分布 {0:2422,1:1592,2:416,3:104,4:16}。

  **限界** 明示抽出した同一 S に不変な 12 cover についての完全計算。S 不変でない
  4-cover や、既知 2-cover 集合の完全性は主張しない。K2947 の固定 Y0 m=4 拡張は
  この 12 個の入れ物では不可能と分かったが、非 S 不変 cover を含む一般判定は未決。

  **(5) round2追記: GSp移送・非自己同型探索（2026-12-26）**
  * 12個を census 添字から固定 wplane 添字へ明示等長写像 T で移送し直し、各200直線・
    {4:400}・Singer g_w=Tg_1T^{-1}（位数25、16本の25元直線軌道）を独立再検証。
    Y0/seed1/seed2 との交差も K3291 の元の値（Y0 46–54 等）を再現。
  * `orbit_images.py` は symplectic transvection 積と外側 GSp coset D·Sp
    （D=diag(1,1,3,3), D^T J0 D=3J0）で similitudes を生成。サンプル3元（全て外側）で
    12×(3) の **36 個の相異なる明示 cover** を得た。各々 `g(C)` と行列 g を保存。
    200直線・{4:400} を個別検証、既知12・補集合と不一致、互いに相異なる。
  * 36個は **S 不変ではない**（S 軌道交差が0/25でなく6..19、|C∩g_w^e C|<200 for e=1..24）
    が、明示的に g(C) なので **Singer 12個と同じ GSp 射影軌道の移送像**である。
    「非S不変」は「新規射影軌道・非自己同型」と同義ではない。
  * これら36個の非分割性は K3291 の元の整数性障害を g^{-1} で引き戻せば直ちに従う。
    独立検算として HiGHS 生 200 binary/400等式: presolve on/off とも **48/48 INFEASIBLE**
    （各0.07–0.40s、timeout0）、CaDiCaL195 direct exactly-2-of-4 CNF: **48/48 UNSAT**
    （3,200節、各0.03–0.14s、451–812衝突、timeout0）。分割witness0。
  * Y0との交差は36個で **37–63**、seed1 37–63、seed2 40–60。含む/素なし。
    一般に GSp 像が Y0 を含むまたは素なら、移送で12個のどれかの2-cover分割が生じ、
    K3291 と矛盾する。既知12との交差は75–125（0でも200でもない）。
    200直線の共線グラフは24正則・2400辺・1600三角形。スペクトルは12個を4個ずつ
    3クラス（rank8/7/6と一致）に分け、36移送像は各々の出所と同じスペクトル。
  * **非自己同型 unfixed 探索**（既知coverへの blocking clause なし）:
    Glucose4 direct ~619s、CaDiCaL195 totalizer ~365s、CaDiCaL195 seqcounter ~364sは
    答なしでkill。CP-SAT free 30.1s・有効hint付き210.4sは UNKNOWN・解0。
    HiGHS zero/random目的 20sは time limit・primalなし。SA(random/Singer始動)30sは
    最良目的 f=56–64（f=0がcover）。unfixed disjoint pair CP-SAT 800 booleansは
    210s UNKNOWN・解0。新規の非自己同型 cover も素な2-cover対も発見されず、
    いずれも**時間上限付きの負観測で非存在証明ではない**。非自己同型な m=4 の
    存在・非存在、固定 Y0 を含む一般 4-cover の判定は未決のまま。
---

## 意味

K1708 の 5 つの order-25 クラス代表は同じ巡回群 `S=<g1>` の生成元だったため、
60 のラベル付き cover は実際には 12 個の相異なる線集合にすぎない。その12個の
どれも 2 つの 2-cover に分割できない。証明はソルバ非依存で、部分集合 H の S 不変性を
仮定せず、16点軌道ごとの線本数 `u_k` に対する `M u=50·1` の実解空間が座標 `25/2`
を強制することを使う。HiGHS による生の 200 変数モデルも全12 INFEASIBLE。
固定 Y0 は各 cover と46–54本で交差し、含まれないし素でもない。

round2 では GSp(4,7) 移送で **非 S 不変な明示 cover 36 個**も得たが、これらは
元の12個と同じ射影軌道に属し、移送で非分割性が継承される。Y0 との交差は37–63で
含む/素なし。非自己同型な unfixed 探索は有界な負観測に留まり、一般の非自己同型
4-cover の存在・固定 Y0 を含むかは未決。
詳細は [Singer実験 README](../experiments/w37-singer-m4-split-20261225/README.md) と
[GSp移送・unfixed探索 README](../experiments/w37-nonsinger-m4-20261226/README.md)。
