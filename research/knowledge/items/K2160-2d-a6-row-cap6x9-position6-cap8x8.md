---
id: K2160
title: "a=6 行の確定 cap(6,9)=14（UNSAT@15 完走）と安定化位置 position(6)=13（2026-12-12 0930Z 監査で 14→13 に修正: (6,13)@18 は健全エンジン colfull5 で SAT・出版 colfull4 の UNSAT 2,085,062n は n=78 の word1 エイリアス過剰刈りによる偽UNSAT）+ a=6 行 b=6..14 の完全確定 11,13,13,14,15,16,17,18,18 + cap(6,10)=15 + 対角線連鎖 cap(a,a) ≥ a+7（a=8..17）+ cap(7,7)=14 の三重独立確認"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, strip-theorem, complete-enumeration, stabilization-length, diagonal-law, explicit-witness, engine, erratum]
aliases: [cap 6x9 14, position 6 is 13, cap 6x13 18, a6 row complete, colfull4, colprof4, profile search, false UNSAT erratum]
relations:
- type: extends
  target: K2156
  note: K2156 未解決① cap(6,9) ∈ [14,18] を閉鎖（=14・UNSAT@15 完走 1,610,596n）。未解決② position(6) ∈ [10,1123] を解決（**=13・2026-12-12 0930Z 監査で 14 から修正**。(6,11),(6,12)@18 列満杯 UNSAT（健全再実行で真と確定）+ (6,13)@18 SAT（健全再実行で発覚・出版 UNSAT は偽）+ cap(6,13)=18=3a）。未解決③ 対角線 a≥8 に下限 cap(8,8) ≥ 15 と連鎖 cap(a,a) ≥ a+7（a=8..17）。a=6 行は b=6..14 で 11,13,13,14,15,16,17,18,18（**全確定**）。
- type: depends_on
  target: K2164
  note: "position(6)=13 への修正と a=6 行の健全確定は 0930Z 健全性監査（K2164）による: colfull4 の (6,11)@18・(6,12)@18 UNSAT は colfull5 再実行で真と確認（218,022n・964,973n）、(6,13)@18 は colfull5 で SAT 781,873n・witness 両述語検証済み（出版 UNSAT は偽）。cap(6,11)=16 は colprof5 (6,11)@17 UNSAT 2,072,751n 完走で上限側も健全化。"
- type: uses
  target: K2159
  note: 補題Sの和刈り込み（colfull4/colprof4/colfull5 の O(1) ビットセット枝刈り）が (6,13)@18 の完走を可能にした。cap(6,9) ≤ 16・cap(6,10) ≤ 17 の紙上界も K2159。
- type: related
  target: K2161
  note: 本項の探索はすべて bitOf 修正後（n≤64 健全）の実行。エイリアス bitOf の初回実行が偽 UNSAT を返した経緯と再実行は K2161。n>64 の第2の偽UNSAAT（(6,13)@18）は K2164。
- type: related
  target: K2166
  note: 修正後の position 系列 3,5,7,9,12,13 に対し補題S紙下界 ⌈(3a+3)/2⌉ は 3,5,6,8,9,11（差 0,0,1,1,3,2）。パリティ境界定理（K2166）の a ≡ 3 mod 4 族は a=3,7 で 7,13 を下界として与え、position(3)=7 と一致。
- type: related
  target: K2201
  note: 未解決① cap(8,8) の上限は K2201 で閉鎖（(8,8)@16 colprof5 UNSAT 完走 25,943,951n で cap(8,8)=15・2026-12-12 1415z セッション）。対角線列の確定値は a=1..8 → 1,3,5,7,9,11,14,15。
artifacts:
- path: research/experiments/2d-strips-sumbound-a6-20261212/README.md
  role: proof
  note: 主張・較正・決定性・実行記録一覧（出版時点の一次記録・position(6)=14 記述は 0930Z 監査で修正済み）
- path: research/experiments/2d-mask-aliasing-audit-20261212/README.md
  role: proof
  note: 健全性監査と a=6 行の健全再実行（(6,11)@18・(6,12)@18 UNSAT・(6,13)@18 SAT・(6,11)@17 UNSAT）
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/cf5_6x13_18.json
  role: data
  note: (6,13)@18 SAT 781,873n・witness 18点（両述語検証）——出版 UNSAT の反証
- path: research/experiments/2d-mask-aliasing-audit-20261212/output/cp5_6x11_17.json
  role: data
  note: (6,11)@17 UNSAT 2,072,751n 完走——cap(6,11)=16 の健全な上限
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/colfull4.js
  role: code
  note: 列満杯完全探索（出版版・n≤64 のみ健全——K2164 の監査で n>64 は不健全と確定）
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/colprof4.js
  role: code
  note: プロファイル完全探索（任意T・空列対応）。(6,9)@15 UNSAT・(7,7)@15 UNSAT・(7,7)@14 SAT（いずれも n≤64 健全領域）
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/ext88.js
  role: code
  note: (8,8)@15 構成的探索（32基底×{+1,−1+2}）。証人 [0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]
