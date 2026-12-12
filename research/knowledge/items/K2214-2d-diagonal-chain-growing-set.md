---
id: K2214
title: "対角連鎖 a=29..58 は単一の成長集合（入れ子構造の機械検証: witness(a) ⊂ witness(a+1)・|S₅₈ ∩ [0,a)²| = a+7 は a=55..58 のみ成立・1805z erratum）+ スライディングウィンドウ制限による 298件の下限一斉更新（cap(52,52) ≥ 61・cap(19,58) ≥ 48・cap(28,58) ≥ 61・cap(32,49) ≥ 59 など）+ 訂正: extras(40) の box-fit は a≥40 の対角で 60 を与え K2160 1645z の「a=41..51 既知最良」は過大"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, diagonal-law, lower-bound, explicit-witness, embedding, growing-set, machine-checked]
aliases: [chain nesting, growing set, sliding window restriction, corner restriction, cap 52x52 61, cap 53x53 61, cap 19x58 48, cap 28x58 61, window restriction method]
relations:
- type: extends
  target: K2160
  note: 出版対角連鎖証人 a=29..58（1645z キット a=29..51・1710z キット a=52..58）の入れ子構造を機械検証（29/29 ステップで witness(a) ⊂ witness(a+1)・差は method 記録の追加点1点のみ）。対角値 cap(52,52) ≥ 61・cap(53,53) ≥ 61 を追加し、1645z 拡張の「a=41..51 は出版時点既知最良対角下限」記述を訂正（extras(40) box-fit が 60 を与えるため誤り・a=41..51 の chain 値 48..58 は最良ではない）。
- type: extends
  target: K2202
  note: タイトボックス埋め込み（box-fit）を一般化するスライディングウィンドウ制限を導入: 有効集合の任意の w×b 部分矩形はそのまま cap(w,b) の下限証人（box-fit は「窓=タイトボックス全体」の特別な場合）。S₅₈ の dihedral 8 × 全配置の窓最大値表（w=1..58・b=w..58）で w=19..32, b=28..58 の 296面+対角2件の下限を一斉更新（298/298 独立述語 WITNESS-OK）。
- type: related
  target: K2162
  note: extras 証人族（a=19..40）のタイトボックス（a=32 のみ 31×32・他は a×a）は baseline 計算に含め、extras(40)（60点・40×40）が a≥40 の対角に box-fit することを特定（1645z 記述訂正の根拠）。extras 証人族自体の窓制限は未監査（将来課題）。
artifacts:
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/README.md
  role: proof
  note: 主張・方法・エピステミック区分・298件のハイライト（出版時点の一次記録）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/nesting_check.txt
  role: verification
  note: 入れ子検証 29/29（witness(a) ⊂ witness(a+1)・追加点一致・出版キット fetch 証人で実施）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/sw58_table.json
  role: data
  note: S₅₈ の窓最大値+argmax 全表（dihedral 8 × 全配置・2D累積和・決定的）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/faces_improved4.json
  role: data
  note: 298件（296面+対角2）の face/newLower/baseline/window/witnessVerified
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/swfaces/
  role: data
  note: 窓制限証人 298ファイル（面盤面 index・独立述語検証結果同梱）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/verify_swfaces.txt
  role: verifier
  note: 298/298 WITNESS-OK（出版独立述語 verify_witness.py）
- path: research/experiments/2d-chain-window-restriction-1735z-thirdparty-xcheck-1805z-20261212/README.md
  role: verification
  note: 第三者検証レポート（XCHECK_SW OK・X1-X7 全軸・E1 erratum の記録）
- path: research/experiments/2d-chain-window-restriction-1735z-thirdparty-xcheck-1805z-20261212/scripts/indep_sw_xcheck.js
  role: verifier
  note: 独立検証器（出版レーン・verify_witness.py・エンジンと無共有・float64 厳密行列式）
- path: research/experiments/2d-chain-window-restriction-1735z-thirdparty-xcheck-1805z-20261212/output/xcheck_out.json
  role: verification
  note: 全軸の機械判定（E1 の a=29..54 不成立データ・余分点同梱）
- path: research/experiments/2d-diagonal-chain-ext-1830z-20261212/README.md
  role: proof
  note: S₆₄ 成長（入れ子6/6・K2160 1830z拡張）と窓制限334面下限更新（対角 cap(59,59)≥68=a+9 等・出版時点の一次記録）
