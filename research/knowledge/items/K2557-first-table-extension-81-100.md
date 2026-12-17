---
id: K2557
title: "first(q0) 完全表の q0=81..100 拡張（20本すべて両側全称確定・first(99)=305 は q0≤100 の全局最大）+ 倍加二分法 50/50 + first 版 REDUCE の反例付き否定 + growth フィット"
kind: theorem
status: proved
topics:
- first-appearance
- rational-center
- circle-lattice-points
- class-invariant
- enumeration
- number-theory
aliases:
- complete first(q0) table extended to every q0 in 81..100, all certified from both sides by the one-run exactness lemma of K2554 (config enumeration, no M bound); first(99)=305 is the new global maximum for q0<=100 (previous max first(75)=226)
- first(99)=305 required a 4-stage escalation s=150/200/250/300 (upper bound compressed 314 -> 305) and a closure run at s=304; witness center g=(-3563,15244)/99, M=245,074,505, 5 points (0,0),(-89,5),(115,107),(-186,204),(14,304)
- doubling dichotomy (finite fact over certified values, q0<=50, 50/50 pairs): q0 odd => first(2q0) < first(q0) (25/25), q0 even => first(2q0) > first(q0) (25/25); mean ratio first(2q)/first(q) = 0.723 for odd q (close to 1/sqrt(2)); the minimum of each doubling chain {m,2m,4m,...} sits at v2=1 for all 25 odd m; universal form is a conjecture
- REDUCE analogue for first is FALSE: unlike minq (K2544 REDUCE), q0'|q0 does not imply first(q0') <= first(q0); 24 certified counterexamples (3|6: 12>9, 5|10: 22>15, 21|42: 82>63, 41|82: 86>66, ...); since first=ncut* (K2554), ncut* has no REDUCE-type monotonicity either
- growth fit (heuristic, not a theorem): log first ~ 1.373 + 0.795 log q0 over q0=3..100, R2=0.687; the doubling dichotomy splits the data into two regimes
- doubling mechanism lead (addendum, heuristic): for odd m with witness M, the classes of 2M mod 2m carry min ncut5 < first(m) in 6/6 probes (3/6 exactly first(2m)); geometric mechanism identified: M odd => every representation of 2M is (1+i)z with |z|^2=M, so 2m-class points are the image of m-class points under the similarity z -> (1+i)/2 * z (ratio 1/sqrt(2), rotation 45 deg), shrinking circle radius R -> R/sqrt(2), matching the observed mean ratio 0.723 ~ 1/sqrt(2); rigorous proof (integrality, >=5 points in one 2m-class) is open
relations:
- type: extends
  target: K2554
  note: 同項の次課題1（q0=81.. の拡張）を完了。構成列挙・1回確定補題・big 版をそのまま適用し、q0=1..100 の完全表が完成。次課題3（growth フィット）も q0=3..100 の 98 点で実施（R2=0.687・heuristic）
- type: uses
  target: K2554
  note: 検証器 config_enum_big.js・class_check.py は 0130z kit 出版 blob と git blob SHA 一致で再使用（変異電池 6/6 KILL も継承）。新入力 q0=98 での変異スポットチェック 3/3 KILL を追加
- type: related
  target: K2544
  note: minq の REDUCE・LIFT' 補題との対比。first では REDUCE 型単調性が反例付きで否定され、倍加二分法（奇数なら縮小・偶数なら膨張）が 50/50 で観測される。LIFT' の不等号 minq(2m)<=2 minq(m) に対応する first 側の単純な不等号も成り立たない（first(84)=169 > 2 first(42)-... 形の比較は非自明）
- type: related
  target: K2549
  note: ncut* 不変量の性質。REDUCE 否定は ncut*（=first）の構造的性質として読み替えられる