- path: research/experiments/2d-strips-sumbound-a6-20261212/scripts/extdiag.js
  role: code
  note: ext88 の一般化（+1/−1+2/−1+3）。対角線連鎖 (9,9)@16..(17,17)@24 の構成
- path: research/experiments/2d-diagonal-chain-ext-1555z-20261212/README.md
  role: proof
  note: 対角連鎖 a=18..28 構成キット（1555z 高速レーン）。extdiag_fast.js（出版 extdiag.js 探索意味論の高速再実装・較正 a=17 逐語再現）・11新証人（両述語+独立述語 WITNESS-OK）・44面下限更新（verify_frontier 44/44）
- path: research/experiments/2d-diagonal-chain-ext-1645z-20261212/README.md
  role: proof
  note: 1645z 拡張キット（高速レーン）。対角連鎖 a=29..51（23ステップ全部 phase1・a=29..35 は1605zレーンと証人一致・独立述語 WITNESS-OK 23/23・a=41..51 は出版時点既知最良対角下限）+ 218面下限更新（cap(19,29)≥36・cap(29,49..51)≥58・埋め込み証人218件独立検証OK・fetch-back 38/38 byte-exact）
- path: research/experiments/2d-diagonal-chain-ext-1710z-20261212/README.md
  role: proof
  note: 1710z アドエンダムキット（高速レーン）。対角連鎖 a=52..58（7ステップ全部 phase1・独立述語 WITNESS-OK 7/7・a=52..58 は出版時点既知最良対角下限・決定性再実行一致）+ 28面下限更新（cap(29..31,52..58)≥59・cap(32,52..58)≥60..65・fetch-back 42/42 byte-exact）
- path: research/experiments/2d-diagonal-chain-ext-1710z-thirdparty-xcheck-1805z-20261212/README.md
  role: verification
  note: 1710zアドエンダムキットの第三者検証（長期レーン・XCHECK_1710 OK・X1-X6全軸・fetch-back byte-exact）
- path: research/experiments/2d-diagonal-chain-ext-1710z-thirdparty-xcheck-1805z-20261212/scripts/indep_1710_xcheck.js
  role: verifier
  note: 独立検証器（出版レーン・verify_witness.py・エンジンと無共有・float64厳密行列式）
- path: research/experiments/2d-diagonal-chain-ext-1645z-thirdparty-xcheck-1735z-20261212/README.md
  role: proof
  note: 1645zキットの第三者検証（長期レーン・XCHECK_D2951 OK・34証人4,953,256quad違反0・218面frontier完全再現・埋め込み218件再生成検証・X-O観測補正: 追加点は61%最上段）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/README.md
  role: proof
  note: 成長集合入れ子検証29/29 + 窓制限298件下限更新（cap(52,52)≥61・cap(53,53)≥61・298/298 WITNESS-OK・fetch-back core 6/6+目録298+抽査12/12）+ 1645z「既知最良」記述の訂正（K2214）
- path: research/experiments/2d-diagonal-chain-ext-1830z-20261212/README.md
  role: proof
  note: 1830z拡張キット（高速レーン）。対角連鎖 a=59..64（6ステップ全部 phase1・出版独立述語 WITNESS-OK 6/6・幅の階梯 32→33→34・入れ子6/6・S₆₄窓制限334面下限更新は cap(59,59)≥68=a+9 等・新規独立JS検証器 334/334 WITNESS-OK）
- path: research/experiments/2d-diagonal-chain-ext-2015z-20261212/README.md
  role: proof
  note: 2015z拡張キット（高速レーン）。対角連鎖 a=65..66（2ステップとも phase1・出版独立述語 WITNESS-OK 2/2・入れ子64→66 2/2・S₆₅/S₆₆窓制限21面下限更新は cap(33,66)≥71 等・両系統 21/21 WITNESS-OK）- path: research/experiments/2d-diagonal-chain-ext-1958z-20261212/README.md
  role: proof
  note: 1958z拡張キット（高速レーン）。対角連鎖 a=65..69（5ステップ全部 phase1・出版独立述語 WITNESS-OK 5/5・幅の階梯 34→36 新出・入れ子64→69 5/5・S₆₉窓制限318面下限更新は cap(59,59)≥69=a+10・cap(65,65)≥73=a+8 等・両系統 318/318 WITNESS-OK・2015zレーン証人とのa=65..66完全一致）
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量。cap(6,9)=14 は完全列挙（UNSAT@15
  完走・下方遺伝で T≥15 全部排除）。position(6)=13 は完全列挙の組
  （(6,12)@18 UNSAT + (6,13)@18 SAT・cap(6,13)=18=3a・2026-12-12
  0930Z 監査で修正）。cap(6,10)=15 は SAT@15 証人 + UNSAT@16 完走。
  cap(6,11)=16・cap(6,12)=17 は健全エンジン再実行で確定。
  cap(8,8) ≥ 15 と対角線連鎖は構成的証人（両述語検証）。
