---
id: K2058
title: 4行8点円の弦長型は最大弦長1.52e8まで17型。第4のPell傾き181273/40152を発見
kind: proposition
status: proved
topics: [geometry, rectangles, variants]
aliases: []
relations:
- type: extends
  target: K0317
  note: 弦長型censusを300万から1.52e8へ拡張、新傾きの無限族を追加
- type: supports
  target: K2053
  note: regime 7/8/9 定数 C_k = 10^4(8k-6)/(2k-1)、c_k = 16(k-1)+4(2k-1)^2/(4k-3) の適用範囲を17型カタログへ拡張
- type: supports
  target: K2055
  note: IE深さ≤4 (M1) の17型カタログへの拡張（depth-5探索全9代表 found 0・本アメンドで記録）
- type: related
  target: K2063
  note: f10（9/1第6世代）の厳密確定・無条件C8下界項・19型オフセット代数は独立項目K2063として出版
- type: related
  target: K2064
  note: mod-27署名の完全分類（ちょうど4類・(19,0,0,19)の双条件キャラクタ化9|L/9|M・slopeレベル障害・Z₃点・適格傾きA≤10000窓内排除）は独立項目K2064として出版
artifacts:
- path: research/experiments/four-row-q8-census-152m-20261210/README.md
  role: proof
  note: 手法・厳密性解析（2^53障害）・結果・regime定数・アメンド1（A〜H）の全文
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/census_reps_exact.js
  role: verifier
  note: 主列挙器（W1ループ・厳密ペア演算）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/census_reps_w2_exact.js
  role: verifier
  note: 独立列挙器（W2ループ・厳密ペア演算）、B=1.52e8で17型完全一致
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/offset_algebra_17.py
  role: verifier
  note: 17型136対の共有構造検証（Q1/Q2/L3/S16/U全PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/normal_form_families.py
  role: verifier
  note: 正規形・傾き・世代・mod-27の厳密検証
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/gen6_91_verify.py
  role: verifier
  note: 9/1族世代構造・mod-27軌道周期定理の機械検証（K2063と共有）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/known_slopes_finite_check.py
  role: verifier
  note: 既知4傾きの奇パリティ窓内完全排除（1.52e8 < d <= 5,766,072,156）・census-B交叉検証
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/even_parity_check.py
  role: verifier
  note: 既知3傾き（g=1）の偶数弦テンプレート窓内完全排除（=2族方程式の全走査）・9/1はパリティ定理
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/cf_f8.py
  role: verifier
  note: f8族Dの連分数周期 p=14,097,669・既知3族の基本単元再計算（K0317出版単元と厳密一致）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/f8_orbit_mod27.py
  role: verifier
  note: f8軌道のmod-27サイクル（ε₁ mod 27 = (19,3)・周期9・3クラスのみ）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/offset_algebra_20.py
  role: verifier
  note: 20型861対（第7世代f11追加）の共有構造検証・K_f11項自動導出（全PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/closed_form_kterms.py
  role: verifier
  note: 2共有|d2|とK項閾値の一般閉形式（全傾き族）の28組機械検証（ALL PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/scripts/center_distinctness.py
  role: verifier
  note: 4中心値の無条件相異定理（閉形式の仮定削除・8295既約対の恒等式検証・ALL PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/census_152m_output.txt
  role: data
  note: 17型の全リストと実行統計
- path: research/experiments/four-row-q8-census-152m-20261210/output/depth5_all_reps.log
  role: data
  note: 17型depth-5探索全9代表ログ（found 0・M1拡張）
- path: research/experiments/four-row-q8-census-152m-20261210/output/known_slopes_finite_check.log
  role: data
  note: 既知傾き窓内排除の全走査ログ（ALL PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/even_parity_check.log
  role: data
  note: 偶数パリティチェック全走査ログ（ALL PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/offset_algebra_20.json
  role: data
  note: 20型861対の共有構造レポート（ALL CHECKS PASS・regime building blocks込み）
- path: research/experiments/four-row-q8-census-152m-20261210/output/center_distinctness.txt
  role: data
  note: 無条件相異定理の機械検証ログ（ALL CENTER-DISTINCTNESS CHECKS PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/cf_f8_validation.txt
  role: data
  note: f8 CF周期の交叉検証（既知3族の出版単元と厳密一致・ALL CF VALIDATION CHECKS PASS）
- path: research/experiments/four-row-q8-census-152m-20261210/output/cf_f8.log
  role: data
  note: f8 D=PQ 連分数周期 p=14,097,669 の完走ログ（約10秒・1.4M steps/s）
