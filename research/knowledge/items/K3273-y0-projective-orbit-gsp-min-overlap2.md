---
id: K3273
title: "K2903 の固定 2-cover Y0 を全等方直線へ移す PGL(4,7) 写像はちょうど GSp(4,7)（276,595,200 写像）で、重なり |Y0∩g(Y0)| の全分布は最小 2（PSp 内 32 写像・相異なる射影像 2 個）、0 と 1 は無し、外側 coset 最小 4、Stab 次数 16。固定 Y0 の射影像に素なものは無い（全 216 ツイスト検索 NONE、424,071,936 検査）。旧枠探索の最小 3 は正規化切片のみの値で全体最小ではなく、旧『PSp 最小 7』は標本不足。任意の非射影同値な 2-cover と固定 Y0 の m=4 拡張は未決のまま"
kind: computation
status: computed
topics: [geometry, verification, search-methods]
aliases:
- the valid projective 2-cover images of Y0 are exactly the GSp(4,7) orbit
- exhaustive overlap histogram of the fixed 2-cover Y0
- minimum overlap of a projective 2-cover image of Y0 is 2
- no projective image of Y0 is disjoint from Y0
- Stab_GSp(Y0) has order 16, not trivial
- canonical-lift frame search is not PGL-exhaustive
- M2 is a symplectic overlap-2 witness with shared lines {103,117}
relations:
- type: depends_on
  target: K2903
  note: "K2903 の線側 2-cover 明示解 dual_q7_m2.json（100 直線・各点 2 本）を固定 Y0 として使う。Y0 の同一性と 2-cover 性は独立検算で再確認した"
- type: related
  target: K2947
  note: "K2947 の固定 Y0 拡張問題のうち『Y0 の射影写像 g(Y0) を第 2 の 2-cover にすることは可能か』という部分を完全解決する。答えは不能で、しかも安定化群は自明でなく位数 16。K2947 のランダム PSp 34,000 個の観測最小 overlap 7 は標本不足で、全 PSp の真の最小は 2。任意の非射影同値 2-cover Z の存在・非存在は本項の範囲外で未決"
- type: related
  target: K3274
  note: "同じ固定 Y0 の m=4 拡張を別ルートから攻撃した結果。Singer 不変 4-cover 12 個はいずれも 2-cover に分割できず、既知の Singer 可約な入れ物は全て障害になる。本項は射影像の入れ物が無いことを示す。両結果とも任意の非射影同値 2-cover は排除しない"
- type: related
  target: K1717
  note: "K1717 は別の明示 2-cover を報告している。本項の『最小 2』は射影変換で Y0 から得られる像に限る。K1717 MIP witness と Y0 の重なりは正しい対応で 28 で、証明は本項の対象外"
- type: related
  target: K1708
  note: "Singer 不変 m=4 直線 cover の存在とは独立。本項の重なり最小 2 は Y0 の射影軌道に限った分布で、全 2-cover の分類ではない"
artifacts:
- path: research/experiments/w37-frame-pgl-orbit-20261225/README.md
  role: source
  note: "定義・正準リフト欠陥の監査・valid⇒GSp の証明・全重なり分布・証人・独立検算・限界・再現手順"
- path: research/experiments/w37-frame-pgl-orbit-20261225/tools/gsp_orbit_hist.c
  role: solver
  note: "クリーンルーム全数器。7,683,200 枠×36 有効ツイスト=276,595,200 の GSp 像を重複なく列挙し、h_Q^{-1}(Y0) と k(Y0) の 400-bit bitset 交差で重なり分布を算出。3 回同一（16/8 スレッド）"
- path: research/experiments/w37-frame-pgl-orbit-20261225/src/frame_full_prior.c
  role: solver
  note: "旧 frame_full.c の byte-identical コピー。自由な 1,963,296 枠の全 216 対角ツイスト 424,071,936 を検査し、固定 Y0 と素な射影像を NONE。2 回同一結果"
- path: research/experiments/w37-frame-pgl-orbit-20261225/tools/verify_independent.py
  role: verifier
  note: "標準ライブラリのみで座標から 400 点・400 等方直線・Y0 を再構成。overlap 2 全 32・3 全 256・4 全 1,792・100 全16 の写像を個別検証し、Stab 閉包・群位数・分布恒等式を確認。ALL INDEPENDENT CHECKS PASSED"
- path: research/experiments/w37-frame-pgl-orbit-20261225/output/gsp_orbit_histogram.txt
  role: certificate
  note: "GSp 全 276,595,200 写像の重なり全分布（全・PSp・外側 coset）。最小2は32、0/1は0、Stab次数は100の16"
