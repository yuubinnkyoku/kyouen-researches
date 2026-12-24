# width86-87-p34-p36-level18-19-20261224

**P(86) = 34・P(87) = 36** の完全決定キット。claim 1120z/1145z（2026-12-16・
research/log/2026-12-16-width86-87-p34-claim-1120z.md・同 width87-L19-claim-1145z.md）
で宣言された w=86/87 掃引を、環境リセットによる 8 日間の未出版状態の後に完了・出版する。
K2520 が残した「level 18 の復活点は w > 85 のどこか」を **ちょうど 87** に特定し、
固定幅 P(w) 表（results/fixed-width/pw_circle_point_max.csv）を w=87 まで拡張する。

## 主結果

- **P(86) = 34**（w=86・連続整数行・全 m ≥ 1・標準整数格子・単一円の格子点数の最大）。
  - 下界（無条件）: 11050 円 (2x−105)²+(2y−105)²=11050 の 83 行窓（17 二重行・34 点・
    K0791/K0817/K2520 と同一 witness）は 86 行窓に載る → P(86) ≥ 34。
  - 上界: w=86 で **level 18 全滅**（全 3,300 maximal mask・leaves=0・生残0・
    totalNodes 2,610,785,481・528 chunks・capEsc 82・uniqueMasks 3,437）。
    行数 ≥ 18 の候補行集合なし ⟹ 行数 ≤ 17 ⟹ 点数 ≤ 34。
- **P(87) = 36**（等号付き・新規値・P(w) 表のジャンプ 34 → 36）。
  - 下界（無条件）: 11050 円の 87 行窓への 2 配置（36 点・18 二重行・witness87_check.mjs
    で機械検証・下記）→ P(87) ≥ 36。
  - 上界: w=87 で **level 19 全滅**（全 3,300 maximal mask・leaves=0・生残0・
    totalNodes 1,848,828,145・364 chunks・capEsc 59・uniqueMasks 3,384・
    run1/run2 state byte-identical〔elapsedMs 除く〕）。
    行数 ≥ 19 の候補行集合なし ⟹ 行数 ≤ 18 ⟹ 点数 ≤ 36。
- **level 18 の復活点はちょうど 87**: w=84/85/86 は level 18 全滅（K2497/K2520/本キット）・
  w=87 では level 18 掃引に生残 2 件（両方とも 11050 円の実配置・偽陽性ゼロ）。
  11050 円は 18 二重行を載せるのに最小 87 行窓を要する（直置 x∈[0,86] と
  平行移動版 x∈[19,105]−19 の 2 配置・行集合は互いに鏡映 S2 = 86−S1）。
- 帰結（K2482 行剥ぎ帰納・全称）: P(n) ≤ P(86) + 2(n−86) = **2n−138（n ≥ 86）**。
  M(n) への帰結（M(137)=137 等）は K2533 が M(n)=n を全 n ≥ 17 で全称確定済みのため
  本項では主張しない（従属するだけ）。

## w=87 L=18 生残 2 件の witness（witness87_check.mjs・整数演算のみ・3回 byte-identical）

掃引は行集合しか検出しないため、生残の幾何学的正体を独立に機械検証した
（sha256 b415636e…・`output/witness87_check.json`）:

- **S1（直置）** = [0,1,5,6,9,12,19,23,28,30,42,50,55,63,75,77,82,86]:
  円 C1: (2x−105)²+(2y−105)²=11050（48 格子点）の x∈[0,86] 制限は 36 点・18 行・
  各行ちょうど 2 点で、行集合は S1 に一致。
- **S2（平行移動版）** = [0,4,9,11,23,31,36,44,56,58,63,67,74,77,80,81,85,86]:
  C1 の x∈[19,105] 部分（36 点・18 行）を (x,y)→(x−19,y−19) 平行移動した配置は
  円 (2x−67)²+(2y−67)²=11050 を満たし、行集合は S2 に一致。等価な鏡映表示は
  x→86−x 鏡映円 (2x−67)²+(2y−105)²=11050。claim 1145z の表記 (2x−105)²+(2y−67)²=11050
  は x 並進前（行 19..105 側）の円で、y→86−y 鏡映で C1 と一致し行集合は同じ S2+19。
- **鏡映関係**: S2 = {86−r : r∈S1}（窓鏡映・機械検証済み）。
- **生残条件の交叉検証**: 掃引の rowMask 式（出版 width_sweep_L.mjs と同一式）で
  各素数 m∈{19,23,7,29,43,47} の AND が非零（S1・S2 とも全法 alive）に加え、
  実円の mod パラメータ（C1: a=v²−4w=25・u=4·(−105)=−420 / 第2配置の円:
  a=6561・u=−268）が全行で live ビット（判別式 Δ(i)=a−4i²−u·i が QR mod m）。
  掃引生残 = 実在円の配置のみ（偽陽性ゼロ）。
- 生残行集合の独立再導出: state は生残の行集合を保存しないため、
  width_sweep_dump.mjs（出版掃引機 + 生残集合の永続化 + from 上書き・探索順序・
  ノード計数は出版版と完全同一）で生残出現 2 領域（マスク 0..879・2967..3299）を
  再走査し、chunk 進行が完走 state と要素単位で完全一致することを確認した上で
  行集合を再導出した（`output/dump_region_compare.json`）。

## (A) 会計前提の L=19 での w=85..87 有効性（機械検証）

