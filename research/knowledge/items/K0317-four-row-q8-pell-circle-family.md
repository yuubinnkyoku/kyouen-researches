successfully downloaded text file (SHA: 2ca74b260ca166d089c826a6a249a6465a342eb0)---
id: K0317
title: 四連続整数行を2点ずつ通る8点円には無限Pell族がある
kind: proposition
status: proved
topics: [geometry, rectangles, variants]
aliases: []
relations:
- type: supports
  target: K0077
  note: 4×m・q=8では非局所円が無限に現れても早い安定化と両立する
artifacts:
- path: research/experiments/fixed-width/reports/q48-pell-circle-family.md
  role: proof
  note: Pell方程式による無限構成と最初の非局所例の証明
  commit: 49891aaf2d402436b9581296ec91b52769e687d6
- path: research/experiments/fixed-width/output/q48_pell_family.json
  role: data
  note: 最初の例と有限検算
  commit: 49891aaf2d402436b9581296ec91b52769e687d6
- path: research/experiments/fixed-width/scripts/q48_pell_family.py
  role: verifier
  note: Pell再帰・座標・円方程式・行列式の再現検査
  commit: 49891aaf2d402436b9581296ec91b52769e687d6
- path: research/experiments/fixed-width/reports/q48-pell-foliation-two-new-families-20261015.md
  role: proof
  note: 既知の二つの新型から異なる傾きのPell無限族を構成
- path: research/experiments/fixed-width/scripts/q48_pell_foliation_20261015.py
  role: verifier
  note: 二族の正規形、Pell反復、円方程式、全四点行列式を整数検査
- path: research/experiments/fixed-width/reports/q48-circle-gap-2000000-20261015.md
  role: proof
  note: 最大弦長2000000までの11型の有限完全分類
- path: research/experiments/fixed-width/output/q48_circle_census_2000000_20261015.csv
  role: data
  note: 200万上限の完全列挙で得た弦長型
- path: research/experiments/fixed-width/scripts/q48_circle_census_increasing_ab_2000000_20261015.cpp
  role: verifier
  note: (d0,d1)から行う独立整数全列挙
- path: research/experiments/fixed-width/scripts/q48_circle_census_increasing_ac_2000000_20261015.cpp
  role: verifier
  note: (d0,d2)から行う独立整数全列挙
- path: research/experiments/fixed-width/reports/q48-mod27-chord-classification-20261015.md
  role: proof
  note: 法27の全称必要条件と最大弦長300万までの有限完全分類
- path: research/experiments/fixed-width/scripts/q48_mod27_circle_census_20261015.cpp
  role: verifier
  note: 最大弦長300万までの剰余篩付き完全列挙
- path: research/experiments/fixed-width/scripts/q48_bc_independent_20261015.cpp
  role: verifier
  note: 中央二弦長から行う独立列挙、250万まで照合
- path: research/experiments/fixed-width/output/q48-patterns-B3000000-20261015.csv
  role: data
  note: 最大弦長300万の有限列挙結果
- path: research/experiments/four-row-q8-chord-gauss-20261211/README.md
  role: proof
  note: ガウス整数因数分解による独立完全列挙（3実装交叉検査）と最大弦長1.52×10⁸完全分類・9型・C8九項公式・新種シードF8（第4の無限Pell族）
- path: research/experiments/four-row-q8-chord-gauss-20261211/scripts/fast3.js
  role: verifier
  note: セグメント篩版ガウス列挙（第2ラウンド）・最大弦長5.8×10⁹完全分類・12型・C8十二項公式・新種シードF10/F11（第5・第6の無限Pell族）・Pell 9/1 n=6的中
- path: research/experiments/four-row-q8-chord-gauss-20261211/scripts/verify_k12.js
  role: verifier
  note: 12型の BigInt 独立検証（第2差分系・foliation・D非平方isqrt・8点円方程式・70行列式・C8十二項公式照合）
---

# 四連続整数行を2点ずつ通る8点円には無限Pell族がある