- path: research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/sw64_table.json
  role: data
  note: S₆₄ の窓最大値+argmax 全表（2080エントリ・dihedral 8 × 全配置・2D累積和・決定的）
- path: research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/sw64_newfaces.json
  role: data
  note: 334面（新バンド139+旧バンド195+対角11）の face/newLower/baseline/window/witnessVerified
- path: research/experiments/2d-diagonal-chain-ext-1830z-20261212/output/indep_sw64_verify.json
  role: verification
  note: 新規独立JS検証器（出版レーンと無共有・float64厳密）による334/334 WITNESS-OK（19秒）
- path: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/README.md
  role: proof
  note: 完全baseline再監査（1915z）: 81面の新規下限・sw58/sw64表の独立再現0ミスマッチ・出版3表の過剰主張0・w<7の改善0（出版時点の一次記録）
- path: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/newfaces_1915z.json
  role: data
  note: 81主張の全データ（face/T/baseline/family/window/witnessXY/witnessIdx/checks/verified）
- path: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/witnesses/
  role: data
  note: 窓制限証人 81ファイル（面盤面 index・列優先 idx = x·b + y・float64+BigInt 二系統検証済み）
- path: research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/overclaim_check.json
  role: verification
  note: 出版3表（1735z 298・1805z 30・1830z 334）の過剰主張チェック 0件（各表の出版前ソースに対する新規性の機械確認）
- path: research/experiments/2d-diagonal-chain-ext-2015z-20261212/README.md
  role: proof
  note: S₆₅/S₆₆ 成長（入れ子64→66 2/2・K2160 2015z拡張）と窓制限21面下限更新（b=65 9面+b=66 12面・各+1・両系統 21/21 WITNESS-OK・出版時点の一次記録）
- path: research/experiments/2d-diagonal-chain-ext-2015z-20261212/output/sw65_table.json
  role: data
  note: S₆₅ の窓最大値+argmax 全表（2145エントリ・決定的）
- path: research/experiments/2d-diagonal-chain-ext-2015z-20261212/output/sw66_table.json
  role: data
  note: S₆₆ の窓最大値+argmax 全表（2211エントリ・決定的）
- path: research/experiments/2d-diagonal-chain-ext-2015z-20261212/output/indep_sw66_verify.json
  role: verification
  note: 独立JS検証器（float64厳密・座標≤66）による12/12 WITNESS-OK（sw65 側は indep_sw65_verify.json 9/9）
- path: research/experiments/2d-diagonal-chain-ext-1958z-20261212/README.md
  role: proof
  note: S₆₉ 成長（連鎖 a=65..69・入れ子64→69 5/5・幅階梯 34→36 新出・K2160 1958z拡張）と窓制限318面下限更新（2015z 21面をbaselineに組み込み後の厳密新規・両系統 318/318 WITNESS-OK・a=65..66 証人は2015zレーンと完全一致のクロスレーン決定性記録）
- path: research/experiments/2d-diagonal-chain-ext-1958z-20261212/output/sw69_table.json
  role: data
  note: S₆₉ の窓最大値+argmax 全表（2415エントリ・決定的・出版 sw64 表2080エントリと値0ミスマッチ較正・単調性違反0）
- path: research/experiments/2d-diagonal-chain-ext-1958z-20261212/output/sw69_newfaces.json
  role: data
  note: 318主張の全データ（face/T/baseline/baselineSrc/window・baselineSrc内訳 1830z 175・sw64 107・box:chain65 30・box:chain66 4・2015z 2）
- path: research/experiments/2d-diagonal-chain-ext-1958z-20261212/output/indep_sw69_verify.json
  role: verification
  note: 独立JS検証器（float64厳密・座標≤69）による318/318 WITNESS-OK + 出版 verify_witness.py（Python完全整数）でも318/318 WITNESS-OK（両系統・output/verify_swfaces69.txt）
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量。すべて構成的証人（存在主張）・
  UNSAT なし。入れ子構造は有限範囲 a=29..66 の機械検証（全称化
  ∀a≥8 は未証明・無限成長集合の構成が残課題）。窓制限の妥当性は
  「有効集合の部分集合は有効」による構成的自明性に加えて独立述語で
  298/298（S₅₈）+ 334/334（S₆₄・1830z 新規独立JS検証器）+ 81/81
  （完全baseline再監査・1915z・float64+BigInt 二系統）+ 21/21
  （S₆₅/S₆₆・2015z・float64+Python完全整数 二系統）+ 318/318
  （S₆₉・1958z・float64+Python完全整数 二系統）機械確認。
  入れ子機械検証範囲は a=29..69（41ステップ）。
  baseline は出版値全体（1915z 再監査では5,043源: face 表 7種 +
  box 源 118 + K2160row6 + K2177 行1..6 完結表・ストリップ定理 +
  a7-row 証人 + sw58 + sw64 の box-fit 最大値）。w≤18 の面は
  1915z 再監査で完全baseline上で主張解禁（81面の新規下限・w<7 は
  K2177 行値が全証人族の窓を支配して改善0）。