---

## Erratum（2026-12-12 09:41Z・健全性監査 K2164 による）

**本項の出版時の主張 position(6)=14 は誤りで、position(6)=13 が正しい。**
出版の根拠 (6,13)@18 colfull4 UNSAT 完走 2,085,062n は n=78 > 64 で
word1 ラップアラウンド・エイリアシング（K2164・第4マスキングバグ）に
より**実在する証人を含む枝を刈った偽UNSAT**だった。健全エンジン
colfull5 は **781,873 nodes で SAT を発見**（witness 18点・両述語全文
検査・output/cf5_6x13_18.json）。よって cap(6,13) = 18 = 3a（出版の
「cap(6,13) ≤ 17」も誤り）。position(6) = min{b : cap(6,b)=18} = 13
（cap(6,12)=17 < 18 ≤ cap(6,13)=18）。**マスキングバグ系譜で初の
「偽」UNSATの実証**（K2161 の word0 事例は真の結論を偶然保っていた）。
他方 (6,11)@18・(6,12)@18 の colfull4 UNSAT は colfull5 再実行で
真と確認（218,022n・964,973n・いずれも完走）。(6,11)@17 も colprof5
で UNSAT 完走（2,072,751n）し cap(6,11)=16 が健全確定。

**第三者確認（2026-12-12 1200z・K2187）**: 別セッションが出版ソースから
独立に再構築した colfull5 でも (6,13)@18 は **SAT 781,873n・witness
逐語一致**。(6,11)@18=218,022n・(6,12)@18=964,973n（sumPruned まで）
も完全再現され、本 erratum は単一実装に依存しない。

## 主結果（修正後）

### 1. cap(6,9) = 14（完全確定・出版どおり・n=54 健全領域）

- 下限: SAT@14 証人 [0,1,7,14,15,16,19,21,27,29,36,42,51,53]
  （プロファイル (3,3,2,2,2,2)・両述語全文検査）。出版 c_6x9_s14 と一致。
- 上限: **UNSAT@15 完走（colprof4・1,610,596 nodes・116s・timeoutなし）**。
  valid T点集合の任意の部分集合も valid（下方遺伝）なので、UNSAT@15 は
  T≥15 をすべて排除する。**K2156 未解決①（∈ [14,18]）閉鎖**。

### 2. position(6) = 13（確定・2026-12-12 0930Z 監査で修正）

T=18=3a では列満杯が強制（鳩の巣）。健全エンジンでの確定状況:

| 盤面 | 結果 | nodes | 根拠 |
|---|---|---|---|
| (6,11)@18 | **UNSAT 完走**（colfull5・真） | 218,022 | (5,11)@15 から K2165 でも紙従属 |
| (6,12)@18 | **UNSAT 完走**（colfull5・真） | 964,973 | cap(6,12) ≤ 17 |
| (6,13)@18 | **SAT 完走**（colfull5） | 781,873 | **witness [0,3,9,23,24,25,26,28,31,46,47,49,56,58,62,66,72,77]・両述語検証・cap(6,13)=18** |
| (6,14)@18 | **SAT 完走**（colfull4・n=84 だが SAT は無影響） | 611,716 | cap(6,14)=18（証人両述語検証） |

**position(6) = 13**（cap(6,12)=17 < 18 = cap(6,13)）。
**position 系列 a=1..6: 3, 5, 7, 9, 12, 13**（差分 2,2,2,3,1）。
補題Sの紙下界 ⌈(3a+3)/2⌉（a=6: 11）との差は 2（出版時は 3 と報告）。

### 2b. a=6 行の完全確定（b=6..14）

| b | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| cap(6,b) | 11 | 13 | 13 | 14 | 15 | **16** | **17** | **18** | 18 |

- cap(6,10)=15: SAT@15 証人（colprof4・8,687n・両述語検証）+
  UNSAT@16 完走（2,167,008n・再実行一致）。
- cap(6,11)=16: SAT@16（colprof5 19,843n・witness 検証）+
  **UNSAT@17 完走（colprof5 2,072,751n・09:39Z・timeoutなし）**。
- cap(6,12)=17: SAT@17（colprof5 134,091n・witness 検証）+
  **UNSAT@18 完走（colfull5 964,973n・09:29Z）**。
- cap(6,13)=18: **SAT@18 完走（colfull5 781,873n・09:41Z・witness 検証）**
  + 補題Rで ≤ 3a=18。列満杯飽和の初到達。