Pell方程式
`u^2-10v^2=1`
の解から、四連続整数行を各2格子点ずつ通る円を無限に構成できる。半径と必要列数は無限に増える。

この族で最初の非局所的な8点円が盤内に全て現れるのは4×74で、8点中7点を含める最小盤は4×69。これらの「最初」は弦長の有限完全分類で確認されている。

従って4行盤では、十分長くしても局所円以外が消えるわけではない。K0077の早い安定化M_{4,8}=11は、円型そのものの消滅ではなく、少数石から塞げる点数の上界によって成立する。

## Additional exact finite circle census (2026-10-14)

The complete integer-chord enumeration through maximum horizontal span 2773 finds exactly five patterns: (1,3,3,1), (35,51,63,73), (73,63,51,35), (1331,1935,2391,2773), and (2773,2391,1935,1331). Consequently, for every 1 <= m <= 2774 the exact number of eight-point circles on four consecutive rows is max(0,m-3)+2*max(0,m-73)+2*[m=2774]. In particular, the second Pell-family circle at width 2774 is the first new type after width 74; no intermediate types occur. The total number of forbidden eight-point subsets is 4*binom(m,8) plus this circle count. This is a finite complete classification, not an unbounded classification of all circles.

Proof and two independent integer enumerators: research/experiments/fixed-width/reports/q48-circle-gap-2774-20261014.md, research/experiments/fixed-width/scripts/q48_circle_gap_2774_20261014.py, and research/experiments/fixed-width/scripts/q48_circle_gap_2774_independent_20261014.cpp. The original infinite Pell-family theorem above is unchanged.

## 1000001列までの有限完全分類（2026-10-15）

整数弦長の平方数条件を二つの異なる変数対で完全列挙した結果、`1<=m<=1000001` で4行8点円の弦長型は7種類のみである。既存の5型のほかは `(50543,73479,90795,105301)` とその上下反転であり、**105302列の次の新型は1000001列まで出現しない**。

この範囲での円数は、`[x]_+=max(0,x)` として
`C8(m)=[m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+`。
1000001列で `C8=6783710`。法4032と法2016の平方剰余必要条件でそれぞれ枝刈りした独立C++全探索が、最大弦長1000000まで全7型で一致した。数学的な整数弦長への還元と独立検証の詳細は `research/experiments/fixed-width/reports/q48-circle-gap-1000000-20261015.md`、再現コードは同ディレクトリの `scripts/q48_circle_census_mod4032_20261015.cpp` と `scripts/q48_circle_census_ac_mod2016_20261015.cpp`、結果は `output/q48_circle_census_1000000_20261015.json` を参照。

## 2000001列までの有限完全分類（2026-10-15）

最大弦長2000000以下では、局所型 `(1,3,3,1)` と増加5型およびその上下反転の計11型に限る。増加型の初出盤長は74、2774、105302、1067654、1893728列である。したがって

`C8(m)=[m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+ + 2[m-1067653]_+ + 2[m-1893727]_+`

は `1≤m≤2000001` で厳密。最大弦長2000000までの `(d0,d1)` 列挙と `(d0,d2)` 列挙が11型で一致し、別の整数座標復元検査も全770個の四点行列式を照合した。

## 3000001列までの追加有限監査（2026-10-15）

法12096の平方剰余篩を使う完全列挙では最大弦長3000000まで新型はなく、同じ11型だけだった。異なる `(d1,d2)` 列挙との照合は250万まで、100万では従来の法4032走査とも一致した。300万上限の分類は有限計算であり、3000002列以上の新型不存在を主張しない。

## 追加の無限Pell族（2026-10-15）

有限分類で得た弦長型 `(445465,715719,908883,1067653)` と `(98119,1096275,1547259,1893727)` は既存の `9/1` 傾きと異なる `47/6`、`53/12` の傾きを持ち、それぞれ別の無限Pell族を作る。具体族の正値・奇数性・単調性は整数Pell変換で全世代について示されている。任意の非局所円が無限族へ延長するという、より強い全称命題はK0431に分けて記録する。

