---
id: K1916
title: s_3..s_7の機械確定（k=4行・7×7 k=5行の完全排除とk≤3全称補題）とn3..n7全17行の統一構造センサス（非自明安定化群34軌道中32がrot180・鏡映型は最小行のみ・JS/Python 2系一致）
kind: proposition
status: computed
topics:
- maximal-safe
- minimum-maximal-size
- finite-complete-enumeration
- independent-verification
aliases:
- s3 s4 s5 s6 s7 machine closure lower rows
- all-rows structure census n3-n7
relations:
- type: depends_on
  target: K0030
  note: 出版済みn3..n6行分布（本項はそのk=4列と7×7 k=4,5行で補完し、n7行はk=6,7,8を既知として用いる）
- type: depends_on
  target: K0032
  note: s_8=8と三点補完上界の方法（maxCurveSize計数境界は本項でn=3..8に機械適用）
- type: depends_on
  target: K0033
  note: s_9=9（s_n列の既知端点）
- type: depends_on
  target: K1907
  note: 7×7 k=8行（3,722軌道）の出版データ
- type: depends_on
  target: K1911
  note: 単一行構造センサスの手法と7×7 k=8センサス結果
- type: depends_on
  target: K1913
  note: 最大行センサスの手法とn4k7/n5k9/n6k11の結果
artifacts:
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/brute_maximal.js
  role: verifier
  note: カタログ・枝刈り・D4に依存しない独立全列挙検証器（座標幾何直接判定）
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/census_all_rows.js
  role: solver
  note: n3..n7全17行の統一構造センサス
- path: research/experiments/maximal-exhaustive-validation-20261208/scripts/verify_census_all_rows.py
  role: verifier
  note: センサス全指標のPython第二実装（12行全指標一致）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/census_all_rows.json
  role: data
  note: 全17行のセンサス結果
- path: research/experiments/maximal-exhaustive-validation-20261208/output/brute_row_verification.json
  role: data
  note: 独立全列挙検証21行の統合結果（すべて公表値・search2.jsと一致）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n3_k4.json
  role: data
  note: 新規空行（DONE nodes=26 witnesses=0）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n4_k4.json
  role: data
  note: 新規空行（DONE nodes=102 witnesses=0）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n5_k4.json
  role: data
  note: 新規空行（DONE nodes=375 witnesses=0）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n7_k4.json
  role: data
  note: 新規空行（DONE nodes=2526 witnesses=0）
- path: research/experiments/maximal-exhaustive-validation-20261208/output/maximal_n7_k5.json
  role: data
  note: 新規空行（DONE nodes=28498 witnesses=0）
---

# s_3..s_7の機械確定とn3..n7全行の統一構造センサス

## 下位行の完全排除とs_nの確定

search2.js（幅制約なし、カタログ入力）で未列挙の下位行5つを完全列挙した。すべてDONE・0証人: 3×3 k=4（26節点）、4×4 k=4（102節点）、5×5 k=4（375節点）、7×7 k=4（2,526節点）、7×7 k=5（28,498節点）。

補題（全称・証明つき）: どのn×n（n≥3）にも石数3以下の極大安全集合は存在しない。石数2以下では追加後に高々3石となり禁止4点組が生じない。石数3では、極大性は全ての盤外点が3石ちょうどを載せる曲線上にあることを要求し、そのような曲線はこの3点組を通るただ一つの曲線（共線なら直線、そうでなければ円）に限られる。直線は高々n < n²点、円は各横行（直線）と高々2点で交わるので高々2n < n²点しか含めず、全格子点を覆えない。よってs_n ≥ 4（全n≥3）。

k=4の計数境界（証明つき・maxCurveSizeはカタログ機械値）: 安全な4石集合の4つの3点組はそれぞれ異なる曲線を定め（2組が同一曲線なら4石がその曲線上で不安全）、各曲線はちょうど3石を含み高々maxCurveSize(n)−3個の非石点を覆う。極大性にはn²−4個の非石点の全被覆が必要なので n²−4 ≤ 4(maxCurveSize(n)−3) が必要。n=3: 5 > 4·1、n=5: 21 > 4·5、n=6: 32 > 20、n=7: 45 > 20、n=8: 60 > 36 といずれも不成立で境界のみで排除される。n=4のみ 12 ≤ 20 で境界不成立であり、完全列挙（102節点・0証人）で排除した。よってn=3..8のどの盤にもk=4の極大安全集合は存在しない。