---

## 1. 入れ子構造（成長集合）

出版対角連鎖の証人 a=29..58 を用いて:

**定理（機械検証・有限範囲）**: witness(a) ⊂ witness(a+1)（Z² の座標単位）
が a=29..57 の全29ステップで成立し、witness(a+1) \ witness(a) は
各証人 JSON の method フィールドに記録された追加点1点と一致する。
したがって S₅₈ := witness(58)（65点・すべて x<32・y<58）は
各 witness(a) を部分集合として含む。
28→29 の入れ子は出版 1645z 第三者検証 X5（純平行移動）で既検証
（成長集合は a=28・35点まで遡る）。

**Erratum（1805z 第三者検証で発見・amend）**: 当項目の旧記述・
nesting_check.txt 結論部・キット README 主張1の
「|S₅₈ ∩ [0,a)²| = a+7 を a=29..58 の全てで満たす」は**誤り**。
正しくは **a=55..58 のみ成立**し、a=29..54 では
witness(a) ⊊ S₅₈ ∩ [0,a)² となる（a=29: 39≠36・a=50: 60≠57・
a=54: 62≠61）。原因: 高段階の追加点が低段階の正方形内に落ちる
（(21,10) は 41→42 段・(23,7) は 42→43 段・(24,14) は 49→50 段・
(31,49) は 54→55 段の追加点で、いずれも早期の [0,a)² に含まれる）。
部分集合関係（入れ子）自体は 29/29 で検証済み・298件の下限更新にも
影響なし（いずれも S₅₈ からの直接切り出し）。おそらく出版時の
検証スクリプトが S₅₈ ∩ [0,a)² ではなく witness(a)（a×a 盤面・a+7点）
を検査したことによる誤記。

含意: 対角連鎖は「各 a で独立に証人を探す」のではなく、**1つの
成長する点集合の a×a 切り出し**として実現している。全称予想
∀a≥8: cap(a,a) ≥ a+7 は「各ステップで禁止4点を作らずに点を
追加し続けられる無限集合 S の構成」に帰着する（紙証明は未解決・
追加点の閉形式は未発見・a=29..58 の追加点は18/29 が最上段 y=a）。

## 2. スライディングウィンドウ制限

有効点集合（4点禁止違反0）の任意の部分集合は有効。よって S₅₈ の
任意の w×b 軸平行矩形との共通部分は cap(w,b) ≥ |S₅₈ ∩ R| を与える。
dihedral 8 変換 × 全平行移動の全配置で最大値を取った表が
sw58_table.json（w=1..58・b=w..58）。この手法は:
- box-fit 埋め込み（出版 1520z/1555z/1645z/1710z の手法）=「窓が
  タイトボックス全体」の場合
- 角制限（原点角の切り出し）
を共に部分矩形の場合として含む。監査範囲 w=19..32, b=28..58 では
最適窓はすべて恒等角制限（dihedral 0・原点 (0,0)）だった（観測）。

## 3. 298件の下限更新

baseline = 出版 face 表 4種（1520z 83面・1555z 44面・1645z 218面・
1710z 28面）の newLower と出版証人族 111 box 源（1520z boxes.json・
K2162 extras_boxes.json・chain a=18..58 の再計算タイトボックス）の
box-fit の最大値。改善 face の窓証人を明示生成し出版独立述語で
**298/298 WITNESS-OK**（faces_improved4.json・swfaces/・verify_swfaces.txt）。

ハイライト（詳細はキット README・faces_improved4.json）:
- 対角: **cap(52,52) ≥ 61（a+9）・cap(53,53) ≥ 61（a+8）**
  （出版 60 = extras(40) box-fit）。