## 1.52×10⁸列までの完全分類とガウス整数による独立列挙（2026-12-11）

弦長型の第2差分条件 `s_0²=2s_1²−s_2²−8`・`s_3²=2s_2²−s_1²−8`（k 偶数不可は
mod 8/16 紙証明——K2140 アメンド 4 (a)）に対し、各奇数 `s_1` で
`N=2(s_1−2)(s_1+2)` の2平方和分割をガウス整数 ℤ[i] の因数分解で全列挙する
**手法として独立**な列挙（既存の (d0,d1)/(d0,d2)/中央二弦長/法篩の各列挙と
非依存・O(L·polylog)）により、最大弦長 1.52×10⁸（m ≤ 152,000,001）を完全分類
した。**3×10⁶ を超える範囲の完全分類は本列挙が初**。

増加型はちょうど **9 型**。既知の 6 型（局所 + 5 増加型）に加え:

- `(1919303,2790267,3447819,3998665)` — **Pell 9/1 族 n=4**。Pell 表
  (u,v)=(1039681,328776) からの独立計算と桁まで一致（census 範囲外で
  Pell 予測が完全列挙で初めて確認された）。初出 3,998,666 列。
- `(5371183,43796547,61704339,75476575)` — **新種シード（第4の無限 Pell 族）**。
  傾き (A,B)=(181273,40152)・(L,M)=(223,291)・P=A²−B²=31,247,717,425・
  Q=A²−9B²=18,350,252,593・QM²−PL²=8・D=PQ=573,403,507,703,437,533,025 は
  非平方なので、foliation 定理（上記「追加の無限Pell族」）により独自の
  無限族を生成する。初出 75,476,576 列。
- `(72882971,105956667,130926327,151843969)` — **Pell 9/1 族 n=5**。
  (u,v)=(39480499,12484830) から独立計算と一致。初出 151,843,970 列。

したがって `1 ≤ m ≤ 152,000,001` で

`C8(m)=[m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+ + 2[m-1067653]_+
+ 2[m-1893727]_+ + 2[m-3998665]_+ + 2[m-75476575]_+ + 2[m-151843969]_+`

が厳密（計算機有限全称）。C8(1000001)=6,783,710 は従来値と一致。検証は
3実装交叉検査（帯制限2重ループ・Number/BigInt ガウス・L=301..10⁷ で同一解
集合）・rep 列挙の直接全列挙照合（s_1 ≤ 200,000 の全奇数 99,999 個）・
9型の BigInt 円方程式・70 lifted determinant 検査・C8 出版値照合。
キット: `research/experiments/four-row-q8-chord-gauss-20261211/`。

**regime 構造への接続**: census regime 境界（K2141/K2143 が利用）は型の d₃
そのものであり、新3型により境界は 73, 2773, 105301, 1067653, 1893727 に加え
3998665, 75476575, 151843969 まで拡大する。型目録=regime 構造の仮定
（census 内 5/5 で成立）の下で、regime 7/8/9 は m = 3,998,666 / 75,476,576 /
151,843,970 開始と予測される（条件付き予測・全称主張ではない）。

10⁹ 超は未探索（9/1 n=6 は d₃≈5.77×10⁹）。エピステミック状態は不変
（完全分類は計算機有限全称・11×11 空盤は UNKNOWN・verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・check.py/build.py 未実行・パソコン到達不可）。

## 5.8×10⁹列までの完全分類・新種シード2件とPell 9/1 n=6（2026-12-11・第2ラウンド）