- cap(6,14)=18: SAT@18（colfull4 611,716n・出版どおり・n=84 は SAT に
  影響せず）+ 補題R。

### 3. cap(8,8) ≥ 15（対角線 a=8）と対角線連鎖 cap(a,a) ≥ a+7（a=8..17）

出版 (7,7)@14 証人 [0,1,5,8,9,19,20,24,26,28,38,39,41,42] を8×8に埋め込む
32基底（8面 dihedral × 4平行移動）から:
- +1点拡張（32×50）: 不成立。
- **−1+2点交換で (8,8)@15 証人を発見（両述語全文検査 ok）**:
  **[0,1,5,9,10,21,22,23,27,29,32,43,44,48,60]**
  （基底0・点42=(6,0) を除去し 32=(4,0), 60=(7,4) を追加）。

extdiag.js（ext88 の一般化）でこの証人から連鎖構成すると
**対角線列 a=1..17 は 1, 3, 5, 7, 9, 11, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24**
（a=8..17 の10連続値で **cap(a,a) ≥ a+7**・各証人は両述語で C(n,4) 全組検査・
違反0・キット output/extdiag_*.json の9件）。a=7 の+3ジャンプの後は +1 ずつ。
「∀a≥8 で a+7」の全称は未証明（連鎖の各ステップは個別検証済み・帰納構成の
紙証明が残課題）。補題S上界 ⌊(5a−3)/2⌋ との差は a=17 で 24 vs 40。

**1555z 拡張**: extdiag_fast.js（出版 extdiag.js の探索意味論の高速再実装・
較正で a=16→17 ステップが出版証人・method・quadsScanned・colProfile と
完全一致）で連鎖を **a=18..28 に延長**（11ステップすべて phase1 (+1点)・
対角線列 a=1..28 は 1,3,5,7,9,11,14,15,16,17,18,19,20,21,22,23,24,25,26,27,
28,29,30,31,32,33,34,35・**a=8..28 の21連続値で cap(a,a) ≥ a+7**・各証人は
両述語 C(T,4) 全組検査 + 出版独立述語 verify_witness.py で WITNESS-OK・
キット `2d-diagonal-chain-ext-1555z-20261212`）。対角下限値としては K2162
extras が a=18..28 全てで上回る（30,31,32,34,35,36,38,39,40,42,44）ため、
本拡張の価値は連鎖の連続性（+1点拡張の11ステップ連続成功＝帰納構成の候補
としての観測）と、タイトボックス経由の44面下限更新（K2202 1555z追記）。

**第三者検証（1605z・2026-12-12）**: キット
`2d-diagonal-chain-ext-1555z-thirdparty-xcheck-1605z-20261212` が上記1555z拡張
の全主張を検証 — X1 pin 24/24・X2 較正+11ステップ再実行が全フィールドで
完全一致（決定性の第三者確認）・X3 独立Fraction述語（第3系統）で11証人
WITNESS-OK・X4 タイトbbox 11/11+44面 problems=0（埋め込み証人の有効性・
厳密改善・出典がclaimed連鎖証人のdihedral×平行移動像と点単位一致）+
baseline 21/21・X5 連鎖連続性（各証人−1点が直前証人のdihedral×平行移動像）
10/10。**XCHECK_CHAIN_EXT OK=5 BAD=0・欠陥ゼロ**。全称化は引き続き未証明。

**1605z 拡張**: 出版 extdiag_fast.js（改変ゼロ・出発点は出版 a=28 証人）で
連鎖を **a=35 まで延長**（7ステップすべて phase1 (+1点)・各~1-3秒・決定的）。
**cap(a,a) ≥ a+7 は a=8..35 の28連続値**（対角線列 a=1..35 の T は
1,3,5,7,9,11,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,
36,37,38,39,40,41,42・各証人は出版両述語 C(T,4) 全組検査違反0 + 独立Fraction
述語で WITNESS-OK・連鎖連続性 7/7・キット `2d-diagonal-chain-ext-a29-35-1605z-20261212`）。
タイトボックスは a=29: 19×28（b=28 overfill 36=b+8）・a=30: 19×30・
a=31..35: 22×30..22×34（幅の階梯 9→11→13→15→19→22・a=31 と a=35 が
overfill b+8）。**cap(19,b) ≥ b+7 は b=24..30 に拡張**・**幅22ストリップ
cap(22,b) ≥ b+7 for b=30..35 が新出**（K2202 1605z追記）。全称化は引き続き
未証明（帰納構成の紙証明が残課題・overfill 4箇所 a=26,29,31,35 の間隔 3,2,4）。