artifacts:
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/config_enum_big.js
  role: verifier
  note: 主検証器（0130z 出版と同一 blob 39d76cf6）。全キャンペーン実行に使用
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/check_ext.py
  role: verifier
  note: 整合性電池 199 チェック（CONFIG run の first 一致・NO_CONFIG run の s<=first-2・minSpan5>=first-1・witness の M=|g|^2 と分母正好・プローブ上界）allPass
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/witness_verify.py
  role: verifier
  note: 独立幾何検証（純 Python・円の格子点直接全列挙・C(n,5) で minSpan5 再計算）20/20 OK。witness M はすべて 3mod4 素因数を含まないことも確認
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/build_table_ext.py
  role: verifier
  note: 表ビルダ（決定的・CONFIG run 間の first 不一致があれば assert fail）
- path: research/experiments/first-ext-81-100-0230z-20261217/scripts/structure_analysis.py
  role: verification
  note: 構造観察（倍加二分法・チェーン最小値位置・REDUCE 反例・growth フィット）の全計算
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/first-table-q0-81-100.json
  role: data
  note: q0=81..100 完全表（first・witnessM・認証経路・runs）。20/20
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/closure-q99-s304.json
  role: data
  note: first(99)=305 の決定実行（s=304・blocks=32・pairs 1.73e10・268.7 秒・CONFIG minSpan5=304・M=245,074,505）
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/class-check-witnesses-81-100.txt
  role: verification
  note: 独立類解析 20/20 MATCH（class_check.py・表現→剰余類→ncut5）
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/structure-observations.json
  role: data
  note: 倍加二分法 50/50・チェーン最小 v2=1 が 25/25・REDUCE 反例 24 组・growth フィット β=0.795 R2=0.687
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/determinism-sha256.txt
  role: verification
  note: q0=98 s=150・q0=87 s=211 を 3 回ずつ再実行し JSON byte-identical
- path: research/experiments/first-ext-81-100-0230z-20261217/outputs/doubling-mechanism-probe.txt
  role: data
  note: アドエンダム。M→2M 構成の機構プローブ（6/6 で ncut5(2M mod 2m) < first(m)・3/6 が first(2m) と一致）。(1+i)/2 相似変換機構の記録
- path: research/experiments/first-ext-81-100-0230z-20261217/README.md
  role: documentation
  note: 完全表・11×11 分母集合定理（K2558 で項目化）・検証 8 項・エピステミック状態・再現手順
scope: 標準 n×n 整数格子盤の盤円のうち非半整数中心（cd>=3）・単一剰余類・m>=5。q0=81..100 の全 first 値は構成列挙（M 上界なし）による両側全称確定。倍加二分法・チェーン最小値位置は認証済み値に対する有限事実（全称形は予想）。growth フィットは heuristic。11×11 空盤は UNKNOWN 不変・verdicts 不消費
evidence: config_enumeration_one_run_exactness_20_values_both_sides_independent_class_analysis_20_20_independent_geometric_witness_verification_20_20_consistency_battery_199_checks_allpass_cross_implementation_original_vs_big_identical_q97_s161_mutation_spotcheck_3_3_kill_new_input_determinism_3x_byte_identical_two_cases_doubling_dichotomy_50_50_certified_values_reduce_analogue_refuted_with_24_certified_counterexamples
---

# first(q0) 完全表の q0=81..100 拡張

## 主結果

### 1. 完全表 20 本（すべて両側全称確定）

K2554 の構成列挙・1回確定補題を q0=81..100 に適用。s=150 プローブ
20 本 → NO_CONFIG 7 本は s=200 にエスカレーション（うち q0=99 は
さらに s=250・s=300）→ 上界付き NO_CONFIG は minSpan5 での閉鎖実行。