以上と出版済み行（n6k4/k5=0、n7k6=0、非空最小行 n3k5=8軌道・n4k5=22軌道・n5k5=1軌道・n6k6=1軌道・n7k7=2軌道）を合わせ、s_3=5、s_4=5、s_5=5、s_6=6、s_7=7 が両側機械検証で確定する。既知のs_8=8（K0032）・s_9=9（K0033）と併せて s_3..s_9 = 5, 5, 5, 6, 7, 8, 9。s_10..s_13レーンには触れていない。

## 独立全列挙検証

brute_maximal.js はカタログ・枝刈り・D4正準化のいずれにも依存しない第二実装で、全C(n²,k)部分集合を座標幾何の直接判定（向き判定3件+非共線3点組の円方程式）で安全・極大を検査する。21行すべてでsearch2.js完全列挙および公表値と一致した: 新規5空行（n3k4・n4k4・n5k4・n7k4・n7k5）は0、既報の空行 n6k4/k5・n7k6・n8k4/k5 も0、非空行は n3k5=56・n4k5=176・n4k6=688・n4k7=64・n5k5=4・n5k6=1136・n5k7=11280・n5k8=4340・n5k9=100・n6k6=8・n6k7=3952。これにより s_7=7 の下側（k=4,5,6すべて空）も本項の実装内で独立に確認された。

## 全17行の統一構造センサス

K1911（7×7 k=8単行）とK1913（最大行3つ）の手法をn=3..7の全非空行17行（49,668軌道・397,208配置）に拡張した。全代表の安全性・極大性を再検証（不安全0・非極大0・軌道重複0・4点共線違反0）、軌道サイズ和は全行で出版総数と一致。Python第二実装が12行全ての指標（軌道数・総数・安定化群・対称型・中心・共線ヒストグラム・辺・角）を再現した。

有限盤で観測された構造則:

1. 安定化群の位数は全49,668軌道中せいぜい2で、位数4以上は存在しない。
2. 非自明安定化群は34軌道: 32軌道がrot180、2軌道が鏡映（3×3 k=5のid+reflHと5×5 k=5のid+reflH）。鏡映型は最小行（k=s_n）にのみ現れ、k>s_nの全行で非自明安定化群はrot180のみ（32/32）。対角鏡映型は一度も現れない。
3. 最小行の具体形: 5×5 k=5は単一軌道・4配置のT字型（reflH対称・中心石なし・三点共線2組・2辺接触）。6×6 k=6は単一軌道・8配置（自明安定化群・三点共線2組・4辺接触）。7×7 k=7は2軌道・16配置（三点共線2〜3組、片軌道は1辺のみに接触）。
4. 三点共線ゼロの配置は、最大行 n4k7/n5k9/n6k11（K1913）と最小行 n5k5/n6k6/n7k7（いずれも最小2組）には存在せず、3×3 k=5（8配置）・n4k5/k6・n5k6..k8・n6k7..k10・n7k8（268配置）には存在する。3×3 k=5は最大行でありながらゼロ配置を持つ唯一の例外で、K1913の最大行パターンの小盤例外にあたる。
5. 7×7 k=8にはどの辺にも接触しない完全内部配置が32個存在する。
6. 奇数盤の中心占有は最小行では一度も起きない（n5k5・n7k7とも0軌道; 3×3 k=5は例外で6/8軌道が中心を含む）。

## エピステミック状態

n≤7の有限完全列挙とその2実装検証であり、n≥8への外挿はしない。ただし補題（s_n≥4）とk=4計数境界は全n≥3の証明である。s_n列の主張は下位側の機械排除と上位側の出版非空行の組み合わせに限定し、s_10..s_13には言及しない。check.py/build.pyは未実行（repo checkoutなし・慣例開示）。