- path: research/experiments/four-row-q8-census-152m-20261210/output/gen6_91_verify.txt
  role: data
  note: 9/1族第1〜8世代・mod-27署名周期9の機械検証ログ
- path: research/experiments/four-row-q8-census-152m-20261210/output/f8_orbit_mod27.log
  role: data
  note: f8軌道のmod-27サイクル追跡（ε₁ mod 27=(19,3)・周期9・3クラス・(19,0,0,19)不出現）
- path: research/experiments/four-row-q8-census-152m-20261210/output/closed_form_kterms.txt
  role: data
  note: 2共有オフセット・K項閾値の一般閉形式28組の機械検証ログ（ALL MATCH）
- path: research/experiments/four-row-q8-census-152m-20261210/output/depth5_summary.json
  role: data
  note: 9代表depth-5探索の集約JSON（total_found=0・ノード数・所要時間・assert込み）
---

# 4行8点円の弦長型は最大弦長1.52e8まで17型。第4のPell傾き181273/40152を発見

最大弦長 `B = 152,000,000` までの4行8点円弦長型の有限完全列挙（2つの独立ループ変数・厳密整数演算・突き合わせ完全一致）は**17型**を返す。新規3型とその鏡像を含む：

- `f7 = (1919303, 2790267, 3447819, 3998665)`：9/1族第4世代（Pell `(M,L)=(1039681,328776)`）。初出盤長 `m7 = 3,998,666`。
- `f8 = (5371183, 43796547, 61704339, 75476575)`：**新傾き `A/B = 181273/40152`** の第1世代（`g=1, L=223, M=291, P=31247717425, Q=18350252593`）。`D = PQ = 573403507703437533025` は非平方数なので、K0317 foliation定理により**無限Pell族**を作る（既知の 9/1・47/6・53/12 に次ぐ第4傾き）。初出盤長 `m8 = 75,476,576`。
- `f9 = (72882971, 105956667, 130926327, 151843969)`：9/1族第5世代（`(M,L)=(39480499,12484830)`）。初出盤長 `m9 = 151,843,970`。

したがって `[x]_+ = max(0,x)` として `1 <= m <= 152,000,001` で厳密に

```
C8(m) = [m-3]_+ + 2[m-73]_+ + 2[m-2773]_+ + 2[m-105301]_+ + 2[m-1067653]_+
      + 2[m-1893727]_+ + 2[m-3998665]_+ + 2[m-75476575]_+ + 2[m-151843969]_+
```

これは有限完全分類であり、1.52e8超の新型不存在を主張しない。

## アメンド1：次のジャンプの厳密化（窓内排除・f8周期・20型閉形式・M1拡張）

**（A）9/1族第6世代が厳密に確定（詳細は K2063）**。9/1族の族方程式は標準Pell方程式 `M^2 - 10L^2 = 1` に帰着し、その正の解はすべて `(19+6√10)^k`（単一軌道）なので、f9 の次の9/1メンバーは厳密に第6世代 `f10 = (2767633595, 4023563079, 4971752607, 5766072157)`、`m6 = 5,766,072,158` である（Pell冪構造・テンプレート妥当性機械検証・第7世代 `m7' = 218,958,897,998`・第8世代 `m8' = 8,314,672,051,730`）。**K2063** が f10 の存在証明（census非依存・無条件）、無条件C8下界項 `2[m−5766072157]_+`、19型オフセット代数（171対 ALL PASS・**f10のcross-family 2共有は存在しない**）、条件付きregime 10項 `K_f10(m) = 2*[max(0,m-6240166921)+max(0,m-7265291438)+max(0,m-10032925033)+max(0,m-10263730000)]`（閾値 = S+d のレシピはf9出版値と完全一致）と定数 `C_10 = 10^4·74/19`・`c_10 = 144+1444/37` を独立項目として出版する。

**（B）既知4傾きは窓内に新メンバーを持たない（有限完全走査・奇パリティ）**。既知傾き 9/1・47/6・53/12・181273/40152 の族方程式 `QM^2 - PL^2 = 8` の解で `max chord` が `152,000,000 < d <= 5,766,072,156`（= m6−2）に入るものは**存在しない**。方法：`x = QM` とおくと `x^2 = D·L^2 + 8Q`（`D = PQ`）であり、`d = AL+(3B/g)M <= d_max` は `L <= d_max/A` を含意するので、`L = 1..⌊d_max/A⌋`（9/1: 6.4e8、47/6: 1.23e8、53/12: 1.09e8、181273/40152: 31,803）の全走査は完全である（各Lで `D·L^2+8Q` の平方判定を `math.isqrt` で厳密に実行）。**交叉検証**：`d <= 1.52e8` に制限した同じ走査は4傾きすべてについてcensusメンバーを過不足なく再発見（9/1→f2/f3/f4/f7/f9、47/6→f5、53/12→f6、181273/40152→f8）。

