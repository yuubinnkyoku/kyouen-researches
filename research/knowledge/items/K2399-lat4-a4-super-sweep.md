---
id: K2399
title: "A4/A4*親のsuperlattice完全族掃引 LAT4-A4-SUPER-SWEEP: index m∈{2,3,4,5}・各親366格子・計732格子のach(L)完全census——{11,13,14,15}は両族で不実現（Z4/D4族と併せ1464格子で不実現・rank-4 openは不変）・両族のach union={2,…,10,12}で16は族内不実現（Z4/D4族との顕著な差異）・10∈ach(4)はA4-m4の45格子+A4*-m5の6格子に族内witness（c=(17,−23,17,−3,−8)/40・R²=59/80・on-set 10）・7∈ach(4)に族内witness 160格子（A4-m3c-00: c=(14,−31,14,9,−6)/45・R²=98/135）・新Delaunay胞型4種（(6,15,18,9)・(8,18,17,7)・(9,20,18,7)・(9,24,24,9)）・アンカーA4*=A4-m5c-100がK2393のA4s行と完全一致・K2395全732行を独立再実装でper-lattice検証732/732一致（半出版kitの再現性ギャップを閉鎖）・K2393 repro12（窓修正・D4G訂正行ach={2,4,8,16}含む）再現"
kind: computation
status: computed
topics: [geometry, multiplayer, variants, verification]
aliases: [LAT4-A4-SUPER-SWEEP, A4-SUPERLATTICE-FAMILY, A4S-SUPERLATTICE-FAMILY, R4-OPEN-NEGATIVE-CENSUS, ACH-10-SUPERLATTICE-WITNESS, A4-ANCHOR-CONSISTENCY]
relations:
  - {type: extends, target: K2395, note: "K2395のsuperlattice族掃引（Z4/D4親・index m∈{2,3,4,5}・S1完全性）をA4/A4*親へ拡張: 同一のS1対応・同一の列挙規約（cyclic=位数m要素のlex-min正準生成子・m=4はKlein=非零lex順2位・cyclic先の全体連番・K2395の命名と全732行で照合確認）で各親366格子・計732新格子のach(L)を完全census"}
  - {type: verifies, target: K2395, note: "K2395出版の全732行（lattices-m234.csv・lattices-m5.csv）を本kitの独立再実装（部分群列挙・superlattice構成・Voronoi成長censusまで独立・窓修正済み）でper-lattice照合: ach・f_vector・rho2・detGram・relevant_count・cstar・cell_typesが732/732一致・集計ハードチェック（ach_union・value_hits・cstar-all）一致・出版witness例（7/9）の窓内再検証（on-set size・min==R²・R²=|c|²/(2m)²規約）一致。K2395はscript・README・MANIFEST・item未出版の半出版状態（outputのみ）であり、本検証により出版データの正しさは二重に裏付けられた"}
  - {type: extends, target: K2393, note: "K2393次課題(a)（superlattice族の系統掃引によるopen値探索）をA4/A4*親へ実施。窓修正（c*=2D·num/den）後のK2393 kit 12格子を再現（D4G訂正行ach={2,4,8,16}を含む全行一致・preskipの結果同値性もrepro12+cross732で実証）"}
  - {type: related, target: K2391, note: "7∈ach(4)のwitnessルートにsuperlattice族内の第3ルート群を追加: A4-m3（10格子）・A4-m4（70）・A4-m5（70）・A4*-m4（10）の計160格子が7を達成（例: A4-m3c-00・gens=(0,0,0,1)・c=(14,−31,14,9,−6)/45・R²=98/135・on-set 7点）。ascent（K2391）・RND2の7頂点胞（K2393）と独立"}