| q0 | first | witness M | q0 | first | witness M |
|----|-------|-----------|----|-------|-----------|
| 81 | 204 | 102253385 | 91 | 192 | 86567605 |
| 82 | 66 | 8238050 | 92 | 110 | 25456925 |
| 83 | 166 | 62538325 | 93 | 230 | 124532525 |
| 84 | 169 | 58003465 | 94 | 64 | 11568050 |
| 85 | 171 | 65269129 | 95 | 191 | 99624529 |
| 86 | 62 | 8192210 | 96 | 161 | 78043205 |
| 87 | 212 | 86452805 | 97 | 162 | 77068225 |
| 88 | 127 | 32846125 | 98 | 61 | 12510002 |
| 89 | 172 | 65605465 | 99 | **305** | 245074505 |
| 90 | 122 | 31195034 | 100 | 169 | 84184477 |

- **first(99)=305**（新全局最大）: s=150/200 は minSpan5=null、s=250 で
  上界 314、s=300 で上界 305、s=304 閉鎖で CONFIG（minSpan5=304）。
  witness: 中心 (−3563, 15244)/99・M=245,074,505・5 点
  (0,0),(−89,5),(115,107),(−186,204),(14,304)。
- 奇数 q0 は 10 本すべて first ≥ 162。v₂=1 の偶数（82,86,94,98）は
  61..66（90 だけ 122）。

### 2. 倍加二分法（有限事実 50/50・全称形は予想）

認証済み first 値（q0=1..100）上で:

- **q0 奇数 ⟹ first(2q0) < first(q0)**: 25/25（q0≤50 の奇数全ペア）。
  比 first(2q)/first(q) は平均 0.723（0.592..0.826）で 1/√2=0.707 に近い。
- **q0 偶数 ⟹ first(2q0) > first(q0)**: 25/25。
- 倍加チェーン {m, 2m, 4m, ...}（奇数 m・q0≤100）の最小値は
  **常に v₂=1 に位置**: 25/25。

機構のリード（アドエンダム・heuristic）: 奇数 m の witness M（M は
奇数）に対し 2M mod 2m の剰余類を独立類解析すると、6/6 で
ncut5 最小値が first(m) 未満（3/6 は first(2m) と一致: m=3,5,11）。
幾何機構: M 奇数なら 2M の表現はすべて (1+i)z（|z|²=M・両座標奇数・
全単射）で、類点は P' = ((1+i)/2)P の相似変換（比 1/√2・45° 回転）。
円半径は R → R/√2。観測比 0.723 ≈ 1/√2 と整合。一般則の証明は
今後の課題。

### 3. first 版 REDUCE の否定（反例付き全称否定）

minq の REDUCE 補題（K2544: q0'|q0 ⟹ minq(q0')≤minq(q0)）と違い、
first では **q0'|q0 かつ first(q0') > first(q0) が 24 组存在**する
（3|6: 12>9・5|10: 22>15・7|14: 19>13・9|18: 34>25・11|22: 28>22・
21|42: 82>63・41|82: 86>66・47|94: 95>64 ほか）。first=ncut*
（K2554 同一性定理）なので、**ncut* に REDUCE 型単調性はない**ことの
厳密な有限反例である。

### 4. growth フィット（heuristic）

log first ≈ 1.373 + 0.795·log q0（q0=3..100・R²=0.687）。
倍加二分法がデータを 2 レジームに分けるため単一べき則には緩い。
定理ではない。

## 検証

1. 検証器は 0130z kit 出版 blob と git blob SHA 一致（変異電池 6/6
   KILL を継承）+ 新入力 q0=98 での変異スポットチェック 3/3 KILL
   （可除性反転 2 件は uvFails 588,034/907,210 で即捕捉・
   denomExact 除去は資源爆発で非完了）。
2. 交叉: 原版 config_enum.js と big 版が q0=97 s=161（決定実 run）で
   完全一致。
3. 独立類解析 20/20（class_check.py）・独立幾何検証 20/20
   （witness_verify.py・格子点直接全列挙）。
4. 整合性電池 199 チェック allPass（check_ext.py）。
5. 決定性: 2 ケース×3 回 byte-identical。

## エピステミック状態