**偶数パリティ**：g=1の3傾き（47/6・53/12・181273/40152）の偶数弦テンプレートは、タプル全体が2で割れるとき倍化の逆として族方程式 `QM'^2 - PL'^2 = 2` の解（`a^2-2b^2+c^2 = -(QM^2-PL^2)` より倍タプルは元の弦方程式を満たす）に1対1対応する。`L' <= d_max/(2A)` の完全走査（47/6: L'≤61,341,193・53/12: L'≤54,396,907・f8傾き: L'≤15,904）で**窓内の偶数解は存在しない**（交叉検証：`d <= 1.52e8` でも偶数解ゼロ・censusの「偶数テンプレートなし」と整合）。9/1（g=3）はパリティ定理（Pell `M^2-10L^2=1` がM奇・L偶を強制）で**全世代を通じて常に奇数**。よって既知4傾きは**奇偶両パリティで窓内排除済み**。

**（C）f8族のsame-orbit第2メンバーは天文学的**。`√D`（`D = 573403507703437533025`）の連分数周期は **p = 14,097,669（奇数・約10秒で完走・1.4M steps/s）**。基本単元は `ε₁ ≥ φ^(2p−1)/√5 > 10^5,892,542`。任意のノルム1単元は族の解を解に写す（`M2 = uM+vLP, L2 = uL+vMQ` が `QM2^2−PL2^2 = 8` を保存）ので、same-orbit第2メンバーは `m > 10^5,892,542`。実装は交叉検証済み：`D=640`（周期12・単元(1039681,41097)）、47/6の `D=4096105`（周期112）、53/12の `D=4032145`（周期103）の基本単元はK0317出版単元と**桁数・値とも厳密一致**。前回セッションの「CF 180秒未完了」は遅い純Python実装によるもので数学的障害ではなかった。

**（D）mod-27定理（詳細は K2064）**。2乗シグネチャ `(a^2,b^2,c^2,d^2) mod 27` について **(19,0,0,19) は既知4傾き族のmember-1軌道全体で決して出現しない**：9/1族は単元 `19+6√10 ≡ 13 (mod 27)`・`ord(13)=9` で `(M,L) mod 27` が周期9、シグネチャは周期3でcensus 3クラス `{(10,9,0,10),(10,0,9,10),(1,9,9,1)}` のみを巡回（k=1..18機械検証・埋め込み論証で全世代に拡張）。47/6軌道（周期18・3クラス）・53/12軌道（周期3・1クラス）・f8軌道（`ε₁ mod 27 = (19,3)`・28,195,337ステップをmod 27で追跡・周期9・3クラス）も同様。**K2064** がこの観察を完全分類に格上げする：弦方程式が強制する線形合同の解は平方類 `S^4` の中で**ちょうど4類**のみ、(19,0,0,19) は唯一の未観測類、必要条件 `9|b`・`9|c`・`a,d ≡ ±37 (mod 81)`、**slopeレベル障害定理「(19,0,0,19) には 9|A/g または 9|B が必要」**（既知4族はすべて排除・本(D)の軌道論証と独立な証明）、明示的 **Z₃点 `(√(−89), 0, 9, √(154))`**（3進局所障害なし確定・整数実現はOPEN）。さらに **双条件キャラクタ化**（27|A・9∤B なら (19,0,0,19) ⟺ 9|L・9|B・27∤A なら ⟺ 9|M・27|A∧9|B の族は空）と **適格傾きの窓内完全排除**（A ≤ 10000・797,219傾き・メンバー0・窓完全）により、(19,0,0,19) のC8窓内実現には A > 10000 の適格傾きが必要。

**（F）C8(m) = 16 の残る条件は「新傾き」のみ**。(i) census（d ≤ 1.52e8・完全列挙・奇偶両テンプレート）と (ii) 既知傾きの有限排除（奇：上記B、偶：偶数パリティチェック）により、`151,843,970 <= m < 5,766,072,158` で `C8(m) = 16` が成り立たないのは、**新傾きの初メンバー（奇偶いずれのパリティも）がこの窓に出現する場合のみ**。新傾きの初出盤長の実測（74 → 1,067,654 → 1,893,728 → 75,476,576）から経験的には期待されないが未証明。K2064の分類により、新傾きの初メンバーの署名は4類のいずれも取り得る（(19,0,0,19) なら新傾き確定だが、既知3類は新傾きの排除に使えない）。ただし **(19,0,0,19) を窓内で出す新傾きは A > 10000 でなければならない**（K2064の適格傾き窓内完全排除・797,219傾き・メンバー0）。新傾きがなければ次のジャンプは `m6 = 5,766,072,158`（+2・K2063の下界項と一致）。