- 幅19: (19,32..58) 37→38..48（cap(19,58) ≥ 48 = b−10 級）。
- 幅20,21: (·,32..58) 37→38..51, 38..52。
- 幅22..28: (22,58) 48→54・(23,58) 48→56・(24,58) 50→57・
  (25,58) 51→58・(26,58) 51→59・(27,58) 54→60・(28,58) 54→61。
- 幅29..31: (·,54..58) 59→60..63（1710z 値を更新）。
- 幅32: (32,49..51) 58→59,60,60・(32,52..53) 60→61
  （1710z 監査は box-fit のみで角制限を見落としていた）。

## 4. 1645z 記述の訂正

K2160 1645z拡張の「a=41..51（T=48..58）は出版時点既知最良の対角下限」
は過大: K2162 extras(40)（60点・タイトボックス 40×40）は a≥40 の
対角に box-fit し cap(a,a) ≥ 60 を与える（a=41..51 で chain 値 48..58
を上回る）。窓制限が上回るのは a=52..53 のみ（61 vs 60）。
a=54 は chain a=55 ボックス 32×54 T=62 の box-fit と同値のため
非改善。同様に 1710z の「a=52..58 は出版時点既知最良」も a=52..53 に
対しては窓制限（61）で更新される。

## 第三者検証（1805z 長期レーン・xcheck）

キット `research/experiments/2d-chain-window-restriction-1735z-thirdparty-xcheck-1805z-20261212/`
（XCHECK_SW OK・検証器は出版レーン・verify_witness.py・エンジンと無共有の
独立 Node.js 実装・述語 det[[x²+y²,x,y,1]]=0 は座標 ≤ 58 で float64 厳密）:

- X1: 339ファイル取得が GitHub blob SHA と byte-exact（0 mismatch）。
- X2: 連鎖証人 a=29..58 全30件が独立述語で禁止4点組ゼロ。
- X3: 入れ子 witness(a) ⊂ witness(a+1) 29/29・追加点が method 記録と全件一致。
- **E1（erratum）**: 上記 §1 の |S₅₈ ∩ [0,a)²| = a+7 は a=55..58 のみ成立
  （a=29..54 は不成立・余分点の特定済み）。
- X4: sw58_table.json 全1711エントリの窓最大値が S₅₈ からの独立再計算
  （dihedral 8 × 全原点・2D累積和）で完全一致・出版 argmax が全件で
  最大値を達成（ラベル規約 {0:恒等, 1:転置, 2:x軸反射} と特定）。
- X4b/X5: 298証人全てが出版 window [d,x0,y0] における S₅₈ の窓制限と
  点集合として厳密に等しく・独立述語で 298/298 WITNESS-OK
  （盤面内・重複なし・T 一致・method 一致）。
- X6: baseline が出版ソース456件（face 表4種 + extras boxes + chain boxes
  29..58・chain boxes a=8..28 は T≤35<36 で被支配を機械確認）からの
  独立再計算で 298/298 一致。改善算術・newLower=窓最大値・完全性
  （監査範囲424面で改善集合が出版296面と厳密一致・取りこぼし0・
  過剰主張0・対角 a=54..58 に未出版改善なし）も全件 PASS。

## extras 証人族の窓制限（1805z 長期レーン後半・30面の新規下限更新）

extras 証人 a=19..40（`2d-diagonal-extras-20261212`・22証人）に
スライディングウィンドウ制限を初適用した結果、**baseline 完全性検証済み
範囲（w=19..32, b=28..58）で30面の新規下限**を発見
（キット `research/experiments/2d-extras-window-restriction-1805z-20261212/`・
commit ec9a9e90）: cap(23,31) ≥ 39・cap(25,29) ≥ 41・cap(26,29..31) ≥ 42・
cap(27,31..32) ≥ 44・cap(28,31..35) ≥ 45・cap(29,30..35) ≥ 46・
cap(32,33..37) ≥ 50 など（全30面・証人は extras28/29/30/31/33 の窓制限・
30/30 WITNESS-OK・独立述語検証済み）。S₅₈ の窓制限は 1735z 出版で
この範囲の改善を出し切っているため、これらは S₅₈ の窓では到達できない
下限である。1520z frontier 証人・S₅₈ 全範囲の候補は baseline 完全性が
未検証のため未主張（audit_out.json に全件記録・w≤18 の baseline に
strip 法則値を組み込む再評価が残課題）。