第1ラウンドのガウス整数列挙をセグメント篩化した（fast3.js）: 窓 2²¹ 奇数ごとに
奇数 `n ∈ [s_1−2, s_1+2]` を `Pmax=⌈√(s_{1,max}+2)⌉` 以下の素数で篩い、
余因子は `n ≤ Pmax²` より素数と保証。`sqrt(−1) mod p` は QNR からの
`g^{(p−1)/4}`（Tonelli 相当・mulmod 2¹⁶ 分割で p < 2³³ 厳密）、Cornacchia で
`a²+b²=p` を復元。ガウス積 DFS は Number 厳密（累積積のノルムは常に N の約数
→ 成分 ≤ √N < 2³⁴、部分積 < 2⁵¹）かつ**半列挙**（共役軌道 j↔e−j を
ちょうど1回）で重複を構造的に排除。第2式は float 前フィルタ→BigInt 厳密確認。
交叉検査: L=10⁷ で既知 7 型・L=1.52×10⁸ で第1ラウンドの 9 型と完全一致。

**s_1 ≤ 5,799,999,999（奇数 29 億個）を完全走査し、s₂ ≥ s₁ の型はちょうど 12 型**（厳密増加 11 型+回文局所型 1 型）。
新規 3 型:

- `(104283971,201117543,264615543,315585971)` — **新種シード（第5の無限 Pell 族）**。
  傾き (A,B)=(19837,3000)・(L,M)=(10583,11739)・P=A²−B²=384,506,569・
  Q=A²−9B²=312,506,569・QM²−PL²=8・D=PQ=120,160,828,636,151,761 は非平方
  → foliation 定理により独自の無限族。初出 315,585,972 列。
- `(95674445,1245870399,1759327287,2153664773)` — **新種シード（第6の無限 Pell 族）**。
  傾き (A,B)=(314417,71772)・(L,M)=(3577,4779)・P=93,706,829,905・
  Q=52,497,070,033・QM²−PL²=8・D=PQ=4,919,334,012,093,203,736,865 は非平方。
  初出 2,153,664,774 列。
- `(2767633595,4023563079,4971752607,5766072157)` — **Pell 9/1 族 n=6**。
  独立計算（(M,L)=(1499219281,474094764)・M²−10L²=1・pell78.js）の予測と
  桁まで一致。初出 5,766,072,158 列。

したがって `1 ≤ m ≤ 5,800,000,000` で12項公式

`C8(m)=[m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+ + 2[m-1067653]_+
+ 2[m-1893727]_+ + 2[m-3998665]_+ + 2[m-75476575]_+ + 2[m-151843969]_+
+ 2[m-315585971]_+ + 2[m-2153664773]_+ + 2[m-5766072157]_+`

が厳密（計算機有限全称）。C8(2774)=8175・C8(1000001)=6,783,710・
C8(2000001)=15,860,954 は従来値と一致（verify_k12.js）。
境界ステップ値は 19/21/23（m=315,585,972 / 2,153,664,774 / 5,766,072,158）。

**regime 構造**: 型目録=regime 構造の仮定（census 内の境界 5/5 で成立）の下で、
regime 10/11/12 は m = 315,585,972 / 2,153,664,774 / 5,766,072,158 開始と予測
（条件付き予測・全称主張ではない）。

**Pell 9/1 族の先の予測（事前登録）**: n=7 は
`(105097193639,152789440335,188795672739,218958897997)`（初出約 1.05×10¹¹ 列・
(M,L)=(56930852179,18003116202)）、n=8 は
`(3990925724687,5801975169651,7169263811475,8314672051729)`（約 4×10¹² 列）。
pell78.js で eq/奇数/単調を確認済み。次回 census 拡張の検証対象。

検証: 12 型すべて BigInt で第2差分系・foliation 正規形（QM²−PL²=8・D 非平方は
isqrt で確認）・8点円方程式・70 通り4点 lifted determinant・3点非共線
（verify_k12.js・拡張 analyze.js、ALL PASS）。fast3.js は L=10⁷/1.52×10⁸ で
従来 census と完全一致。エピステミック状態は不変（完全分類は計算機有限全称・
11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
check.py/build.py 未実行・パソコン到達不可）。

## 種族のPell単元の厳密決定と次世代の非到達性（2026-12-11・第3ラウンド）

