# log: 固定 Y0 の射影軌道・Singer 不変 4-cover 非分割・overlap-2 近傍排除 — 2026-12-26 02:00–03:10 JST

## 発端と環境

- 作業開始時、local main は origin/main より 517 commits 遅れ、未追跡だった
  w37 フレーム探索（frame_search.c / frame_min_overlap2.c / frame_full.c 等）と
  n11 CSV の CRLF 差分が残っていた。追跡 2 CSV は改行だけの差分だったため
  HEAD bytes に復元し、local skip-worktree で隔離（内容は不変更）。
- main を fast-forward し、最新 K3203–K3272 と並走 n11/oddq/emxen を確認。
  本 session の新規 K は当初 K3273–K3275 として push したが、直後に別レーンが
  K3273（aut4n）・K3274（botheven-aut）を公開し、K3275 も hnfull が予定していた。
  AGENTS の再採番規約に従い自分の3項目を **K3290–K3292** へ移し、自分の relation・
  log・README 参照だけを更新した（先方の K 項目・参照は不変更。旧番号は git 履歴に残る）。
- 旧 w37 フレーム出力は「NONE / min overlap 3」だったが、監査で正準リフト
  1 個だけを調べる欠陥が判明。旧ファイルは新監査ディレクトリへ正準コピー後、
  不要な untracked probe / exe を掃除した。

## 外部モデル（opencode CLI）探索

- Muse (`opencode/muse-ember-1.1-free#max`, exit0 355s + critique155s) が
  正準リフト欠陥を最初に指摘。枠固定群は位数216、旧コードは QP^{-1} の1個だけ。
  この指摘を lead が独立確認し、auditor が全数再計算へ。Muse の初回
  「level2 が一様疑似モーメントを排除」は誤りで、自分で撤回。実計算の
  行ローカル SA2-LP は feasible（全300 x 分数、9.258s）、cross-row は
  90s timeout で inconclusive。よって SA2 は証明に使わない。
- DeepSeek (`opencode/deepseek-v4.1-flash-free#max`, round1 exit0 571s,
  round3 exit0 359s) は Q9.1 への7+3提案。多くは既知/再符号化。P1 パイロット
  (60s) は二次緩和の even sector V0 で generic Jacobian rank172=175−3、
  V0 が滑らかな3次元成分という小構造補題。Q9.1 には届かない。F7 Boolean
  理想の Reynolds 不変 Macaulay membership は低次数の可能性が低く未実行。
- 生出力・パイロット・評価は `w37-y0-ai-scouting-20261226/` に保存。
  DeepSeek の round2 hostile critique 呼び出しは transport ETIMEDOUT で失敗し、
  批評は subagent 自身による。Muse の他2-cover重なり初期20は添字取違えで
  撤回、正しくは28。

## 1. 固定 Y0 の射影軌道（K3290, auditor）

- Y0 K2903 の 100 直線 2-cover。P=(0,2,104,360)、枠辺 {0,7,16,329}⊂Y0。
- 旧 frame_search.c / frame_min_overlap2.c は各枠 Q で M=QP^{-1} の1個だけ。
  真の PGL リフトは Q diag(c1..c4)P^{-1} の216通り。旧 NONE と min3 は
  正規化切片の値。旧 frame_min_overlap2 の mappedok=1,413,160 は全て GSp、
  外側0、重なり最小3（切片内）。全数最小ではない。
- 全7,683,200 候補枠に symplectic 代表 h_Q が存在（G=PTJP,H=QTJQ,
  mu=(1,1,G12/H12,G03/H03)、全枠で異常0）。T の216ツイスト中 GSp は36
  （18 PSp+18 外側）、Y0 を等方直線へ移すのも同じ36。任意の有効 g は
  h_Q T_lambda なので有効⇔GSp。有効写像=GSp 276,595,200、相異なる像
  17,287,200（PSp と外側が各8,643,600）。
- 全 histogram は平均25、最小は **2**。overlap2 は32写像全て PSp、相異なる
  像2個。overlap3 は256写像、外側最小4（896）。0/1なし、100は16。
  Stab は位数16（全PSp、位数分布1:1,2:9,4:2,8:4）。旧「Stab自明」推論は
  切片 hist[100]=1 の誤読。旧ランダム PSp 最小7は標本不足。
- 新 overlap2 witness M2=[[6,1,6,1],[1,1,0,0],[0,4,4,3],[0,4,6,3]]。
  M2^T J M2=2J、射影位数8、行列位数48（M2^8=5I）。Z∩Y0={103,117} 素。
  旧 overlap3 M3 は有効だが16個の overlap3 像の一つ。M3^T J M3=J、
  行列位数8・射影位数4。