**（G）20型オフセット代数とK項の一般閉形式（条件付きregime 11の機械・**無条件定理**）**。第7世代 `f11 = (105097193639, 152789440335, 188795672739, 218958897997)`（`m7' = 218,958,897,998`）まで加えた20型カタログ（41テンプレート・861対）で Q1・Q2（2共有は tuple×鏡像 と local×local のみ・**f11のcross-family 2共有も存在しない**）・L3・S16・U **全PASS**。さらに**任意の傾き族の2共有オフセットとK項閾値は一般閉形式で書き下せる**：タプル×鏡像のd2値は行0・3が `±(a+d) = ±2AL`・`±(d−a) = ±2(3B/g)M`、行1・2が `±(b+c) = ±2(A/g)M`・`±(c−b) = ±2BL`（正規形の純代数）しか取らない。よって2共有 |d2| 集合は**ちょうど `{2AL, 2(3B/g)M, 2(A/g)M, 2BL}`**、K項閾値は **`S + {AL, (3B/g)M, (A/g)M, BL}`** である（`closed_form_kterms.py` が17/19/20型カタログの全メンバー・28組について機械値と厳密一致を検証・(L,M)のタプルからの復元も同時に検証・ALL PASS）。**4中心値 `{AL, (3B/g)M, (A/g)M, BL}` の互いの相異は仮定不要となった**（`center_distinctness.py`・ALL PASS）：一致は `M/L ∈ {Ag/(3B), g, g/3, Bg/A}` を強制し、`M/L = p/q`（既約）なら `(M,L) = (pL', qL')` かつ `L'^2(Qp^2−Pq^2) = 8` なので `Qp^2−Pq^2 ∈ {2,8}` が必要だが、r2 は `−8B^2`、r3 は `−8A^2`（g=1）または `−8A^2/9`（g=3）、r4 は負の4次式 `−[(A^2−B^2)^2+8B^4]`（g=1）/ `−[(3A'^2−B^2)^2+4A'^2B^2]`（g=3, A=3A'）、r1 は `A^4−18A^2B^2+9B^4 ≡ 1 (mod 3)`（g=1・3∤A）または `9A'^4−18A'^2B^2+B^4 ≡ 1 (mod 3)`（g=3・3∤B）で、いずれも2にも8にもなり得ない（既知4傾きの明示値・8295個の既約(A,B)での恒等式検証・10実メンバーのend-to-end再検証込み）。**さらに S = d も無条件で成立する**（同スクリプトPart E）: d > c は `M/L ≤ √((P+8)/Q) < g(A−B)/(A−3B)`（恒等式 `Qg^2(A−B)^2 − (P+8)(A−3B)^2 = 4(A−3B)[AB(A−B)−2(A−3B)] > 0`・`AB(A−B) ≥ 3A > 2(A−3B)`）から全メンバーで成立し、d > b・d > a は従属。よって閾値は `d + {AL, (3B/g)M, (A/g)M, BL}` と明示的に書き下せる。**閉形式は既知・未来の全傾き族の全メンバーに対して無条件に成立する**。9/1族（g=3）ではこれは `{2L, 2M, 18L, 6M}`・閾値 `{10L+M, 9L+2M, 18L+M, 9L+4M}` に特殊化し、f9・f10・f11で機械値と厳密一致。L3（三角なし）の9/1族での一般成立：任意の三角形等式は `M = cL`（c ∈ 有限の明示的集合）に帰着し、Pellは `M/L = √(10+1/L^2) ∈ (√10, 3.17)` を強制するためすべて排除される。regime 11（条件付き・k=11適用）：`K_f11(m) = 2*[max(0,m−236962014199)+max(0,m−275889750176)+max(0,m−380986943815)+max(0,m−389751454534)]`（4閾値はすべて `m7'` 超えなので `[m6, m7')` 窓内では不活性・次窓 `[m7', m8')` 用）。`C_11 = 10^4·82/21`、`c_11 = 160 + 1764/41`（K2053閉形式のk=11・条件付き）。

**（H）IE深さ（K2055 M1）の拡張**。`depth5_search4.js`（17型カタログ・9反射代表・dedupe keyは `u*2^32+(p+2^31)` に修正済み）の全9代表が完了し、**found 0**（u_r <= 7 を満たす5円組は存在しない）。よって **M1「IE深さ≤4」が m <= 152,000,001 までcensus条件下で拡張**された（K2055の6族版から17型カタログ版へ）。実行ログは `output/depth5_all_reps.log`。

## 厳密性についての重要な教訓（2^53障害）

浮動小数点版列挙器の c2 チェック `2*W2^2 - W1^2 - 8` は `W2 > 6.7e7` で2^53を超え、repのdedupe key `hi*1e8+lo` は `hi > 9e7` で非厳密になる。**実際にB=1.52e8で9/1第5世代の鏡像を1つ喪失した（16型と誤計上）**。浮動小数点版のB=1e8実行は15型を偶然正しく返したが、(6.7e7, 1e8] の完全性は保証できていなかった。厳密版は28ビット分割ペア演算（`sqPair`/`c2exact`）と「hi単独キー（lo = sqrt(n-hi^2) は n と hi で決まる）」で両障害を解決した。ガウス積の内部積は `sqrt(n1*n2) <= sqrt(n) < 2.15e8 < 2^53` で常に厳密だった。この教訓は他レーンの大規模数値列挙にも当てはまる。

## 17型カタログのオフセット代数（K2053構造の拡張、機械検証済み）

17型（local + 8族×鏡像）の全136対について厳密検証：Q1（異型同行弦一致なし）・Q2（2共有は tuple×鏡像 と local×local のみ）・L3（各族の2共有 |d| 集合は三角なし）・S16（1共有計数：異型対16・同型対8・tuple×鏡像とlocal×localは0）・U（2共有のu-vectorは (3,4,4,3)/(4,3,3,4) のみ）。**ALL CHECKS PASS**。m=500の直接総当たり（局所×f2T = 6,826対すべて1共有、f2T×f2T = 1,486、K(500) = 4,134 = 閉形式）も出版値と完全一致。

帰結（census条件下）：K(m)閉形式は上記17型に拡張（f9項は m >= 164,328,799 まで不活性で、初期窓 [151843970, 164328799) では K ~ 58m・N ~ 17m の境界効果あり）。regime定数は

- regime 7（m ∈ [3998666, 75476575]）：`eps*m^6 -> -10^4*50/13`、`c7 = 96 + 676/25`
- regime 8（m ∈ [75476576, 151843969]）：`eps*m^6 -> -10^4*58/15`、`c8 = 112 + 900/29`
- regime 9（m >= 151843970、census有効範囲内）：`eps*m^6 -> -10^4*66/17`、`c9 = 128 + 1156/33`

## エピステミック状態

- 17型census（B=1.52e8）：有限完全列挙・二重独立・厳密演算。全称主張ではない。
- f8族の無限性：全称（foliation定理、D非平方）。f8のsame-orbit第2メンバー > 10^5,892,542：全称（CF周期14,097,669・単元の解保存作用）。
- 9/1第6世代 m6 = 5,766,072,158・f10の存在：全称（K2063・Pell冪構造・テンプレート妥当性機械検証）。
- 既知4傾きの窓内排除（d <= 5,766,072,156）：全称（有限完全走査・交叉検証済み）。奇パリティ（=8族方程式）と偶パリティ（g=1は=2族方程式・9/1はパリティ定理）の双方。
- mod-27軌道定理（既知4傾きのmember-1軌道で(19,0,0,19)不出現）：全称（軌道のmod 27サイクルの完全決定・K2064のslope障害定理と独立）。mod-27分類（ちょうど4類・Z₃点）は全称（K2064）。(19,0,0,19)の整数実現可能性はOPEN。
- K(m)・regime定数・regime 10/11項：census条件下（regime 10は「新傾きが m6 までに初出しない」・regime 11とK_f11項は「新傾きが m7' までに初出しない」条件付き）。オフセット代数は19型171対・20型861対すべて機械検証済み。9/1族2共有の閉形式 `{2L,2M,18L,6M}` とK項閾値 `{10L+M, 9L+2M, 18L+M, 9L+4M}`・L3の一般成立は全称（正規形の恒等式とPell強制）。
- 1.52e8超の次の新型：残る可能性は新傾きのみ（上記F）。9/1第6世代 m6 = 5,766,072,158 が既知最小候補（厳密値）。
- 11×11空盤はUNKNOWN・verdicts不消費・WIN/LOSS裁定はchain owner専限・check.py/build.py未実行（repo checkoutなし・慣例開示）・パソコン到達不可（scheduled task実行）。
