---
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