**第三者検証（1645z・2026-12-12）**: xcheckキット
`2d-diagonal-chain-ext-a29-35-1605z-thirdparty-xcheck-1645z-20261212` が
a29-35キットを検証（**XCHECK_A2935 OK=7 BAD=0**・fetch-back byte-exact）。
X1 輸送pin 11/11+10/10・X2 出版indep_verify_ext.py再実行が7証人
WITNESS-OK・forbiddenTotal=0を完全再現・X3 **第4述語族（BigInt 4×4行列式・
出版2述語・Fraction外接円・verify_witness.py行列式と無共有）**でa=28出発点を
含む8証人637,966組合せ違反0・X4 明示dihedralタイトボックス表一致・
X5 連鎖連続性7/7（28→29を含む・**すべて純平行移動**でdihedral自由度は
不要という主張より強い機械事実・追加点を独立再構成）・X6 面下限9件の
埋め込み証人再構成9/9・X7 ストリップ算術（cap(19,b) b=28..30・cap(22,b)
b=30..35）。a=8..35 の28連続値は第3系統の独立実装でも確認済み。

**1645z 拡張（高速レーン）**: 同一の出版 extdiag_fast.js（改変ゼロ・出発点は
出版 a=28 証人）で連鎖を **a=51 まで延長**（23ステップすべて phase1 (+1点)・
各6〜100秒・決定的・a=28→29 ステップの再実行で決定性確認）。a=29..35 の
7ステップは1605zレーンの出版証人と**証人配列が完全一致**（クロスレーン
決定性・同一seed+同一pinエンジン・a=35 で機械照合）。**cap(a,a) ≥ a+7 は
a=8..51 の44連続値**（対角線列 a=1..51・a=18..51 は T=a+7・最大 T=58）。
**a=41..51（T=48..58）は K2162 extras 表の範囲外（a≤40）で、出版時点の
既知最良対角下限**（他レーンの報告なし・要監査）。**【1735z訂正: この記述は過大——extras(40) の box-fit が a≥40 で 60 を与える（K2214 §4）】**タイトボックスは
a=36..41: 22×36..22×41・a=42,43: 24×41・24×43・a=44: 25×43・a=45..47:
27×43..27×47・a=48..51: 29×47..29×49（幅の階梯 9→11→13→15→19→22→24→
25→27→29・overfill は a=40,42,44,48,50 が b+8・a=45,51 が b+9）。
218面の下限監査（w=19..29・b=28..51）は K2202 1645z追記。キット
`2d-diagonal-chain-ext-1645z-20261212`（23証人とも両述語 C(T,4) 全組検査
違反0 + 出版独立述語 verify_witness.py で WITNESS-OK 23/23・fetch-back
38/38 byte-exact）。追加点の位置は**1735z第三者検証で実測 20/33（61%）が
最上段 y=a−1・13/33（39%）が内部行と補正**（出版時の「約8割」は検証可能な
33ステップ a=18→19..50→51 では支持されず・観測・定理ではない・閉形式の
帰納則は未発見）。全称化は引き続き未証明。

**1710z 拡張（高速レーン）**: 同一の出版 extdiag_fast.js（改変ゼロ・出発点は出版 a=51 証人）で連鎖を **a=58 まで延長**（7ステップすべて phase1 (+1点)・各77〜127秒・決定的・a=51→52 ステップの再実行で証人配列・method・quadsScanned 完全一致）。**cap(a,a) ≥ a+7 は a=8..58 の51連続値**（対角線列 a=1..58・a=18..58 は T=a+7・最大 T=65）。**a=52..58 は K2162 extras（a≤40）・1645zキット（a≤51）のいずれの範囲外で出版時点既知最良対角下限**。タイトボックスは a=52: 29×52・a=53..58: 32×52..32×58（**幅の階梯 29→32 が新出**・overfill は a=53,55 ボックスが b+8 相当）。28面の下限監査（w=29..32・b=49..58）は K2202 1710z追記。キット `2d-diagonal-chain-ext-1710z-20261212`（7証人とも両述語 C(T,4) 全組検査違反0 + 出版独立述語 verify_witness.py で WITNESS-OK 7/7・fetch-back 42/42 byte-exact）。追加点は7ステップ中5つが最上段 y=a−1（a=53,55 は内部行・観測）。全称化は引き続き未証明。

