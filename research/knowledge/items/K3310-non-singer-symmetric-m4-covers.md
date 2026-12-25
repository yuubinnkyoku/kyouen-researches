---
id: K3310
title: "W(3,7) の直線側 m=4 cover は Singer/GSp 軌道の外にも実在: 疑似対合・位数3の2類・位数5の各代表に不変な明示 cover を1個ずつ、計4個を発見。全4で200直線・荷重{4:400}・g不変、非隣接共通近傍ヒストグラムが既知 Singer3型のどれとも異なり4個どうしも異なる ⇒ 少なくとも4つの新射影軌道。各 C と補集合 D は HiGHS/CaDiCaL とも分割不能"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- explicit non-Singer-invariant m=4 line covers of W(3,7) exist
- four new projective orbits of line-side 4-covers
- pseudo-involution invariant and order-3 and order-5 invariant m=4 covers
- new m=4 covers are unsplittable into two 2-covers
- skew common-neighbour histograms separate four new cover orbits from Singer twelve
relations:
- type: depends_on
  target: K3291
  note: "Singer不変12個は既知GSp軌道の基準。本項の新4個はK3291の12個とは共通近傍ヒストグラムが異なり、GSp移送36個と同じ軌道にも入らない。K3291の12個の非分割性は流用せず、新4個のC,Dを直接HiGHS/CaDiCaLで判定した"
- type: depends_on
  target: K1770
  note: "疑似対合B、内部対合A、外部対合C、第4類Dの代表行列と、K1734/K1735の位数3(2類)・5(1類)・7(6類)の代表を使う。全代表のM^T J M=cJ・位数・直線軌道を再検証"
- type: related
  target: K3294
  note: "K3294は疑似対合不変の直線側2-coverが1428個以上あることを示した。本項は同じ疑似対合や位数3/5の元に不変な m=4 cover も実在し、しかもSinger/GSp軌道の外の新軌道であることを明示する。対称なm4は新規だった"
- type: related
  target: K3311
  note: "新4個も含め、素数位数の対称性を持つm4 coverでY0を含むものは全14代表元で0（K3311）。本項の4個はY0と51–58直線で交わり含まない"
- type: related
  target: K3296
  note: "K3296のunfixed大域探索はm4 cover自体を見つけられなかった（有界負）。本項は対称性を仮定した軌道商MILPで新m4を正に発見した。非対称m4の探索とは対照的"
- type: related
  target: K1708
  note: "K1708のSinger不変m4 censusは12個。本項は別の素数位数群不変解を加え、m4直線coverの全体がSinger/GSp軌道に限られないことを証明した"
artifacts:
- path: research/experiments/w37-symmetric-m4-covers-20261226/README.md
  role: source
  note: "4新cover、14代表元の有界探索表、Y0包含監査、skew common-neighbor厳密表、分割検証、限界、再現"
- path: research/experiments/w37-symmetric-m4-covers-20261226/solve_invariant_m4.py
  role: solver
  note: "quotient.model_for m=4 side=lines の軌道商0/1系をHiGHSで解く。--mode solutions/contain。新4個は解けたoptimal解"
- path: research/experiments/w37-symmetric-m4-covers-20261226/verify_invariant_m4.py
  role: verifier
  note: "wplane座標から独立に200直線・荷重4・g不変（Mを全直線に適用）を検証。Singer12のヒストグラムを再計算し3型を確認、新4個がどれとも不一致であること、C,Dの分割をHiGHS+CaDiCaLで判定"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/B_pseudo_inv_m4.json
  role: certificate
  note: "疑似対合不変m4 cover の行列・直線204軌道・選んだ102軌道・200直線。Y0重なり58"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/p3_00_inv_m4.json
  role: certificate
  note: "位数3クラスp3_00不変m4 cover、140直線軌道から68選択、200直線、Y0重なり57"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/p3_01_inv_m4.json
  role: certificate
  note: "位数3クラスp3_01不変m4 cover、144直線軌道から72選択、200直線、Y0重なり51"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/p5_02_inv_m4.json
  role: certificate
  note: "位数5クラスp5_02不変m4 cover、80直線軌道から40選択、200直線、Y0重なり56"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/invariant_m4_summary.json
  role: data
  note: "14代表元の未強制m4探索（HiGHS, 60s/cell）。4 class optimal、p7六類 infeasible、A×2/C/Dはlimitで不明"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/verification.json
  role: certificate
  note: "独立検証。全4のg不変・荷重4、C,D計8件のHiGHS infeasible+CaDiCaL UNSAT、Singer3型とのヒストグラム比較"
- path: research/experiments/w37-symmetric-m4-covers-20261226/output/verification.log
  role: log
  note: "独立検証実行ログ"