artifacts:
  - {path: research/experiments/lat4-a4-super-sweep-1202z-20261215/scripts/lat4_a4_super_sweep.js, role: verifier, note: "純JS・依存なし・全積2^52ガード・決定論的LCG・sha256自己検査・L1-L4認証（K2393と同一枠組）+resumable sweep/assemble driver（サンドボックスのbash呼び出し300秒上限とバックグラウンドプロセス殺しに対処: 格子単位の追記型results.jsonlとassemble時の全行再検証・チャンク境界で認証喪失なし）"}
  - {path: research/experiments/lat4-a4-super-sweep-1202z-20261215/output/a4super-log.json, role: data, note: "checks=7485 failures=0（assemble時・チャンク内認証は全行item_check_failures=0で別途保証）・repro12・K2395 cross集計・A4/A4*族per-m集計・value_hits・anchor・witness例（k=7,9,10,12）・3回byte-identical（sha256 9cff4f55e2eebfef428193b625e3fa57f9446a8d4f77d0fd1e7117718587b6c8）"}
  - {path: research/experiments/lat4-a4-super-sweep-1202z-20261215/output/lattices-a4.csv, role: data, note: "A4親366格子のper-lattice行（K2395 CSVと同一カラム構成）"}
  - {path: research/experiments/lat4-a4-super-sweep-1202z-20261215/output/lattices-a4s.csv, role: data, note: "A4*親366格子のper-lattice行"}
  - {path: research/experiments/lat4-a4-super-sweep-1202z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# A4/A4\*親のsuperlattice完全族掃引 (LAT4-A4-SUPER-SWEEP)

K2395がZ4/D4親のindex m∈{2,3,4,5} superlattice全732格子を掃引し
{11,13,14,15}（と10）の族内不実現を確認したのを受け、**残る2つの
古典親 A4 と A4\*** の同一の族掃引を実施した（A4は10頂点超単体胞
Δ(2,5)を持つ最大非積の代表・A4\*は全胞正単体の対照）。各親につき
m∈{2,3,4,5} の**全** superlattice（S1対応: index mのsuperlattice ↔
(Z/m)^4の位数m部分群。位数m部分群の個数は閉形式で検証:
m=2は15・m=3は(3⁴−1)/2=40・m=5は(5⁴−1)/4=156・m=4は
cyclic 240/φ(4)=120 + Klein（F_2^4の2次元部分空間）35 = 155で
index-4 HNF計数と一致）をcensusした。**732新格子**（各親366）。

## census結果（各格子のach(L)はL1-L4認証付き・kit機械検証・3回byte-identical）

| 親 | m | 格子数 | 族内ach union | 特記事項 |
|---|---|---|---|---|
| A4 | 2 | 15 | {2,3,4,5,6,8,9,12} | 12は10格子・9は5格子 |
| A4 | 3 | 40 | {2,3,4,5,6,7,9} | **7を10格子が達成**・9頂点胞(9,24,24,9)×18が出現 |
| A4 | 4 | 155 | {2,3,4,5,6,7,8,9,10,12} | **10を45格子が達成**・7は70格子 |
| A4 | 5 | 156 | {2,3,4,5,6,7,8,9} | アンカーA4\*=A4-m5c-100（gens (1,2,3,4)） |
| A4\* | 2 | 15 | {2,3,4,5,6,8} | |
| A4\* | 3 | 40 | {2,3,4,5,6,9} | |
| A4\* | 4 | 155 | {2,3,4,5,6,7,8,12} | 7は10格子（全てKlein） |
| A4\* | 5 | 156 | {2,3,4,5,6,10} | **10を6格子が達成** |

## 主要結果

1. **{11,13,14,15}は両族で不実現（732格子）**: K2395のZ4/D4族
   （732格子）と併せると、**4親×index≤5の1464 superlatticeの
   有限完全censusでopen値{11,13,14,15}は一つも実現しない**。
   rank-4 openは{11,13,14,15}のまま（各格子のachは全称だが、
   族の掃引結果は有限censusでありrank-4全体の全称定理ではない）。
2. **両族のach union = {2,3,4,5,6,7,8,9,10,12}（A4とA4\*で完全に
   一致）・16は族内不実現**: Z4/D4族は16を達成した（Z4-m4系等）の
   と対照的。A4/A4\*族ではPARITY上界16に届く格子が存在しない。
   16の達成には親の2-torsion構造（Z4/D4系の偶数和条件の破れ）が
   本質的に関わる観察（定理化は未実施・開示）。
3. **10∈ach(4)の族内witness**: A4-m4の45格子とA4\*-m5の6格子が
   10を達成。witness例: A4-m4c-03（gens (0,0,1,2)）で
   c=(17,−23,17,−3,−8)/40・R²=59/80・on-set 10点（真のL座標・
   R²=|c|²・on-setは分母scaleのambient整数ベクトルとしてJSONに格納）。
   K2393のA4超単体witness・ZPYRに次ぐ第3の構造ルート。
4. **7∈ach(4)の族内witness 160格子**: A4-m3c-00（gens (0,0,0,1)）で
   c=(14,−31,14,9,−6)/45・R²=98/135・on-set 7点。ascent（K2391）・
   RND2の7頂点胞（K2393）に次ぐ独立ルート群で、7∈ach(4)は
   3構造ルート（ascent・隣接胞・superlattice族）で安定。
5. **新Delaunay胞型4種**: K2393（12格子）・K2395（732格子）の
   胞型inventoryに無い (6,15,18,9)・(8,18,17,7)・(9,20,18,7)・
   (9,24,24,9) が出現（(9,24,24,9)はA4-m3の9頂点胞×18等）。
   rank-4 Delaunay胞の組合せ型の実現集合は依然スパースにしか
   探索されていない（観察）。
6. **アンカー整合（ハードチェック）**: A4\*自身がA4親のm=5 cyclic
   部分群⟨(1,2,3,4)⟩として族内に現れ（A4-m5c-100）、
   ach={2,3,4,5}・f=(120,240,150,30)・rho2=2/5・detGram=1/5・
   全胞(5,10,10,5)×120はK2393のA4s行と完全一致。A4\*親の
   superlattice構成（scale=5の整数実現）とA4親からの到達が
   同一格子を与えることを機械検証した。
7. **K2395全732行の独立検証（732/732一致）**: 部分群列挙から
   superlattice構成・censusまで本kitの独立実装で再計算し、
   出版CSVの全行（ach・f_vector・rho2・detGram・relevant_count・
   cstar・cell_types）と照合。集計（ach_union
   ={2,3,4,5,6,7,8,9,12,16}(m234)/{2,3,4,5,6,8,9,12,16}(m5)・
   value_hits・cstar-all）も一致。出版witness例の窓内再検証も
   一致。K2395はscript・item未出版の半出版状態のため、本検証が
   同データの初の完全な独立確認となる。
8. **K2393 repro12再現（窓修正）**: 修正窓（c\*=2D·num/den）で
   K2393 kitの12格子を再現、D4G訂正行ach={2,4,8,16}を含む全行が
   一致。verticesOfのrank<3 preskip（高速化のみ・結果同値）の
   同値性もrepro12+cross732で実証。

## スコープの区別（重要）

- 各格子のach(L)はL1-L4認証により**その格子上で全称**。
- 族の完全性はS1+部分群計数（閉形式・ハードチェック）により
  **各親×各mの族としては全称**（取りこぼしなし）。
- ただし「{11,13,14,15}∉族」という結果は**有限censusであり
  rank-4全体についての全称定理ではない**: 親をA4/A4\*とし
  index≤5に限った範囲の主張。11×11空盤はUNKNOWN（不変）。
- verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。

## grade と次課題

- grade: L1-L4はK2393と同一の手証明枠組（本itemでは再証明しない）。
  census・照合・集計はkit機械検証（checks=7485 failures=0・
  3回byte-identical・results.jsonl sha256
  67c23ab58fea6b34013bcb1003f3da9e8f2cbce0df7f2df654089a44b062c16b・
  stderr空・決定論的LCG・全積2^52ガード・sha256自己検査）。
  サンドボックス制約（bash呼び出し300秒上限・バックグラウンド
  プロセス生存不可）に対するresumable driverの設計はREADME開示。
- 次課題:
  (a) **open値探索の次の族**: 残る古典親はA2A2・Z2A2・ZA3・ZPYR系
      （分解可能系はPRODUCT-ACHで予測可能なため情報価値低いが
      ZPYRは非積）。またはindex m=6（(Z/6)^4の位数6部分群は全て
      cyclic・個数1200/φ(6)=600/親で、コストはm=5の約4倍）や
      m=8・compositeの掃引、D4Gのような小indexの「G族」
      （D4+Z(¼⁴)型cosetの一般化）が候補。
  (b) **10-witnessの構造**: A4-m4の10-witnessのon-set胞の組合せ型
      （新胞型(9,24,24,9)等との関係）と、A4のΔ(2,5)超単体胞との
      関係の解明。
  (c) **L-type接続（K2393次課題(b)と共通）**: A4/A4\*族のL-type
      分布（2226型分類）と、16不実現・10実現の親依存性の定理化。