- path: research/experiments/w37-frame-pgl-orbit-20261225/logs/independent_verify.log
  role: log
  note: "独立検算の全ログ。M2 の射影位数8・行列位数48、重複なし32+256+1792+16 写像の確認、全チェック PASS"
- path: research/experiments/w37-frame-pgl-orbit-20261225/logs/frame_full_run1.log
  role: log
  note: "全216ツイスト検索の実行ログ NONE tuples=1963296 twists=424071936"
- path: research/experiments/w37-frame-pgl-orbit-20261225/logs/gsp_orbit_hist_run1.log
  role: log
  note: "216 ツイスト分類（GSp∩T 36=PSp18+外側18、有効36も同一集合）、全フレーム symplectic 代表検査、WITNESS 行、TOTAL/HIST"
- path: research/experiments/w37-frame-pgl-orbit-20261225/MANIFEST.sha256
  role: manifest
  note: "監査ディレクトリ全 45 ファイルの SHA-256"
scope: "W(3,7) の K2903 固定 2-cover Y0（100 直線）の PGL(4,7) 射影像だけ。g(Y0) が全等方直線（自動的に 2-cover）になる写像の集合と、その重なり全分布、安定化群を有限計算で決める。任意の抽象 2-cover Z（Y0 と射影同値でないものを含む）の分類・存在、固定 Y0 と素な Z の存在、固定 Y0 の m=4 拡張可否は含まない。"
evidence: |
  **(1) セットアップ** q=7、V=F7^4、交代形式 <x,y>=x0y2−x2y0+x1y3−x3y1、
  J=[[0,0,1,0],[0,0,0,1],[6,0,0,0],[0,6,0,0]]。W(3,7) は 400 点・400 等方直線。
  Y0 は K2903 の 100 直線（各点ちょうど 2 本）。PSp(4,7)=Sp(4,7)/{±I} の位数は
  138,297,600、GSp(4,7)（g^T J g=cJ, c∈F7*）の射影像位数は 276,595,200。
  c が平方（c∈{1,2,4}）なら PSp、非平方（c∈{3,5,6}）なら外側 coset。

  **(2) 旧フレーム探索の欠陥（正準リフトのみ）**
  固定 4 点枠 P=(0,2,104,360)、枠辺 L0=0,L1=7,L2=16,L3=329 は全て Y0 に属し
  非退化。射影空間の順序付き 4 点枠の安定化群は対角トーラス T=P diag(1,la,lb,lc) P^{-1}
  で位数 6^3=216。従って枠 Q を固定しても PGL 写像は Q diag(c1..c4) P^{-1} の
  216 通り（全体スカラーを除く）ある。旧 frame_search.c / frame_min_overlap2.c は
  Q P^{-1} の 1 通りしか検査しておらず、NONE や min_overlap=3 は正規化切片のみ。
  旧出力は再現した: frame_search NONE cand=1,963,296 tested=1,963,296;
  frame_min_overlap2 cand=7,683,200 mappedok=1,413,160 min_overlap=3。
  後者の mappedok は全 1,413,160 が M^T J M=cJ を満たし、切片外は 0。全 PGL の
  有効写像は 276,595,200 個あり、切片最小 3 は全体最小ではない。

  **(3) valid ⇒ GSp（枠分解＋ツイスト表の有限計算）**
  4 辺が等方な順序付き枠 Q はちょうど q^4(q+1)^2(q^2+1)=7^4·8^2·50=7,683,200 個。
  各 Q に対し G=P^T J P, H=Q^T J Q とすれば、4 辺等方性から交互行列 G,H の非零成分は
  (0,3) と (1,2) のみで両方非零。mu=(1,1,G[1][2]/H[1][2],G[0][3]/H[0][3]) と置くと
  h_Q=Q diag(mu) P^{-1} は h_Q^T J h_Q=J を満たし P を Q に移す。全 7,683,200 枠で
  det/gram/inv/line の異常 0 を確認。T の 216 ツイストのうち、シンプレクティック相似
  になるのは 36 個（18 PSp + 18 外側）、Y0 を全等方直線へ移すものも同じ 36 個である。
  任意の有効 g∈PGL は Q=g(P)（候補枠）に対し g=h_Q T_λ と一意に書け、
  g(Y0) 等方 ⟺ h_Q は等方保存なので T_λ(Y0) 等方 ⟺ T_λ∈GSp。逆は自明。
  よって有効な射影写像の集合はちょうど GSp(4,7) の像である。

  **(4) 重なりの全数分布** GSp=⊔_Q h_Q K, K=GSp∩T（位数 36）と重複なしで分解し、
  |Y0∩h_Q k(Y0)|=|h_Q^{-1}(Y0)∩k(Y0)| を 400-bit bitset で全数計算。276,595,200
  写像の和は 6,914,880,000=25×276,595,200（平均 25）。主要値:
  ```
    overlap  全GSp    PSp     外側GSp
      2        32      32         0
      3       256     256         0
      4     1,792     896       896
      5     3,072   1,024     2,048
      6     9,024   4,352     4,672
     68        16       0        16
     76        32      32         0
    100        16      16         0
  ```
  全分布は全 0..100 のうち上記および README 表の値のみ。0 と 1 は無し、60..67,
  69..75,77..99 も 0。最小は 2、全 32 写像が PSp にあり、相異なる射影像は 2 個
  （各 16 代表）。外側 coset の最小は 4（896 写像）。全数は 16 の倍数。

  **(5) 安定化群と軌道** 重なり 100 は 16 写像、すなわち Stab_GSp(Y0)=16（全て PSp）。
  射影位数は 1:1, 2:9, 4:2, 8:4 で閉包を独立確認。GSp 軌道の相異なる像は
  276,595,200/16=17,287,200、PSp 軌道と外側軌道が各 8,643,600。旧正規化切片の
  hist[100]=1 は『切片内の固定写像が恒等のみ』しか意味せず、PGL 安定化群の自明性
  ではない。従って K2947 の 1,000 個ランダムの 0 安定化ヒットも珍しくない
  （期待値 16/138,297,600×1,000≈0.00012）。

  **(6) 素な射影像は存在しない** 素な像があれば枠辺 L0..L3 の像は Y0 外の等方 4 辺を
  つくる自由枠 Q。その全 216 ツイストを検査する frame_full で
  `frame p1=0 p2=2 p3=104 p4=360 L0=0 L1=7 L2=16 L3=329`
  `NONE tuples=1963296 twists=424071936`
  （1,963,296×216=424,071,936、2 回で stdout・結果 byte-identical）。
  独立ヒストグラムの overlap 0 が 0 とも整合。よって固定 Y0 の全 PGL 射影像の
  うち Y0 と素なものは存在しない。これは全 424,071,936 ツイストの有限計算。

  **(7) 明示証人と独立検算**
  - 新最小 overlap 2: M2=[[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]。
    det M2=4、M2^T J M2=2J（c=2 平方 → PSp）、射影位数 8、行列位数 48
    （M2^8=5I）。100 直線は相異なる全等方直線で 2-cover、重なりは素な {103,117}。
  - 旧切片最良 M3=[[3,4,0,1],[3,4,6,0],[3,3,0,1],[4,4,6,0]] は det1、M3^T J M3=J、
    行列位数 8・射影位数 4（M3^4=−I）。overlap 3、共有 {117,137,302} は相互に素。
    overlap 3 の相異なる像は 16 個（256 写像）、全て PSp で共有三つ組は全て相互素。
  - 外側最小 overlap 4 例 M4=[[4,0,6,1],[4,4,0,0],[4,4,6,1],[5,1,6,0]]:
    det2、M4^T J M4=3J（c=3 非平方）、射影位数14、行列位数84、重なり4。
  - 独立 Python 検算は座標から 400 点・400 等方直線を再構成し、overlap 2 の全 32、
    3 の全 256、4 の全 1,792、100 の全 16 写像を個別に検証、Stab の積閉包と群位数
    恒等式を確認し ALL INDEPENDENT CHECKS PASSED。全 400-bit histogram 本体は C の
    有限全数計算で、Python は境界証人と集計恒等式を独立検算する。
  - 旧 C の GF(7) 演算・枠選択・幾何添字は正しく、欠陥は 216 ツイスト欠落のみ。
    全 7,683,200 枠で det 異常 0、重複・欠落なし。

  **限界** これは固定 Y0 の射影像についての全数有限計算であり、Y0 と射影同値でない
  任意の 2-cover Z が Y0 と素に存在するか、固定 Y0 が m=4 に拡張するかは決めない。
  また全 2-cover の分類でもない。K2947 の未決部分はこの射影像部分を除いて依然開いている。
---

## 何が新しく、何が未解決か

旧 `frame_search.c` / `frame_min_overlap2.c` は 4 点枠の **正準リフト1個だけ** を
検査していたため、`NONE` と「最小 overlap 3」は全 PGL 像の主張ではなかった。
枠あたり 216 対角ツイストの有限全数表で、有効写像がちょうど `GSp(4,7)` の
**276,595,200** 写像であることを示し、その全軌道の重なり分布を計算した。
結果は最小 **2**（PSp 内32写像、相異なる像2個）、0/1なし、外側最小4、
安定化群位数16。旧 `min_overlap=3` は正規化切片の値、旧ランダム最小7は標本不足。
純粋な射影像の入れ物は全て障害になるが、任意の非射影同値 2-cover は未解決。

詳細・再現・証人は [実験 README](../experiments/w37-frame-pgl-orbit-20261225/README.md)。