scope: "W(3,7) 直線側 m=4 cover（200等方直線、各点ちょうど4本）。素数位数2,3,5,7の14代表元のうち、B疑似対合・p3_00・p3_01・p5_02に不変な明示 cover を1個ずつ発見し、新射影軌道であることとC,Dの非分割性を検証。全m4の分類・正確な軌道数、A/C/D不変m4の有無、他解、非自己同型m4の存在、固定Y0拡張の可否は対象外。"
evidence: |
  **(1) 対称性を仮定した m=4 の軌道商**
  Aut(W(3,7)) の素数位数元14代表元（内部対合A×2、疑似対合B、外部対合C、第4類D、
  位数3×2、5×1、7×6）について、直線上の<g>-軌道を変数 x_O∈{0,1} とする。
  m=4 line-side cover は g-不変なら
  ```
    Σ_{O∋p} |O∩L| x_O = 4  (各点L; 点軌道代表で足りる)
    Σ_O |O| x_O = 200
  ```
  を満たす。HiGHS 0/1 MILPを各セル60秒上限で解いた。
  結果:
  ```
    class                  nvars   status       time_s   size/load/overlapY0
    A_inner_diag_a         232     limit        62.1     - (unknown)
    A_inner_diag_b         232     limit        62.1     - (unknown)
    B_pseudo               204     optimal       6.2     200 / {4:400} / 58
    C_outer                205     limit        62.5     - (unknown)
    D_class4               225     limit        63.1     - (unknown)
    p3_00                  140     optimal       8.9     200 / {4:400} / 57
    p3_01                  144     optimal       9.1     200 / {4:400} / 51
    p5_02                   80     optimal       7.2     200 / {4:400} / 56
    q7_211a                 64     infeasible    6.2     -
    q7_211b                 64     infeasible    6.4     -
    q7_22a                  58     infeasible    5.7     -
    q7_22b                  70     infeasible    7.2     -
    q7_4a                   58     infeasible    8.8     -
    q7_4b                   58     infeasible    7.6     -
  ```
  よって **少なくとも4つの素数位数群不変 m=4 cover が存在**。
  A,C,Dと位数7六類の全数分類は未完了（7は不変解なし、A/C/Dは時間切れ）。

  **(2) 独立検証** `verify_invariant_m4.py` は wplane 座標から400点・400直線を再構成。
  保存行列Mで各Cの全200直線を写すとCに戻る（g-不変）。Cは相異なる200等方直線、
  全400点荷重ちょうど4。dets・M^T J M=cJ・射影位数も再確認:
  B疑似 pord2 c1（行列位数4）、p3_00/p3_01 pord3 c1、p5_02 pord5 c1。

  **(3) 新射影軌道であることの厳密整数不変量**
  200直線の交差グラフ（交わる2直線を辺）は全4で24正則・2400辺・1600三角形、
  隣接ペアの共通近傍は常に2。非隣接ペアの共通近傍数ヒストグラム:
  ```
    cover      0    1     2     3     4     5     6   7  8
    B_pseudo 388 1816  4516  5628  3546  1216   336  44 10
    p3_00    382 2010  4194  5508  3777  1422   192  12  3
    p3_01    332 2061  4548  5221  3567  1389   316  57  9
    p5_02    295 1990  4905  5000  3365  1530   415   0  0
  ```
  Singer12個（およびそのGSp移送36個）には3型のプロファイルがある:
  ```
    rank8 {c00,c06,c07,c08}: 525 1325 5325 5175 3200 1600 350 0 0
    rank7 {c01,c02,c09,c10}: 500 1275 5675 4950 2950 1775 375 0 0
    rank6 {c03,c04,c05,c11}: 475 1400 5325 5175 3200 1525 400 0 0
  ```
  （round2の nonsinger README は「48個すべて同じ」と誤記したが、本実験で3型に訂正。）
  任意の射影コレーションは直線交差グラフを同型に移すのでヒストグラムを保存する。
  新4個はSinger3型のいずれとも異なり、互いにも全て異なる。よって少なくとも
  **4つの新射影軌道**。固有値近似でなく厳密整数カウントで判定。
  各CのY0重なりは58,57,51,56（含む/素ではない）。seed1重なり48,46,48,43、
  seed2重なり54,48,55,55（独立検証）。

  **(4) C も補集合 D も分割不能**
  C（200直線・荷重4）が2-coverに分割されるとは H⊂C 100直線で全点荷重2のもの。
  C,D=全400直線∖Cの各200直線（Dも荷重4、g-不変）について:
  - HiGHS 0/1 MILP 200 binaries・400等式Σ=2: C,D全8件 **INFEASIBLE**（各0.08–0.1s）。
  - CaDiCaL195 direct exactly-2-of-4 CNF（各点のC中4直線から2本）: 200変数・4000節、
    C,D全8件 **UNSAT**（各0.01s前後）。
  witness0・timeout0。したがって本項の新しいm4容器のどちら側からも、素な2-cover対は
  得られない。K3291のSinger非分割性は流用せず、新4個のC,Dを直接判定。

  **限界** 各クラス1解ずつの証人。新しい軌道がちょうど4つとは限らない。A,C,D不変m4や
  他解・位数7以外の非対称m4、固定Y0拡張の可否は未決。GSp写像で新4個が互いに
  移り合わないことはヒストグラム差で示されるが、全Aut軌道数は未分類。
---

## 要約

直線側 m=4 cover は Singer 12個とその GSp 移送だけではない。疑似対合、位数3の
2クラス、位数5の元にそれぞれ不変な m=4 cover を明示的に得た。4個は交差グラフの
非隣接共通近傍ヒストグラムが互いに異なり、既知 Singer 3型のどれとも異なるため、
少なくとも4つの新射影軌道である。各 C と補集合 D は HiGHS・CaDiCaL の両方で
分割不能。ただし A内部・外部・第4類不変の m4 や全分類、固定 Y0 の m=4 拡張は未決。

詳細・明示直線データ・検証は
[実験 README](../experiments/w37-symmetric-m4-covers-20261226/README.md)。