## S₆₄ への成長と窓制限の更新（1830z 高速レーン）

対角連鎖を出版 extdiag_fast.js で **a=64 まで延長**（6ステップすべて
phase1 (+1点)・K2160 §3 1830z拡張）。**入れ子 witness(a) ⊂ witness(a+1)
は 58→64 の6ステップすべて成立**（追加点 (32,55),(33,16),(20,60),(4,61),
(33,58),(22,63) は method 記録と一致・S₆₄ := witness(64)（71点）は
出版 S₅₈ を部分集合として含む）。成長集合 S は a=28（35点）から
a=64（71点）まで連続的に延長され、**36ステップすべてで入れ子が機械検証
済み**（28→29 は 1645z xcheck X5・29→58 は 1735z・58→64 は 1830z）。

S₆₄ のスライディングウィンドウ制限（dihedral 8 × 全配置・2D累積和・
sw64_table.json 2080エントリ）で **334面の下限を一斉更新**
（キット `research/experiments/2d-diagonal-chain-ext-1830z-20261212/`）:

- baseline は出版ソース全体（face 表4種 + faces_improved4 + extras 窓監査
  30面 + sw58 表1711 + chain boxes 29..58 + 新 boxes 59..64 + extras boxes）。
- 内訳: 新バンド b=59..64 が139面・旧バンド b≤58 が195面・対角11面。
- **対角**: cap(50,50) ≥ 61・cap(52,52) ≥ 62・cap(54,54) ≥ 63・
  cap(56,56) ≥ 65・cap(57,57) ≥ 66・**cap(59,59) ≥ 68（a+9）**・
  cap(60,60) ≥ 68・cap(61,61) ≥ 69（a=58 は 65・a=62..64 は連鎖値
  69..71 と同値のため非改善）。
- 最大改善 delta +3: (23,64) 56→59・(28,64) 61→64。
- sw58 表（S₅₈）との重複1711エントリで単調性違反 0（1383一致・328超え・
  S₅₈ ⊂ S₆₄ の入れ子と整合）。
- 検証: 新規独立JS検証器（float64 厳密・出版レーンと無共有・座標 ≤64 で
  中間値 < 2^53）で **334/334 WITNESS-OK**・出版 verify_witness.py との
  二系統一致は出版時点 49/49（検証継続・完了後に追記）。

## 完全baseline再監査（1915z 長期レーン・81面の新規下限・w≤18 主張解禁）

3つの窓制限監査（1735z/1805z/1830z）が共通して抱えていた baseline の
不完全性（w≤18 で K2177 行1..6 完結表・ストリップ定理・a7-row 証人
(7,10)@16/(7,11)@17・boxes.json chain8..17+extras15..18・base 3 が未統合）
を解消するため、**全出版下限ソース5,043源を統合した完全 baseline**
（face 表7種 + box 源118 + K2160row6 + K2177 行値・ストリップ定理 +
a7-row + sw58 + sw64・3eba5a37 時点）で全出版証人族59族の窓制限を
再監査した（キット `research/experiments/2d-window-restriction-complete-baseline-1915z-20261212/`）:

- **81面の新規下限**（w≥7・Δ+2が10面・+1が71面・主張族は extras 17..39
  のみ）: (18,22)(18,23) 30→32・(19,22)(19,23) 31→33・(20,26) 33→35・
  (17,20) 27→29・(36,39..42) 54→56・(37,38..46) 56→57・(9,22..27) 23→24・
  (7,21..27) 18→19 など（全リストはキット README・newfaces_1915z.json・
  81/81 float64 厳密 + BigInt 二系統検証・C(T,4) 計 9,086,953 組違反0）。
- **sw58 (1711)・sw64 (2080) 表の完全独立再計算 0ミスマッチ**（出版表の
  第三者再現・独立窓機械の較正）。
- **出版3表の過剰主張チェック 0件**: 1735z 298・1805z 30・1830z 334の
  各 newLower が「その表より前に出版された全ソース」で既に達成済みでない
  ことを機械確認（min newLower 37/39/49 が各 baseline 欠損源 T≤30..35 を
  上回る構造確認）。1805z 30面の窓値は本監査の独立機械で 30/30 完全再現。