- 素な射影像: 自由枠1,963,296×216=424,071,936 を全検査し NONE。
  独立 histogram の overlap0=0 と整合。auditor の frame_full 2回再現と
  独立 Python 検証（全32+256+1792+16 境界証人、Stab閉包、群位数）PASS。
- 重要: これは射影像だけ。任意の抽象 2-cover Z は排除しない。

## 2. Singer 不変直線側 m=4 cover（K3291, singer-split）

- K1708 の5類 a=1,2,3,6,9 を再生成。全類で J・点/直線/軌道/N が同一、
  g2=g1² 等、同じ巡回部分群 S=<g1>。60 labeled covers は同じ12線集合に重複。
- 12個は各200直線、荷重 {4:400}。分割テスト:
  C の S 軌道8本から任意の2-cover H⊂C の軌道別本数 u∈{0..25}^8 を取ると
  M u=50·1（M は16×8）。有理解空間は rank8(4個)/7(4個)/6(4個)で、
  全12で少なくとも1座標が恒等的に25/2に固定され整数不能。H の S 不変性を
  仮定しない厳密証明。HiGHS 生200 binary/400 eq も12/12 INFEASIBLE。
- 相互交差 {0:6,25:6,100:48,175:6}、素な6対は補集合ペアのみ。
  Y0 との交差 [46..54]、seed1 41–59、seed2 35–65、含む/素は0。
  Y0,seed1,seed2 の S 像25個ずつ、625 ordered pairs で素な対0。
  S 不変 spread は一意([3,15])、各 cover と25交差。独立 483 PASS。
- 注意: 12個はこの S に不変な cover。非 S 不変 4-cover は対象外。
  K1708 のクラス別12は同じ S の生成元なので重複する、という clarify を追加。

## 3. overlap-2 近傍の厳密排除（K3292, near-repair）

- Zfree=M2(Y0)\Y0: 98自由直線、荷重 {1:16,2:384}。D16点は2本の素な
  共有直線 {103,117} の和集合。U202本のうち D に2点乗るのは8本
  [5,19,99,114,185,235,328,378] で D を8ペアに分割、その他64本が1点。
  Zfree は D に1点乗る16本と0点82本。
- r=|R| 削除、a=|A| 追加なら a=r+2、編集数2r+2（偶数）。
  Σ_D A_p=16+Σ_D R_p≥16 かつ各 A は D に≤2点なので 2(r+2)≥16→r≥6。
  r=6 は A が上8本に強制、D外48点支持に Zfree 直線が1本も入らず不能。
- 境界 SAT: 300直線変数、400点 exactly-2-of-6 10,400節、編集300 literal の
  AtMost(K) totalizer。K=14,16,...,40 全14件 UNSAT、CaDiCaL195 DRAT を
  drat-trim が全件 s VERIFIED。従って disjoint 2-cover はこの seed から
  距離42以上（r≥20,a≥22）。生 proof は K40で124,000,893 bytes、commitせず
  SHA256を proof_summary.jsonl に記録。K42 442.1s / K44 733.4s は
  証明なし UNSAT 観測で定理に含めない。
- Lead の overlap3/2 tabu は1M–数M反復で cost24/16から改善せず。局所探索の
  非発見は証拠にせず、上記 DRAT 証明付き SAT を採用。

## 判断・教訓

1. モデルの監査提案を鵜呑みにせず必ず独立確認したところ、Muse の枠欠陥が
   本物で旧記録の最小値・NONE の主張を正せた。一方 Muse の level2 主張は
   偽で、実計算で撤回させた。DeepSeek 提案は大半が既知で、Q9.1 は前進しない。
2. 全数 histogram は「最小 overlap7」を 2 に更新し、Stab 次数16を発見。
   切片の hist[100]=1 から全体の自明性を推論してはいけない。
3. 良い seed（残欠損16）でも基本 tabu は改善せず、境界付き SAT+DRAT が
   近傍を確実に閉じた。証明書と SHA256を残し、大きな生ファイルは削除。
4. 未決は「任意の非射影同値 2-cover Z が Y0 と素に存在するか」＝固定 Y0 の
   m=4 拡張。既知の入れ物候補（射影像・S 不変 cover）と近傍はすべて排除した。
   次は非 S 不変 4-cover の生成・分類、または任意 2-cover の大域分類が必要。