q0=81..100 の全 first 値は有限完全列挙による両側全称確定。
倍加二分法・チェーン最小値位置は認証済み値に対する有限事実で、
全称形は予想。REDUCE 否定は全称命題の反例として厳密。growth
フィットは heuristic。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py は未実施（repo checkout なし環境の慣例開示）。

## 次課題

1. q0=101.. の拡張（first が大きい奇数帯は s=300+ の big 実行が
   必要。q0=99 型の多段エスカレーションが常态化する見込み）。
2. 倍加二分法の機構の厳密化（アドエンダムの M→2M 構成:
   (1+i)/2 相似の積分性・サブクラス分割・1 つの 2m 類への 5 点確保
   で奇数側 first(2m) < first(m) の証明を目指す）。
3. nfull*−ncut* ギャップ ≥2 の条件（K2549 次課題3・未解決のまま）。

## アドエンダム: 0315z 独立交叉検証（第二 vantage・20/20 一致）

並走 0315z セッションが同一レジューム（K2554 次課題1）から独立に
q0=81..100 を確定し、本項の出版表と 20/20 完全一致（first・witnessM
全一致）を確認した（kit `first-ext-xcheck-gap-0315z-20261217`・
outputs/xcheck-record.json）。q0=99 は認証経路が異なる（0315z:
行範囲チャンク s=313 を 3 コマンド+厳密マージ・0230z: 単発 s=304）
にもかかわらず minSpan5=304・witness 部分集合が点単位で一致
（M=245,074,505・g=(−3563,15244)/99・5 点 (0,0),(−89,5),(115,107),
(−186,204),(14,304)）。異なる経路で同一 witness に到達したことは
first(99)=305 の確実性を独立に強化する。

また 0315z は次課題1の先決課題（s=300+ の実行を 1 コマンド上限内に
分割する機構）を「行範囲チャンク + 厳密マージ」
（config_enum_chunk.js / merge_chunks.js）として解決済み: 出版全実行
との完全一致 3/3（q0=93 s=229 閉鎖・q0=99 s=250 プローブ・q0=98
s=60）・変異 4/4 KILL・q0=99 s=313 完走実績。次課題1の q0=101..
拡張はこの機構で s=300+ に直接対応できる。

## アドエンダム: 0530z 奇数側倍加二分法の全称証明（次課題2の完了）

次課題2「倍加二分法の機構の厳密化」は K2563（kit
`doubling-dichotomy-proof-0530z-20261217`）で完了した。
**すべての奇数 q0 ≥ 3 に対して first(2q0) ≤ first(q0) − 1 が
初等証明された**（q0 = 1 は出版値 first(2) = 4 < 5 = first(1) で
別途成立。よってすべての奇数 q0 ≥ 1 で倍加二分法が確定）。
本項の「全称形は予想」の限定は奇数側について解消された。

機構は本項アドエンダムの予想通り (1+i)/2 相似（比 1/√2・45° 回転）
が核。厳密化の過程で確定した点:

1. 最適 witness M が偶数でも (1+i) 還元で奇数 witness に置き換え
   られる（TWO・スパン等式 ncut5(C) = ndiagMin(C₁)+1 で締める）。
2. M 奇数のとき像は常に 2M mod 2q0 の**単一の原始類**に落ちる
   （K2561 次課題3の「2 類分裂・選択」は不要と判明）。
3. 鍵の新補題は **ndiagMin(C) ≤ 2·ncut5(C) − 4**（L4・正方形 bbox
   飽和ケースを 2進殺しで排除）。スパン等式 ncut5(D) =
   ndiagMin(C)/2+1 と合わせて first(2q0) ≤ first(q0)−1 が従う。

倍加チェーン最小値の v₂=1 位置（25/25）については、奇数側不等号の
全称化により鎖の v₂=0 → v₂=1 の減少は従うが、v₂=1 が最小であること
には偶数側の比較 first(4m) > first(2m) も必要で未解決
（K2563 次課題1・3）。