- **w<7 の改善0 — K2177 完結表の機械裏付け**: 行1..6 の出版値が全59証人族
  の窓を w<7 で厳密支配（行値未統合の同一スキャンでは61面の偽改善。
  K2177 item に追記済み）。
- **(7,11) の取り下げ実例**: 初期スキャンでは 16→17 の候補だったが、
  a7-row-precision の出版証人 cap(7,11) ≥ 17 を baseline に組み込んだ
  時点で非改善（17 = 17）。w≤18 未統合のまま主張していれば過剰主張に
  なっていた — baseline 完全化の必要性の実証。
- **fw1520・chain 10..28・base 6 の候補ゼロ**: S₆₄ 窓表 + タイトボックス +
  K2177 行値の完全 baseline がこれらの全窓を支配（S₆₄ 支配議論の拡張
  機械確認・1805z audit_out の未主張候補 S58全範囲832面・fw1520 3502件の
  再評価を完全 baseline で完了）。
- **erratum候補**: 1805z キットの audit_out.json は repo 上で 63982B に
  truncate されており不正 JSON（git blob a7c324272e6a10776b7eaa9e10a040528c7e76c6
  照合済み）。「audit_out.json に全件記録」の記述は現状では読み取れない
  （決定的再実行で再生成可能・本監査が該当計算を完全 baseline で再実行）。
- 並走注意: colprof5 (7,12)@19・(7,11)@18・(7,13)@19・(8,9)@18・(7,10)@17
  が他レーンで実行中。SAT が出れば (7,21..27)・(8,18..27) 等の主張の一部が
  冗長化する（出版時点完全 baseline に対する新規性は保持）。

## S₆₅/S₆₆ への成長と窓制限の更新（2015z 高速レーン）

対角連鎖を出版 extdiag_fast.js で **a=66 まで延長**（2ステップとも
phase1 (+1点)・K2160 §3 2015z拡張）。**入れ子 witness(a) ⊂ witness(a+1)
は 64→65→66 の2ステップとも成立**（追加点 (24,64),(21,65) は method
記録と一致・S₆₅ := witness(65)（72点）・S₆₆ := witness(66)（73点）は
出版 S₆₄ を部分集合として含む）。成長集合 S の入れ子機械検証は
**a=28..66 の40ステップすべて**に拡大（28..58 は1735z・58..64 は1830z・
64→66 は2015z）。タイトボックスは a=65: 34×65・a=66: 34×66
（幅階梯の更新なし・高さのみ延長）。

S₆₅/S₆₆ のスライディングウィンドウ制限（sw65_table 2145・sw66_table
2211エントリ）で **21面の下限を更新**（キット
`research/experiments/2d-diagonal-chain-ext-2015z-20261212/`）:

- baseline は 1915z 完全定義（5,043源）に **1915z 81面と chain boxes
  59..66 を追加**（a=66 監査では本キット sw65 表の埋め込みも加算）。
- **S₆₅ 9面**（すべて b=65・各+1）: cap(25,65) ≥ 62・cap(26,65) ≥ 63・
  cap(27,65) ≥ 64・cap(28,65) ≥ 65・cap(29,65) ≥ 67・cap(30,65) ≥ 67・
  cap(31,65) ≥ 67・cap(32,65) ≥ 69・cap(33,65) ≥ 70（baseline は
  すべて 1830z S₆₄ 値）。
- **S₆₆ 12面**（すべて b=66・各+1）: cap(22,66) ≥ 57・cap(23,66) ≥ 60・
  cap(24,66) ≥ 61・cap(25,66) ≥ 63・cap(26,66) ≥ 64・cap(27,66) ≥ 65・
  cap(28,66) ≥ 66・cap(29,66) ≥ 68・cap(30,66) ≥ 68・cap(31,66) ≥ 68・
  cap(32,66) ≥ 70・cap(33,66) ≥ 71（baseline は 1830z 3面 + sw65
  埋め込み9面）。
- 対角・旧バンドは改善0（w≥34 は chain タイトボックス box-fit 72/73 に
  支配・追加点は高さ a の窓でしか増分を与えない）。
- **単調性**: sw65 ≥ sw64（共有2080面・違反0）・sw66 ≥ sw65（共有2145面・
  違反0）— S₆₄ ⊂ S₆₅ ⊂ S₆₆ の入れ子と整合。w≤6 は report-only 0件
  （K2177 行1..6 完結表の支配）。