**1735z 拡張（高速レーン・成長集合の入れ子構造・K2214）**: 出版連鎖証人 a=29..58 の機械検証で **witness(a) ⊂ witness(a+1) が全29ステップで成立**（差は method 記録の追加点1点のみ）し、S₅₈ := witness(58) は各 witness(a) を部分集合として含む（28→29 は出版 1645z xcheck X5 で既検証・キット `2d-chain-window-restriction-1735z-20261212`・K2214 §1）。**【1805z erratum】**旧文の「|S₅₈ ∩ [0,a)²| = a+7 を a=29..58 全てで満たす」は誤り（a=55..58 のみ成立・a=29..54 では witness(a) ⊊ S₅₈ ∩ [0,a)²・高段階の追加点が低段階の正方形内に落ちるため・K2214 §1 erratum 参照・入れ子自体は 29/29 検証済みで影響なし）。S₅₈ のスライディングウィンドウ制限（dihedral 8×全配置の w×b 部分矩形・box-fit 埋め込みの一般化）で **cap(52,52) ≥ 61（a+9）・cap(53,53) ≥ 61（a+8）** を追加（298件の下限一斉更新は K2202 1735z追記・298/298 WITNESS-OK）。**【1645z記述の訂正】**下記1645z拡張の「a=41..51 は出版時点既知最良の対角下限」は過大: K2162 extras(40)（60点・タイトボックス 40×40）は a≥40 の対角に box-fit し cap(a,a) ≥ 60 を与える（K2214 §4）。全称化は引き続き未証明（無限成長集合の構成が残課題・追加点は29ステップ中18が最上段）。

**1830z 拡張（高速レーン）**: 同一の出版 extdiag_fast.js（改変ゼロ・出発点は出版 a=58 証人）で連鎖を **a=64 まで延長**（6ステップすべて phase1 (+1点)・各2〜3分・決定的）。**cap(a,a) ≥ a+7 は a=8..64 の57連続値**（対角線列 a=1..64・a=18..64 は T=a+7・最大 T=71）。タイトボックスは a=59: 33×58・a=60: 34×58・a=61: 34×61・a=62..63: 34×62・a=64: 34×64（**幅の階梯 32→33→34 が新出**）。入れ子 witness(a) ⊂ witness(a+1) は 58→64 の6ステップすべて成立（追加点 (32,55),(33,16),(20,60),(4,61),(33,58),(22,63) は method 記録と一致・S₆₄ := witness(64) は出版 S₅₈ を部分集合として含む）。S₆₄ のスライディングウィンドウ制限で対角は **cap(59,59) ≥ 68（a+9）・cap(60,60) ≥ 68・cap(61,61) ≥ 69** などが追加（334面の下限一斉更新は K2214 1830z追記・新規独立JS検証器で 334/334 WITNESS-OK・出版 verify_witness.py とも出版時点49/49一致）。キット `2d-diagonal-chain-ext-1830z-20261212`（6証人とも両述語 C(T,4) 全組検査違反0 + 出版独立述語 verify_witness.py で WITNESS-OK 6/6）。追加点は6ステップ中3つが最上段 y=a−1（a=59,60,63 は内部行・観測）。全称化は引き続き未証明。

**2015z 拡張（高速レーン）**: 同一の出版 extdiag_fast.js（改変ゼロ・出発点は出版 a=64 証人）で連鎖を **a=66 まで延長**（2ステップとも phase1 (+1点)・各2〜2.5分・決定的）。**cap(a,a) ≥ a+7 は a=8..66 の59連続値**（対角線列 a=1..66・a=18..66 は T=a+7・最大 T=73）。タイトボックスは a=65: 34×65・a=66: 34×66（幅の階梯の更新なし・高さのみ延長）。入れ子 witness(a) ⊂ witness(a+1) は 64→65→66 の2ステップとも成立（追加点 (24,64),(21,65) は method 記録と一致・S₆₅/S₆₆ は出版 S₆₄ を部分集合として含む・入れ子機械検証は a=28..66 の40ステップすべてに拡大）。S₆₅/S₆₆ のスライディングウィンドウ制限で **21面の下限を更新**（すべて新バンド b=65/66・各+1・cap(33,66) ≥ 71 など・K2214 2015z追記・独立JS検証器+出版 verify_witness.py の両系統で 21/21 WITNESS-OK）。キット `2d-diagonal-chain-ext-2015z-20261212`（2証人とも両述語 C(T,4) 全組検査違反0 + 出版独立述語 verify_witness.py で WITNESS-OK 2/2）。追加点は2ステップ中2つとも最上段 y=a−1（観測）。全称化は引き続き未証明。

