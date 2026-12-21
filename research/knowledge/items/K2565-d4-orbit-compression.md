---
id: K2565
title: "D4軌道圧縮: direction-pinned閉包ワークロードの対称性構造（全平面原始ドメインに8要素正方群D4が作用・割当集合はD4閉・予算・床・t構造は不変→XR2計数は軌道上一定）。m=65-on-65: 565,278割当→71,571軌道・e不変性全軌道で機械検証（不一致0・総和公刊値一致）・割当レベル節約2.0000倍（巨大whaleがD4対称配置のため）・2段階圧縮（割当代表+pin安定化群Hによる部分集合正準化・|H|·s=8）の理想極限は総仕事量 totalE/8 = 527,356,984,764,754 ≈ 39.3日/1コア（素の315日の1/8）。m=66-on-66: 89,797→11,589軌道・同様に不一致0・理想 18,261,686,809,165。公刊実運転run66on65（1,009割当→163軌道）でclosed/cyclic/completeが全軌道で完全一定（独立Python検証・leaves/nodesは枝刈り非対称で変動・verdict無影響）→軌道代表だけのgrindで判定再現可能を本番データで実証"
kind: computation
status: computed
topics:
- symmetry-reduction
- curve-size-census
- counting-bound
- geometry
- circle-lattice-points
aliases:
- D4 orbit compression of direction-pinned closure workloads (assignment level + subset level)
- m=65-on-65: 565,278 assignments -> 71,571 D4 orbits; e constancy machine-verified on all orbits (eMismatch=0, totalE 4,218,855,878,118,032 exact); sizeHist {1:14, 2:52, 4:1720, 8:69785}; assignment-level repE 2,109,423,046,364,023 (2.0000x); whales 46 orbits / 233 assignments (whaleE 3,919,891,503,150,712 -> whaleRepE 2,065,395,675,857,104)
- two-level ideal limit: grind orbit representatives and enumerate only canonical free-subsets under the pin stabilizer H (|H| * orbitSize = 8) -> total work totalE/8 = 527,356,984,764,754 (~39.3 days single-core at the measured 155M/s vs ~315 naive); sound for cyclic==0 verdicts (every H-orbit of subsets has a canonical member; H fixes the pins so closure/cyclicity are preserved); exact closed counts need multiplicity bookkeeping
- m=66-on-66 (K2556 grind): 89,797 -> 11,589 orbits, eMismatch=0, totalE 146,093,494,473,324 matches published; repE 84,689,152,757,089 (1.725x); ideal totalE/8 ~ 18,261,686,809,165; whales 6 orbits / 15 assignments (whaleE 109,855,363,148,824 = 75.2%; top k=2 empty 47,048,724,555,332, size-1 orbit, |H|=8)
- production validation on published K2562 run66on65.jsonl: 1,009 assignments -> 163 orbits; closed/cyclic/complete constant on ALL 163 orbits (0 variation); leaves/nodes vary in 146 orbits (traversal asymmetry, verdict-neutral); sumClosed 10,994,600 / sumCyclic 0 match published; independent Python xr66on65_orbit_check.py, deterministic
relations:
- type: extends
  target: K2564
  note: K2564のワークロード・センサス（総列挙4.22e15・約315日/1コア）に対する構造的改善。割当レールの軌道代表だけで2.0000倍、部分集合正準化まで含めた理想極限で8倍（約39.3日）。whale 233割当の92.91%集中というK2564の戦略的結論（構造的改善が先決）への直接回答
- type: related
  target: K2556
  note: 実行中のm=66-on-66 grindにも同一構造が適用可能（89,797→11,589軌道・残バッチの再計画で割当レベル1.725倍・理想8倍）。バッチ1の公刊結果は割当単位なので、closed総和の厳密再現には軌道multiplicity補正が必要（cyclic==0判定には不要）
- type: related
  target: K2562
  note: 公刊実運転データ（run66on65・1,009割当）での軌道不変性検証が本項の実証基盤。closed/cyclicが全163軌道で完全一定であることを独立Pythonが確認
artifacts:
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/scripts/orbit65.js
  role: verifier
  note: 公刊 grind65_precompute.js（K2564 kit・blob e697ced8）のスクラッチ拡張。orbit65（m=65-on-65 軌道分解・census join で e 不変性機械検証・--dump-whales）と orbit66（m=66-on-66・XR2 インライン再計算・外部census非依存）の2モードを追加。両モード2回実行 byte-identical
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/scripts/xr66on65_orbit_check.py
  role: independent-verifier
  note: 独立Python（エンジンとコード非共有）。公刊 run66on65.jsonl のみを読み、D4軌道分割と closed/cyclic/complete 不変性を検証。163軌道すべて不変・PASS・決定性確認済み
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/output/orbit65-summary.json
  role: data
  note: m=65-on-65 軌道集計（軌道数・sizeHist・eMismatch 0・totalE/repE・whale統計）
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/output/orbit65-whales.jsonl
  role: data
  note: whale軌道46行（rep・size・e・代表extras）。上位は k=2 extras=[]（1.03e15・size1）・k=3 extras=[]（3.60e14・size1）・k=2 [[1,-1,0]]（1.68e14・size4→|H|=2）・k=4 extras=[]（1.22e14・size1）
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/output/orbit66-summary.json
  role: data
  note: m=66-on-66 軌道集計（11,589軌道・eMismatch 0・totalE公刊一致・fullD4IdealE）
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/output/orbit66-whales.jsonl
  role: data
  note: m=66-on-66 whale軌道6行（15割当・75.2%）。最大 k=2 extras=[] 47,048,724,555,332（size1・|H|=8）
