# pellband-daware: d-aware famBand 列挙 — 1740Z divisor-cap skip メンバーの完全 census・h≤10⁴⁵ 30/30 メンバー完全検証・Pell 末尾 j=31..38+42 の D-class census

- 日時: 2026-12-26 1850Z（fastlane セッション・K3472 未解決 (3) 直接攻撃）。
- 前段: pellband-1650z-20261226 kit（pellband-check.js・BAND-* 定理群・
  1740Z h≤10⁴⁵ 延伸・1820Z メンバー 42 census）。
- 本 kit が閉じるもの: **1740Z の 2 divisor-cap skip メンバー
  （j = 28, 30）の完全機械検証**（h ≤ 10⁴⁵ が 30/30 に）＋
  **Pell 末尾 j = 31..38, 42 の D-class census**（計 ~3,400 万候補・
  D-class hit 0）＋ **p = P_{4j−1} の 12 メンバー完全分解**
  （P_167 素数の独立確認を含む）＋ **j = 42 の第三経路再検証**
  （QQ21 完全一致・cwinOK）。
- 環境事故と再現: ~19:45Z の sandbox リセットで最初の実装と出力が失われた。
  出版済み pellband-check.js の検証ブロックからスクラッチ再構築し、
  **全数値（候補数・pairChecks・gcdChecks・dHist・デケード別候補数）が
  リセット前と桁まで完全一致する再現**を得た
  （独立実装 2 回・同一結果。regress 29 メンバー + j = 28/30/31/32 census）。

## 手法 (d-aware)

N = k·p² の約数を全列挙しない famBand 候補列挙。
pellband-check.js の generic 列挙は N の約数格子を材料化するため
D_N > DIV_CAP = 3×10⁶ のメンバー（j = 28: D_N = 201,553,920、
j = 30: D_N = 134,369,280）をスキップするしかなかった。

d-aware は各約数 F の**一意分解** F = c·d（c | k・d | p²・gcd(k,p) = 1 から
一意。p | k と p² = 2k²−2k+1 が両立すれば p | 1 となり矛盾）を直接走る:

1. c は k の約数（ソート済み配列）を c ≤ SQ = isqrt(N−1) まで走査。
   v₂(F) = v₂(c)（p は奇素数側・Pell 数 P_{4j−1} は奇数）なので
   1 ≤ v₂(c) ≤ v₂(k)−1 を c で課す。
2. 各 c について d は p² の約数（ソート済み配列）のうち
   [⌈2k/c⌉, ⌊SQ/c⌋] を二分探索で切り出す（F ≥ 2k と F² < N の課題）。
3. gcd(F−1, h) = 1 は h の 10⁶ 未満素因数（試除で全抽出）による
   モジュラー濾過（F−1 mod s ≠ 0・棄却は常に正当）+ 残った対に
   対して cofactor C = h/(小素数部分) との BigInt gcd 1 回。
   **ヒューリスティックなし・window は完全に正確**。

各候補の検証ブロック（恒等式・boost 積・BAND-* 危険形 census・
K3470 定理 8 D-class census・RATIO_CAP 未満の正確 R）は出版
pellband-check.js から verbatim。加えて:
- d を F から p-素数 strip で**再導出**し列挙パラメータと照合
  （検証が列挙ロジックから独立）。
- window 境界（F ≥ 2k・F² < N・v₂ 範囲）を候補ごとに再検査。

## モード

- `census JSTART JEND OUT.json [FACTOR_BUDGET_MS [CLO CHI SLICE_OUT.jsonl]]`:
  c-範囲スライス付き census。SLICE_OUT に全候補レコードを JSONL 追記。
- `regress JSTART JEND OUT.json`: 出版 generic 列挙（DIV_CAP 適用）と
  d-aware の完全比較。F-集合の完全一致・全候補レコードの
  SHA-1 digest 一致・独立集計カウンタ 9 項目の一致。
- `slice JSTART JEND STATE.json [BUDGET_MS [DUMP.jsonl]]`:
  c-デケード [10^e, 10^(e+1)) ごとに state を JSON へ逐次保存する
  チェックポイント型 census。予算で中断・再呼び出しで再開。
  メンバーの k・p 素因数分解は state にキャッシュされ、
  factor-timeout は skipped として明示記録される。
  `DUMP_DECADES="e1,e2"` で指定デケードの smallest-50 をダンプ。
  注意: argv[6] は FACTOR_BUDGET_MS と BUDGET_MS を兼ねる。