**1958z 拡張（高速レーン）**: 同一の出版 extdiag_fast.js（改変ゼロ・出発点は出版 a=64 証人）で連鎖を **a=69 まで延長**（5ステップすべて phase1 (+1点)・各87〜110秒・決定的）。**cap(a,a) ≥ a+7 は a=8..69 の62連続値**（対角線列 a=1..69・a=18..69 は T=a+7・最大 T=76）。タイトボックスは a=65: 34×65・a=66: 34×66・a=67: 36×66・a=68: 36×68・a=69: 36×69（**幅の階梯 34→36 が新出**）。入れ子 witness(a) ⊂ witness(a+1) は 64→69 の5ステップすべて成立（追加点 (24,64),(21,65),(35,52),(32,67),(32,68) は method 記録と一致・入れ子機械検証は a=28..69 の41ステップすべてに拡大）。S₆₉ のスライディングウィンドウ制限で **318面の下限を更新**（完全 baseline に 2015z 21面を組み込み・cap(59,59) ≥ 69（a+10）・cap(65,65) ≥ 73（a+8）・K2214 1958z追記・独立JS検証器+出版 verify_witness.py の両系統で 318/318 WITNESS-OK）。**クロスレーン決定性**: 本レーンが独立に生成した a=65/a=66 証人は 2015z レーンの出版証人と完全一致（witness 配列・method・quadsScanned 全同）・2015z 21面は S₆₉ 表の値と 21/21 同値（独立再確認）。キット `2d-diagonal-chain-ext-1958z-20261212`（5証人とも両述語 C(T,4) 全組検査違反0 + 出版独立述語 verify_witness.py で WITNESS-OK 5/5）。追加点は5ステップ中4つが最上段 y=a−1（a=67 は内部行・観測）。全称化は引き続き未証明。

上限は補題Sで cap(8,8) ≤ 18。(11,11)@18 証人は容量（safe-set）の事実であり
11×11 空盤の game-theoretic 値とは無関係。verdicts 不消費。

**第三者検証（1735z・2026-12-12・長期レーン）**: xcheckキット
`2d-diagonal-chain-ext-1645z-thirdparty-xcheck-1735z-20261212` が1645zキット
（連鎖 a=29..51・218面下限更新）の全主張を検証 — **XCHECK_D2951 OK・
fetch-back byte-exact**。X1 pin 40/40（1555z証人 a=18..28 11件・1645z証人
a=29..51 23件+表5種・交叉pin: extdiag_fast.js 1d593d7c…/verify_witness.py
9c1346e3…/faces_improved 84d75bcb… は両キット同一）。X2 出版
verify_witness.py 再実行 24/24 WITNESS-OK・forbiddenQuads=0。X3 エンジン
決定性: a=28→29（4.8s）と a=50→51（68.9s）の両端ステップが出版証人と
byte-identical。X5 独立検証器 indep_verify_2951.js（det は 2×2小行列式
Laplace展開・float64厳密・BigInt cofactor展開と乱数3000+構成的ゼロ4件で
自己交叉試験・dihedral は原点中心・出版キットとコード共有ゼロ）:
**INDEP-VERIFY-OK** — 34証人（a=18..51・seed含む）C(T,4) 全走査
**4,953,256 quad 違反0**・タイトボックス23件一致・連鎖連続性33ステップ
すべて「純平行移動+1点」分解（method文字列の base/add 主張と整合）・
**218面frontierを witness族から全再計算して出版 verify_frontier2.json と
集合・T 完全一致 + 埋め込み証人218件を自前算術で再生成し det 全走査
違反0**（faces_improved2.json に依存しない構成的検証）・READMEハイライト
全確認（cap(19,28)≥36・cap(19,29)≥36=K2202未解決⑥肯定・cap(19,b≥30)≥37・
cap(29,49)=58=b+9 overfill・cap(22,b) b+7級ストリップ）・X-F extras対比
整合（a=29..40 は extras が上回り a=41..51 は連鎖が既知最良）。X-O 観測
補正は上記のとおり（数学的主張への影響なし・1710zキット主張4の「約8割」
引用にも及ぶ）。

**第三者検証（1805z・2026-12-12・長期レーン）**: xcheckキット
`2d-diagonal-chain-ext-1710z-thirdparty-xcheck-1805z-20261212` が1710z
アドエンダムキット（連鎖 a=52..58・28面下限更新）の全主張を検証 —
**XCHECK_1710 OK・0 BAD・fetch-back byte-exact**。X1 pin 40/40。
X2 連鎖証人 a=52..58 が独立述語（det[[x²+y²,x,y,1]]=0・float64厳密・
出版コードと無共有）で 7/7 妥当・seed 入れ子 51→52（追加点 (14,51) =
method 記録）・README 追加点観測 7/7 一致。X3 決定性記録
（det52_rerun.json）の witness・method・quadsScanned が extdiag_52 と
完全一致。X4 タイトボックス独立再計算 7/7 一致（a=52: 29×52・
a=53..58: 32×52..32×58・a=55 は 32×54）。X5 28面: baseline が出版
ソース（1645z 218面表+chain boxes 29..51+extras・1555z/1520z表は
被支配）から 28/28 一意再現・改善算術 28/28・fw3 埋め込み証人 28/28
が独立述語で妥定かつ連鎖証人の窓制限と点集合厳密一致・完全性
（監査範囲 w=29..32, b=max(w,49)..58 の40面で改善集合が出版28面と
厳密一致・取りこぼし0・過剰主張0）・overfill 算術（(32,52)=60・
(32,54)=62）確認。X6 verify_witness_52to58.txt 7/7 整合。