- path: research/experiments/circle-65-d4-orbit-0635z-20261217/output/run66on65-orbit-check.json
  role: data
  note: 公刊実運転データでの独立検証結果（163軌道・closed/cyclic/complete不変・leaves変動146軌道・PASS）
- path: research/experiments/circle-65-xcheck-0640z-20261217/scripts/xcheck65.js
  role: independent-verifier
  note: 第三実装（orbit65.js とコード非共有・自前 D4 軌道正準化）の orbit65/orbit66on65 モード。軌道 71,571・sizeHist・eMismatch 0・repE・whale 46 軌道・163 軌道 closed/cyclic 不変をすべて再現・決定性 byte-identical
- path: research/experiments/circle-65-xcheck-0640z-20261217/output/xcheck65-orbit65.json
  role: data
  note: m=65-on-65 軌道分解の第三者照合（全チェック ok）
- path: research/experiments/circle-65-xcheck-0640z-20261217/output/xcheck65-orbit66on65.json
  role: data
  note: run66on65 軌道検査の第三者再現（163 軌道・closed/cyclic/complete 不変・leaves/nodes 146 軌道で変動・extras 1,009 件全一致）
scope: 標準65×65（m=65-on-65）および66×66（m=66-on-66）整数格子盤の direction-pinned 閉包ワークロードの対称性構造。軌道分解と不変性検証は有限計算。grind 本体は未着手（m=65-on-65 は1割当も未処理・maxCircle(65)≤64 は open）
evidence: full_orbit_decomposition_with_machine_verified_e_constancy_on_all_assignments_both_datasets_plus_independent_python_validation_of_closed_cyclic_invariance_on_published_production_run
---

# D4軌道圧縮（direction-pinned閉包ワークロードの対称性構造）

## 構造

閉包フレームワークの原始ドメイン（PRIM: 全平面の原始ベクトル・gcd(|a|,|b|)=1）
は8要素の正方群 D4（恒等・回転90/180/270・4反射）で閉じている。割当
（t構造へのベクトル具象化）は D4 で閉じた集合をなし、ノルム・床・予算・
t構造・k はすべて D4 不変なので、XR2 計数 e は軌道上一定である。
さらに閉包検査の幾何（共円性・盤内スパン）も D4 で同変であり、
判定（cyclic の有無）は軌道代表だけで再現できる。

## 主結果

1. **m=65-on-65（K2564 ワークロード）**: 565,278 割当 → **71,571 軌道**。
   e 不変性を全軌道で機械検証（**不一致 0**・総和は公刊センサス値
   4,218,855,878,118,032 と厳密一致）。sizeHist {1:14, 2:52, 4:1720, 8:69785}。
   割当レベルの軌道代表だけの grinde は **2.0000 倍**（repE
   2,109,423,046,364,023）。whale 233 割当は **46 軌道**に圧縮。
2. **2段階圧縮の理想極限 = totalE/8**: 割当軌道代表を grind し、その
   自由領域部分集合を pin 安定化群 H で正準化して列挙すると
   （|H|·|軌道| = 8）、全軌道の仕事量の和は厳密に totalE/8。
   m=65-on-65 では **527,356,984,764,754 ≈ 39.3 日/1コア**
   （実測 155M 列挙/秒・素の見積り約315日の **1/8**）。
   cyclic==0 判定にはこの半分の列挙で十分（H軌道は必ず正準元を含み、
   H は pin を固定するので閉包・cyclicity は保存される）。厳密な
   closed 総和には軌道 multiplicity の帳簿修正が要る。
3. **割当レベルが2.0000倍どまりの理由**: 巨大 whale は D4 対称な
   小さい軌道にいる。上位は k=2 extras=[]（1.03e15・size1・|H|=8）・
   k=3 extras=[]（3.60e14・size1）・k=2 [[1,−1,0]]（1.68e14・size4・|H|=2）・
   k=4 extras=[]（1.22e14・size1）。size1 軌道（extras=[] など）は
   割当レベルでは圧縮不能だが部分集合レベルでは |H|=8 の利得がそのまま出る。
4. **m=66-on-66（K2556 実行中 grinde）**: 89,797 割当 → **11,589 軌道**・
   不一致 0・totalE は公刊値 146,093,494,473,324 と一致。割当レベル
   **1.725 倍**（repE 84,689,152,757,089）・理想極限 totalE/8 ≈
   18,261,686,809,165。whale 15 割当は **6 軌道**（whaleE 109.9e12 = 75.2%）。
   残バッチの再計画に直接使える。