## regress 検証（generic vs d-aware・完全一致）

- **j = 1..27**: 27 メンバー・1,421,929 + 2,421 = **1,421,950 候補**。
  全メンバー F-集合一致・recBad = 0・aggBad = 0・viol = {}。
  exactRok = 2034（出版 pellband-h1e39.json の 26 メンバー
  1,419,529 候補・j = 27 の 2,421 と一致）。
- **j = 29**: 12,925 候補・setOK・viol = {}（出版 tail extract 一致）。
- **j = 42**: **102,878 候補・21 {q,q'} 危険形**が独立経路で再現。
  21 (q₀, q₁) 対は出版 bandgcd4-m42.json の qqprimeCases と
  **完全一致**（K3473 の PRP 条件付き反例候補の独立確認）。

## 主結果: skip メンバーの完全 census（slice モード）

| j | h | D_N | 候補数 | pairChecks | gcdChecks | d 種類 | 危険形 | D-class | viol |
|---|---|---|---|---|---|---|---|---|---|
| 28 | 7.69×10⁴¹ | 201,553,920 | **43,425,865** | 46,874,072 | 43,425,865 | 5,971 | 0 | 0 | なし |
| 30 | 8.88×10⁴⁴ | 134,369,280 | **17,516,375** | 18,782,373 | 17,516,375 | 863 | 0 | 0 | なし |

- 両メンバーとも p 合成数（D-class census 対象）: **D-class hit 0**
  （K3470 定理 8 の D1/D2u/D2v/D3x02/D3x20/D3x11 いずれも不発）。
  よって R ≥ 4R(Q) は D-class 経由では反例なし。
- 危険形 census（p 素数メンバー対象）は適用外だが
  dangers = 0・全恒等式・window 再検査・d 再導出照合すべて違反なし。
- j = 28 は h ≤ 10⁴⁵ で最大の単一メンバー候補数
  （出版 28 メンバー計 1,434,875 の約 30 倍）。
- **結論: h ≤ 10⁴⁵ の帯 30 メンバーは全候補機械検証済み
  （計 1,434,875 + 43,425,865 + 17,516,375 ≈ 6,240 万候補）。
  R < 16 の候補・D-class hit は 0 件。**

## Pell 末尾の継続 (j = 31..46・slice モード)

**p = P_{4j−1} の分解 (pellfactor-tail.js)**: Pell 強整除性
（P_m | P_n ⟺ m | n）による原始部分分解
psi_d = P_d / Π_{e|d, e<d} psi_e（割り切れ精密検査・
積 = P_n の完全検査付き）+ 予算付き rho で
**12 メンバーの p を完全分解**（j = 31..40, 42..45）。
- **P_167（j = 42）は素数** — 出版 Pocklington 証明の独立確認。
- 素指数 139, 151, 179（j = 35, 38, 45）も分解
  （P_179 = 141190480129 × 57 桁素数）。
- **未分解: P_131（j = 33）・P_163（j = 41）・psi_183（j = 46）**
  — P_131 は 10⁶ 未満に素因数なし・rho 280 秒で解けず。
  factor-timeout skip として明示記録。

**末尾 census 結果（すべて D-class 0・違反 0）**:

| j | h | 候補数 | 状態 |
|---|---|---|---|
| 31 | 2.1×10⁴⁶ | 3,205 | 完了 |
| 32 | 3.7×10⁴⁸ | 538,874 | 完了 |
| 33 | 3.0×10⁵⁰ | - | skip（P_131 rho 困難） |
| 34 | 3.5×10⁵¹ | 19,337,933 | 完了 |
| 35 | 1.2×10⁵³ | 1,693 | 完了 |
| 36 | 1.4×10⁵⁴ | 11,664,587 | 完了 |
| 37 | 4.7×10⁵⁵ | 150,139 | 完了 |
| 38 | 1.6×10⁵⁷ | 925,668 | 完了 |
| 39 | 5.5×10⁵⁸ | 47,620,975+ | 進行中（デケード 1e27 まで全て違反 0） |
| 40 | 1.9×10⁶⁰ | - | p 分解済み・census 待ち |
| 41 | 6.4×10⁶¹ | - | skip（P_163 rho 困難） |
| 42 | 2.1×10⁶³ | 102,878 | **第三経路で再 census・QQ21 完全一致・cwinOK** |
| 43 | 7.2×10⁶⁴ | - | p 分解済み・census 待ち |
| 44 | 2.4×10⁶⁶ | - | p 分解済み・census 待ち |
| 45 | 8.3×10⁶⁷ | - | p 分解済み・census 待ち |
| 46 | 2.8×10⁶⁹ | - | skip（psi_183 rho 困難） |

**j = 42 の第三経路再検証 (slice-j42.json)**: 単独 slice census で
102,878 候補・21 {q,q'} 危険形の (q₀, q₁) 対が出版 bandgcd4 census
と完全一致（generic census → d-aware regress → d-aware slice の
3 独立経路で同一結果）・cwinOK（BAND-FORCE c-window 102,878 =
候補数）・違反 0。

## 出力

- `outputs/regress-1-27.json` / `regress-29.json` / `regress-42.json`:
  regress 完全比較の結果（メンバー別 setOK/recBad/aggBad・集計）。
- `outputs/slice-j28-30.json`: j = 28, 29, 30 の slice census state
  （素因数分解キャッシュ・デケード別集計・smallest-50・dHist・
  完了フラグ。j = 29 は出版 census 値 12,925 と一致の追加再検証）。
- `outputs/slice-j31-46.json`: 末尾の運用中 state（j = 31..38 完了・
  j = 39 進行中・j = 33/41/46 は factor-timeout skip・
  j = 40/43/44/45 は pFac シード済み・census 待ち）。
  **出版スナップショットでは各メンバーの dHist を要約に差し替え**
  （`_summary: true`・distinct/total/top30。作業コピーは全 dHist 保持）。
  census 判定に必要な candCount/pairChecks/gcdChecks/dangers/
  DclassHits/exactRok はすべて無圧縮で含む。
- `outputs/slice-j42.json`: j = 42 の単独 slice census（第三経路）。
- `outputs/pellfactor-state.json`: Pell 原始部分分解の全記録
  （psi_d ごとの素因数分解・積検査・pFac）。
- `outputs/pellband-daware-1850z-summary.json`: 上記の機械可読要約。

## 再現

```sh
node --max-old-space-size=1500 pellband-daware.js regress 1 27 regress-1-27.json 200000
node --max-old-space-size=1500 pellband-daware.js regress 42 42 regress-42.json 200000
node --max-old-space-size=1500 pellband-daware.js slice 28 30 slice-j28-30.json 260000   # 予算内で数回再呼び出し
```

- node v22.23.5・2 core・~512MB heap（--max-old-space-size=1500 は
  regress のレコード digest 用）。j = 28 は 1 コール ~260 秒で
  ~23M 候補、計 ~10 分。regress 1..27 は ~102 秒。
- lib-extra.js は出版 pellband-1650z-20261226/scripts/ と同一
  （本 kit scripts/ に同梱・MANIFEST で照合）。

## スコープと注意

- 本 kit の結果は**有限機械検証**であり、全称定理の根拠ではない。
  BAND-* 定理の全称主張の証明は K3472 本文（手証明）にある。
- regress は「d-aware 列挙 = 出版 generic 列挙」を 29 メンバー
  （j = 1..27, 29, 42・計 ~164 万候補）で完全一致により検証。
  j = 28, 30 は generic が DIV_CAP で走れないため regress 不能・
  d-aware のみ。検証ブロックの独立性（d 再導出・window 再検査）が
  これらの健全性を支える。
- 素数判定は p < 3.3×10²⁴ まで決定的 MR。それ超は 28-base MR
  （合成数判定は常に確実）。j = 28, 30 は p 合成数メンバーで
  危険形 census の PRP 依存はなく、D-class census は分解完了後の
  正確な r₀/r₁ と boost 積で行っている。
- gcdChecks = candCount（j = 28, 30 とも）: モジュラー濾過を
  通過した対はすべて gcd(F−1, C) = 1。h の F−1 と衝突する素因数は
  すべて 10⁶ 未満だったことを意味する（h は 10⁶-smooth な
  小素因数のみで濾過に十分）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・adoption-pending。