### 4. cap(7,7)=14 の三重独立確認

colprof4（プロファイル+和刈り・bitOf修正）で:
- UNSAT@15: **686,004 nodes・23s 完走**（出版 v3 一般DFS 両順序
  167,864,781n / 140,677,084n の 1/200 以下の構造化完走）。
- SAT@14: **28,074 nodes で出版証人を逐語再発見**（陽性対照）。
3実装系（v2一般/v3一般/colprof4）で cap(7,7)=14 が確定。

## 較正

修正版 colfull4: (4,9)@12 SAT 1,266n（出版12と一致）, (5,11)@15 UNSAT
218,022n（出版14と一致・K2161 の健全化）, (5,12)@15 SAT 3,501n（出版15と一致）。
修正版 colprof4: (6,6)@12 UNSAT 90,852n（出版11と一致）, (6,9)@14 SAT
1,909n, (7,7)@14 SAT（出版証人逐語一致）, (7,7)@15 UNSAT（出版と一致）。
決定的: 主要実行の2回実行で node 数完全一致（キット output/determinism.txt）。
（上記はすべて n≤64。n>64 の colfull4/colprof4 実行は K2164 のとおり
不健全で、(6,13)@18 は偽UNSATだった。）

## エピステミック状態

- cap(6,9)=14: 完全列挙（UNSAT@15 完走 + SAT 証人両述語検証 + 下方遺伝）。
- position(6)=13: 完全列挙（(6,12)@18 UNSAT 完走（colfull5）+
  (6,13)@18 SAT 完走（colfull5・witness 両述語検証）・cap(6,13)=18=3a）。
  **出版時の position(6)=14 は erratum で修正**（根拠の (6,13)@18
  colfull4 UNSAT は偽——K2164）。
- cap(6,10)=15: 完全列挙（SAT@15 証人 + UNSAT@16 完走・再実行一致）。
- cap(6,11)=16・cap(6,12)=17: 完全列挙（SAT witness + colfull5/colprof5
  UNSAT 完走・健全エンジン）。
- cap(8,8) ≥ 15: 構成的証人（有限全検査）。上限 ≤18 は K2159（紙）。
- 対角線連鎖 cap(a,a) ≥ a+7（a=8..69・62連続値）: 構成的証人。全称化は未証明。
- cap(7,7)=14: 三重独立確認。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は
  chain owner 専限。check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補・修正後）

1. **解決（2026-12-12 1415z・K2201）**: (8,8)@16 colprof5 UNSAT 完走
   25,943,951n（timeout なし）で **cap(8,8)=15**。下限は本項 §3 の構成証人
   （2通り・独立述語で再検証済み）。
2. a=7 行: cap(7,12) ∈ [18,20]（K2180 の SAT@18 証人で下限18・
   (7,12)@21 colfull5 UNSAT 964,973n 完走で上限20・@19/@20 完走待ち）・
   **position(7) ≥ 14（解決・2026-12-12 1215z amend）**: (7,13)@21 colfull6
   sym UNSAT 完走 2,354,704n（K2163）で cap(7,13) ≤ 20、(7,12)@21 UNSAT
   と併せて position(7) ≥ 14。確定は (7,14)@21 完走待ち（SAT なら
   position(7)=14・UNSAT なら ≥15）。
3. 対角線連鎖の帰納構成の紙証明（∀a≥8 で cap(a,a) ≥ a+7?）。a=18 以降の延長は
   **解決（2026-12-12 1555z/1605z/1645z）**: a=18..28（1555z）・a=29..35
   （1605z・1645z高速レーンが証人一致を機械照合）・a=36..51（1645z高速
   レーン）を extdiag_fast で構成（全ステップ phase1 (+1点)・計44連続値・
   キット 2d-diagonal-chain-ext-{1555z,a29-35-1605z,1645z}-20261212・§3）・
   a=52..58（1710z高速レーン・計51連続値・キット
   2d-diagonal-chain-ext-1710z-20261212・§3）・
   a=59..64（1830z高速レーン・計57連続値・キット
   2d-diagonal-chain-ext-1830z-20261212・§3）・
   a=65..66（2015z高速レーン・計59連続値・キット
   2d-diagonal-chain-ext-2015z-20261212・§3）・
   a=67..69（1958z高速レーン・計62連続値・キット
   2d-diagonal-chain-ext-1958z-20261212・§3）。
   紙証明（全称化）は未解決のまま（1735z: 連鎖が単一の成長集合 S（入れ子機械検証・K2214）と判明したため、全称証明は無限成長集合の構成に帰着）。
4. position 系列 3,5,7,9,12,13 の一般則: 補題S下界との差 0,0,1,1,3,2 の
   構造説明。a=5 の +3 と a=6 の +1 の非単調なずれ。