`scripts/g0_accounting_L19.mjs`（出版 g0_accounting_L18.mjs〔sha256 757101306…〕の
最小パッチ版・差分はスクリプト冒頭に開示: L=18 専用制御 l18_sweep_vs_direct を
coefOf[5] 存在時のみ実行。L=19 では g5 最大類サイズ ceil(87/5)=18 < 19 で自明扱い
となり coefOf から除外されるため旧制御は crash する。会計本体・意味論は一切不変）。
`node g0_accounting_L19.mjs 19 85 87` を 3 回実行し byte-identical
（sha256 d872c830…・`output/acct_L19.json`）:

- **w=85/86/87 とも valid**: g2 cm=10 (bestM 64)・g3 cm=17 (bestM 31)・g4 cm=6 (bestM 32)
  で全て 19 未満。g5/g6 は類サイズ < 19 で自明（除外・記録付き）。
- classMax は L 非依存なので L=18 出版値（acct_L18.json・width85 キット）と完全一致。
- 制御: base18 値（w36: 6/8・w42: 7/10・w48: 7/11・w64: 8/13）完全再現・
  sweep ≡ direct（8/8・16/16）・g3 size29 失敗 witness cm=17・bestM=31・(a,u)=(0,1)
  は出版値と完全一致。

## 実行方式・検証

- 治具: `scripts/width_sweep_L.mjs` は width85 キット出版版そのもの
  （sha256 88e198c7…・width84 MANIFEST 一致・byte-unmodified）。
- **w=86/w=87 L=18 は独立再実行 2 回目に相当**: 2026-12-16 のリセット前実行
  （claim 1145z に記録・state は喪失）と本セッションの再実行が全集計値で完全一致
  （w=86: 2,610,785,481 nodes/528 chunks/capEsc 82/uniqueMasks 3,437/生残0・
  w=87: 3,113,985,481/636/97/3,447/leaves=2・`output/run_compare_w86_L18.json`・
  `output/run_compare_w87_L18.json`）。決定的掃引なので一致は独立再現の検証になる。
- **w=87 L=19 は run1/run2 同一セッションで state byte-identical**（elapsedMs 除く・
  chunks 配列は要素単位で完全一致・`output/run_compare_w87_L19.json`）。
- 呼び出し: `node width_sweep_L.mjs <W> 1000000000 240 <L>`（冪等再開・
  nodeBudget 1e9・240s デッドライン・w=86 は 3 呼び出し・w=87 L=18 は 4 呼び出し・
  w=87 L=19 は 2 呼び出し/実行）。

## 規約・限界

- branch/PR なし・main 直接反映。11×11 空盤 UNKNOWN 不変・verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- 総ノード数はチャンクプロトコル依存（K0804/K2497/K2520 と同一の注意）。
- 標準整数格子限定。任意間隔平行行には主張しない。
- 上界の継承前提は K2497/K2520 と同一（新しい前提は導入しない）:
  (A) 2α∈ℤ 円は classMax 会計（L=18 は出版 acct_L18.json・L=19 は本キット acct_L19.json
  で w=85..87 機械検証済み）・(B) 99-coprime all-single 円は係数4マスク被覆、で無条件。
  (C) 残る未被覆類は P = 行数なので P(86) > 34 には 86 行窓への 35 単点行の密集が、
  P(87) > 36 には 37 単点行の密集が必要（K2496 で明示化された継承前提）。
- w=88 以降は g3 類サイズ 30..38 の L=18/19 会計が未検証（K0800 joint 会計の
  L=18/19 版が別課題・claim 1120z と同じく本キットの対象は w=86/87 のみ）。
- P(86)=34・P(87)=36 は有限機械掃引（level 18/19 全滅）と既証 witness の組み合わせに
  よる proved-exact 主張で、証明構造・前提は K2497/K2520 の P(84)/P(85) と同一。

## ファイル

- `scripts/width_sweep_L.mjs` — 掃引機（width85 出版版そのもの・sha256 88e198c7…）
- `scripts/g0_accounting_L18.mjs` — K0797 会計の L パラメータ化派生（width85 出版版そのもの・sha256 757101306…）
- `scripts/g0_accounting_L19.mjs` — 同・L=19 実行用最小パッチ版（差分開示つき）
- `scripts/witness87_check.mjs` — w=87 生残 2 件の witness 機械検証（整数演算のみ）
- `scripts/width_sweep_dump.mjs` — 生残行集合再導出用ダンパー（出版掃引機 + 生残永続化 + from 上書き）
- `output/state_w86_L18.json` — w=86 L=18 完走状態（全滅）
- `output/state_w87_L18.json` — w=87 L=18 完走状態（生残 2 件）
- `output/state_w87_L19.json` — w=87 L=19 完走状態（全滅・run2）
- `output/state_w87_L19_run1.json` — w=87 L=19 run1 完走状態（byte-identity 比較用）
- `output/acct_L19.json` — L=19 会計 w=85..87 完走出力（3回 byte-identical の run1）
- `output/witness87_check.json` — witness 検証出力（3回 byte-identical の run1）
- `output/run_compare_w86_L18.json` — リセット前記録値 vs 再実行の一致記録
- `output/run_compare_w87_L18.json` — 同（w=87・生残行集合の再導出つき）
- `output/run_compare_w87_L19.json` — run1/run2 byte-identity 記録
- `output/dump_region_compare.json` — 生残再導出の領域再走査の chunk 一致記録
- `MANIFEST-sha256` — 各ファイルの sha256（MANIFEST 自身を除く）