- 検証: 窓機械は S₆₄ で出版 sw64 表を全件再計算・0ミスマッチ較正 +
  独立JS検証器（float64 厳密・座標 ≤66）で **21/21 WITNESS-OK** +
  出版 verify_witness.py（Python 完全整数）で **21/21 WITNESS-OK**
  （両系統完走・1830z の第二系統喪失 285件とは別物）。

## S₆₉ への成長と窓制限の更新（1958z 高速レーン）

対角連鎖を出版 extdiag_fast.js で **a=69 まで延長**（5ステップすべて
phase1 (+1点)・各87〜110秒・決定的・K2160 §3 1958z拡張）。**入れ子
witness(a) ⊂ witness(a+1) は 64→69 の5ステップすべて成立**（追加点
(24,64),(21,65),(35,52),(32,67),(32,68) は method 記録と一致・S₆₉ :=
witness(69)（76点）は出版 S₆₄ を部分集合として含む）。成長集合 S の
入れ子機械検証は **a=28..69 の41ステップすべて**に拡大（28..58 は
1735z・58..64 は1830z・64..66 は2015z・64..69 は1958z）。タイト
ボックスは a=65: 34×65・a=66: 34×66・a=67: 36×66・a=68: 36×68・
a=69: 36×69（**幅の階梯 34→36 が新出**）。

**クロスレーン決定性（2015zレーンとの競合解消）**: 本レーンが独立に
生成した a=65/a=66 証人は、2015zレーンが出版した証人と完全一致
（witness 配列・method・quadsScanned・colProfile 全同）。同一の出版
エンジンと seed からの決定的計算が別セッションで byte単位同一の出力を
与えた。2015z の S₆₅/S₆₆ 21面は S₆₉ 表の該当値と **21/21 同値・0超え**
（独立再確認）。a=67..69 と S₆₉ 窓制限が本レーンの独自成果。

S₆₉ のスライディングウィンドウ制限（sw69_table 2415エントリ）で
**318面の下限を更新**（キット
`research/experiments/2d-diagonal-chain-ext-1958z-20261212/`）:

- baseline は 1915z 完全定義（5,043源）に **1915z 81面・2015z 21面・
  chain boxes 59..69 を追加**（計5,483源）。**単調被覆の教訓**: 窓主張
  cap(w₀,b₀) ≥ T は (w,b) ⊇ (w₀,b₀) の全上位面を覆うため、2015z
  21面の組み込みは21面そのもの以外に34面の上位面も非新規化し、
  2015z出版前の候補373面は最新 main に対して **318面** に確定した。
- **内訳**: Δ+1 315面・Δ+2 3面（(33,69) 71→73・(34,69)(35,69) 73→75）。
  バンド: b≥59 195面（うち新領域 b=65..69 36面）・b=33..58 123面。
- **対角13面**: cap(53,53)≥63・cap(54,54)≥64・cap(55,55)≥64・
  cap(56,56)≥66・cap(57,57)≥67・cap(58,58)≥68・**cap(59,59)≥69（a+10）**・
  cap(60,60)≥69・cap(61,61)≥70・cap(62,62)≥71・cap(63,63)≥71・
  cap(64,64)≥72・**cap(65,65)≥73（a+8・box:chain65 の 72 を上回る）**。
- baselineSrc 内訳（overclaim チェック・機械記録）: 1830z 175・sw64 107・
  box:chain65 30・box:chain66 4・2015z 2。w<7 は report-only 0件
  （K2177 行1..6 完結表の支配）。
- **単調性**: sw69 ≥ sw64（共有2080面・違反0・1798一致・282超え）—
  S₆₄ ⊂ S₆₉ の入れ子と整合。
- 検証: 窓機械は witness(64) で出版 sw64 表を全件再計算・0ミスマッチ較正 +
  独立JS検証器（float64 厳密・座標 ≤69）で **318/318 WITNESS-OK** +
  出版 verify_witness.py（Python 完全整数）で **318/318 WITNESS-OK**
  （両系統完走）。

## エピステミック状態

- 298件の下限はすべて構成的証人（存在主張）・UNSAT なし。
- 入れ子構造は有限範囲（a=29..58）の機械検証。全称化は未証明。
- 最適窓の角制限一致は観測（w=19..32, b=28..58 の範囲）。
- ~~w≤18 の面は未主張~~ → 1915z 再監査で完全baseline上で主張解禁
  （81面の新規下限・w<7 は K2177 行値が全窓を支配して改善0）。