5. **公刊実運転データでの実証**: K2562 の run66on65.jsonl（1,009 割当）
   → **163 軌道**。**closed・cyclic・complete が全 163 軌道で完全一定**
   （独立 Python xr66on65_orbit_check.py・判定は PASS）。leaves/nodes は
   146 軌道で変動するが、これはエンジンの走査順・枝刈りの非対称性で
   判定には無影響。sumClosed 10,994,600・sumCyclic 0 は公刊値と一致。
   **軌道代表 163 割当だけ grind しても cyclic==0 判定は同じ**であった
   ことが本番データで確認された。

## 検証

- e 不変性: orbit65（census join・565,278 全件）と orbit66（XR2 インライン
  再計算・89,797 全件）の2データセットで不一致 0。orbit66 は外部ファイル
  非依存に totalE が公刊値と厳密一致。
- 判定不変性: 独立 Python が公刊 run66on65 で closed/cyclic/complete の
  軌道内変動 0 を確認（エンジンとコード非共有の第3 vantage）。
- 決定性: orbit65・orbit66 とも 2 回実行 byte-identical
  （orbit65-run sha256 5271e8ba…×2・orbit66-run 9751ca77…×2）。
- own-bug 1件（出版前修正・開示）: 初版 orbit65 の軌道キーに k を含めて
  おらず、k=4/3/2 の別ブロックの同一形状割当を同一軌道にマージして
  eMismatch=21,760 の偽陽性を出した。k は D4 不変なのでキーに含め
  修正（→ 不一致 0）。

## 未解決・後続

- 部分集合正準化の**実装**は未着手（totalE/8 は理想極限の見積りで、
  正準列挙の実装オーバーヘッドと自己対称部分集合の過小計上は含まない）。
- m=65-on-65 grind 本体は**未着手**（1 割当も未処理）。maxCircle(65)≤64 は
  open のまま。次の一手は size1 whale（k=2 extras=[]・|H|=8）への
  部分集合正準化実装と、46 軌道代表からの着手。
- 11×11 空盤は UNKNOWN（不変）。verdicts 不消費。

## アドエンダム（0640z 第三者交叉検証）

独立第三実装 `xcheck65.js`（orbit65.js とコード非共有・自前 D4 軌道正準化）が
本項の軌道結果をすべて再現した。

- **m=65-on-65**: 軌道 71,571・sizeHist {1:14, 2:52, 4:1720, 8:69785}・
  eMismatch 0・repE 2,109,423,046,364,023・whale 軌道 46・whaleE
  3,919,891,503,150,712・whaleRepE 2,065,395,675,857,104 すべて一致。
- **run66on65 軌道検査**: 1,009 レコード・163 軌道・closed/cyclic/complete の
  軌道内不変（変動 0）・leaves/nodes は 146 軌道で変動（公刊観察と同一）・
  sumClosed 10,994,600 一致・extras は自前割当列挙と全件一致。
- 決定性: orbit65・orbit66on65 とも 2 回実行 byte-identical。
- 本第三実装の割当列挙は e の構造決定性（e は (k, t-structure) のみの関数・
  K2564 アドエンダム）を用いた展開に基づくが、軌道検査の独立性は毎 500 番目
  割当の domF 再構築検証（1,131 件・不一致 0）で担保される。

## アドエンダム（0830z 部分集合正準列挙の実装・K2571）

K2565の「未解決・後続」に挙げていた第2段階（部分集合正準化）を実装・全検証した
（詳細は K2571・kit circle-65-canon-enum-0830z-20261217）。

- **runCaseCanon**: pin安定化群Hによる辞書式最小フィルタ＋多重度 |H|/|stab(S)| 補正。
  公刊 run66on65 全1,009割当で closedMultSum/cyclic が **1009/1009 完全一致**
  （sumClosedMultSum 10,994,600 厳密一致・cyclic 全0）。正準葉は直接列挙の
  **24.3%**（237,835,848 / 977,225,994）。
- **実測 net 速度 4.38〜4.65x**（|H|=8・idx421/153/0）。本項の理想極限 totalE/8
  （約39.3日）に対し、正準化オーバーヘッド込みの実測係数が初めて定まった。
  |H|=8 の size1 whale（k=2/k=3/k=4 extras=[]）がこの利得を直接受ける。
- 葉完了バグ（first-diff が葉境以降にある非正準集合の過大計上）は旧実装で発見・
  修正済みの知識として再実装に反映。7ケース×4チェック（SETEQ/MULTSUM/PUBLISHED/
  PARTITION）と変異電池8チェック全PASS、決定性 byte-identical。
- grind 本体（軌道代表処理）は引き続き未着手。maxCircle(65)<=64 は open、
  11×11 空盤は UNKNOWN 不変。