第2ラウンドの12型のうち非9/1の5シード族（F5/F6/F8/F10/F11）の生成単元を
連分数周期の完全計算で厳密決定した
（キット: `research/experiments/four-row-q8-pell-units-20261211/`）。
各シード族の foliation 正規形から `P=A²−B²`・`Q=(A²−9B²)/g²`・`D=PQ`（非平方）
を復元し、`√D` の連分数周期 T を全ステップ不変式 `d|(D−m²)` 検査・2T 状態再現
つきで計算。5族すべて `D ≡ 1 (mod 8)` から半整数単元を排除し、
`p_{T−1}+q_{T−1}√D` をプロダクトツリーで厳密材料化して `U²−DV²=±1` を
BigInt 検証、次世代 `(L',M')=(U₊L+QV₊M, U₊M+PV₊L)` の
`QM'²−PL'²=8`・第2差分 `−8/−8`・厳密増加・全奇数を全検査した:

| 族 | (A,B) | D=PQ | T（偶奇） | 生成単元桁数 | 次世代 d₃ 桁数 |
|---|---|---:|---|---:|---:|
| F5 | (47,6) | 4,096,105 | 112（偶） | 67 | 73 |
| F6 | (53,12) | 4,032,145 | 103（奇）→ε₊=ε₋² | 121 | 127 |
| F8 | (181273,40152) | 5.73×10²⁰ | **14,097,669**（奇）→ε₊=ε₋² | **14,534,363** | **14,534,371** |
| F10 | (19837,3000) | 1.20×10¹⁷ | **480,716**（偶） | **247,895** | **247,903** |
| F11 | (314417,71772) | 4.92×10²¹ | **6,264,578**（偶） | **3,228,625** | **3,228,634** |

F5/F6 の単元・次世代弦長（73/127桁）は q48 レポート（2026-10-15）の出版値と
完全一致（交叉検証）。**F8/F10/F11 の単元は本ラウンドが初決定**で、
次世代 d₃ は sha256・head/tail フィンガープリント固定。

norm+1 単元群は ⟨ε₊⟩（循環）なので軌道は `{ε₊^k·(L,M)}` と完全に書け、
L は単調増大（q48 レポート）。よって**シードの次の軌道要素はちょうど
ε₊·シード**であり、その d₃ が上記桁数になる。F8/F10/F11 の次の寄与は
10^247902〜10^14543370 台に現れ、**第2ラウンドの経験的境界（走査比
132/28.8/4.7 超過）を構成的事実に格上げ**した: これら3族の census 寄与は
シード1点で実用上封鎖（シードの軌道最小性・他軌道の非介入は census
5.8×10⁹ 有限全称に条件付き・2実装で確認）。9/1 族（g=3・M²−10L²=1・
単元 19+6√10）は引き続き密で、n=7 は pell_calib.js（pell78.js と独立）の
再計算で事前登録値
`(105097193639,152789440335,188795672739,218958897997)` と桁まで一致。

さらに独立実装 seg_census.js（BigInt ガウス積・再開機能つきセグメント篩）で
第2ラウンドの12型分類を交叉検証した: L=10⁷/10⁸/1.52×10⁸ で fast2 出版統計・
解集合と EXACT 一致、Cornacchia vs π_X は全 1 mod 4 素数 ≤ 10⁶（39,175個）で
ALL MATCH、**L=5,766,072,157（奇数 28.8 億個）を完全走査し解はちょうど12型**
（SOL は第2ラウンドの12型と出現順・値とも完全一致・最終
(2767633595,4023563079,4971752607,5766072157) = Pell 9/1 n=6）。
全12型の d₃ ≤ 5,766,072,157 から「d₃ ≤ 5,766,072,157 の型はちょうど12型」が
独立に従う。C8 十二項公式の C8(2774)=8175・C8(1000001)=6,783,710・
C8(2000001)=15,860,954・境界ステップ 19/21/23・境界直前 17/19/21=1+2k 構造も
c8_check2.js で再確認。

エピステミック状態は不変（単元決定は全称厳密・12型分類は計算機有限全称・
11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain owner 専限・
check.py/build.py 未実行・パソコン到達不可）。