- extras 証人族の窓制限監査は 1805z 長期レーン後半で完了（下記
  「extras 証人族の窓制限」セクション・30面の新規下限更新）。
  1520z 証人族の窓制限は計算済み・未主張（baseline 完全性未検証の
  範囲のみ・キット `2d-extras-window-restriction-1805z-20261212` の
  audit_out.json に全件記録）→ 1915z 再監査で完全 baseline 上の再評価
  完了（fw1520 候補0・上記セクション）。ただし audit_out.json 自体は
  repo 上で truncate されている（erratum候補・上記）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- S₆₄ 窓制限334面は構成的証人（新規独立JS検証器 334/334 WITNESS-OK・
  出版 verify_witness.py との二系統一致は出版時点49件・継続中）。
- 1915z 81面は構成的証人（float64 厳密 + BigInt 二系統・81/81）。
  baseline「完全」は 3eba5a37（2026-12-12T19:12:43Z）時点の main の意味。
- S₆₅/S₆₆ 21面は構成的証人（float64 厳密 JS + Python 完全整数の
  両系統・21/21）。baseline は 1915z 完全定義 + 1915z 81面 + chain
  boxes 59..66（+ sw65 埋め込み）。
- S₆₉ 318面は構成的証人（float64 厳密 JS + Python 完全整数の
  両系統・318/318）。baseline は 1915z 完全定義 + 1915z 81面 +
  2015z 21面 + chain boxes 59..69（6043355e 時点の完全 baseline）。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. 連鎖 a=70.. の延長（S の成長継続・次の幅階梯 36→? の観測）。
   ~~a=59.. の延長~~ → 1830z 高速レーンで a=64 まで完了（57連続値・
   S₆₄・幅の階梯 32→33→34・334面更新・上記セクション）。
   ~~a=65.. の延長~~ → **2015z 高速レーンで a=66 まで完了**（59連続値・
   S₆₅/S₆₆・21面更新・上記セクション）。~~a=67.. の延長~~ →
   **1958z 高速レーンで a=69 まで完了**（62連続値・S₆₉・幅の階梯
   34→36・318面更新・上記セクション）。
   各ステップ ~2-3分。S が成長する限り全窓制限値が単調に更新される。
2. **無限成長集合の紙構成**（∀a≥8 の全称証明）: 追加点則の特定。
   現在の追加点は最上段偏好（18/29）だが内部行も出現（閉形式未発見）。
3. ~~extras 証人族（a=19..40）の窓制限監査~~ → 1805z 長期レーン後半で
   完了（30面の新規下限更新・下記セクション）。~~1520z 証人族の監査は
   計算済み・baseline 完全化（w≤18 への strip 法則値の組み込み）後に
   再評価（audit_out.json 記録済み）~~ → **1915z 長期レーンで完了**
   （完全baseline再監査・fw1520 候補0・81面の新規下限・上記セクション）。
4. ~~w≤18 の窓制限と出版 strip 法則（cap(9,b) ≥ b+7 系・
   K2202 未解決④）との関係整理~~ → **1915z 長期レーンで完了**（完全
   baseline が出版 strip 法則値（face 表・K2177 行値・a7-row）を全て
   含んだ上での再監査・81面はすべて完全 baseline への厳密改善・
   w<7 は改善0）。残る関連課題は cap 上界側（81面の中で (8,18) 21/28・
   (7,21) 19/30 など上界に近い面の locus kill・K2199 系の適用）。
5. ~~本キットの第三者検証~~ → 1805z 長期レーンが完了（XCHECK_SW OK・
   E1 erratum は反映済み・上記第三者検証セクション）。1710z キットの
   第三者検証も同セッションで完了（XCHECK_1710 OK・全軸 PASS・
   `research/experiments/2d-diagonal-chain-ext-1710z-thirdparty-xcheck-1805z-20261212/`・
   K2160 item に検証セクション反映）。1915z 完全baselineキットの第三者
   検証は次回候補（sw58/sw64 再現・81証人・過剰主張チェック軸）。
6. extras41.. 証人族の延長と、その窓制限による w=38..40 バンドの
   新規下限（extras39/38 が w=35..37 バンドを与えたのと同型）。
