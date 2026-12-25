# slack-symmetry-ext-1705z (2026-12-25) — K2569 対称性強制予想の両側反証・拡張センサス・slack 床構造（K3271）・定理 2s²（K3272）

## 目的

出版済み対称性センサス（`l4-tightness-refutation-0730z-20261217` の
probe_symtab2.js・奇数 q0=3..33・M ≤ 1e6・125,888 奇数類）を
2 方向に拡張し、K2569 対称性強制予想の三分枝

1. 非対称 ⟹ slack ≥ 6
2. slack ≤ 4 ⟹ 対称
3. type c/d ⟹ slack ≥ 4（Lemma CD）

を検証する。拡張方向: (a) M 帯 1e6 < M ≤ 4e6、(b) 奇数 q0 = 35..49。
後段で偶数 M 側（K2569 偶数側予想）も同パラメータで走査した。

## 主結果: K2569 は奇数側・偶数側とも反証

**奇数側・偶数側とも分枝 1・2 は偽。** 奇数 M 拡張帯に非対称かつ
slack ≤ 4 の類が 88 個（最小 slack 0）、偶数 M 拡張帯に 32 個
（最小 slack 0）。

### 最小反例（独立検証済み・2 実装一致）

> **M = 3265445 = 5·17·41·937, q0 = 11, w0 = (2,5)**（原始類・奇数 M・奇数 q0 ≥ 3）
> - 類の点集合（5 点）: (−160,−36), (−132,98), (−124,108), (−76,146), (35,161)
>   （中心 (2/11, 5/11)・半径² = M/121 の円上・すべて機械検証済み）
> - x-range = 195, y-range = 197 ⟹ **ncut5 = 198**
> - u-range = 108, v-range = 392 ⟹ **ndiagMin = 392**（5 点類なので
>   5 点部分集合は一意）
> - **slack = 2·198 − 4 − 392 = 0**
> - 中心 (2/11, 5/11) は 2cx = 4/11 ∉ Z・2cy = 10/11 ∉ Z・
>   cx−cy = −3/11 ∉ Z・cx+cy = 7/11 ∉ Z なので、Z² を保つ鏡映で
>   中心を固定するものは存在しない。5 点は同一円上（直線との交点 ≤ 2）
>   だから点集合の鏡映対称は外接円の中心を固定せざるを得ず、
>   **点集合は非対称**（verify_counter.js が 4 鏡映族の直接全列挙で確認）。

K2569 の仮定（slack ≤ 4・原始・奇数 M・奇数 q0 ≥ 3）をすべて満たし
結論（格子鏡映対称）が偽。よって奇数側予想は反証。

### 反例の全列挙（拡張帯・q0 ≤ 49・M ≤ 4e6）

88 類はちょうど **11 個の (M, q0) オービット**（各 8 類 = w0 の完備オービット）:

| M | q0 | slack | size | 素因数分解 |
|---|---|---|---|---|
| 3265445 | 11 | 0 | 5 | 5·17·41·937 |
| 2082925 | 7 | 2 | 18 | 5²·13²·17·29 |
| 2852005 | 19 | 2 | 6 | 5·13·17·29·89 |
| 2984605 | 9 | 2 | 11 | 5·13·37·73 |
| 3850925 | 11 | 2 | 12 | 5²·13·17²·41 |
| 1630525 | 11 | 4 | 8 | 5²·13·29·173 |
| 1954745 | 23 | 4 | 6 | 5·13·17·29·61 |
| 2488085 | 11 | 4 | 5 | 5·41·53·229 |
| 3240625 | 13 | 4 | 8 | 5⁵·17·61 |
| 3439085 | 7 | 4 | 8 | 5·13·157·337 |
| 3908125 | 9 | 4 | 10 | 5⁴·13²·37 |

slack 0: 8 類（1 オービット）・slack 2: 32 類（4 オービット）・
slack 4: 48 類（6 オービット）。すべて 1e6 < M ≤ 4e6・q0 ≤ 23
（q0 = 35..49 拡張 alone には 0 件）。すべての M は 5 で割り切れ、
≡ 1 (mod 4) の素因数を重複込み 4 個以上もつ（観察）。

## 偶数側の反証（census_even_ext.js・後段の追加走査）

K2569 偶数側予想「slack ≤ 4 の偶数 M 類は対称（a/b のみ）」も
**反証**。偶数 M（M ≡ 0, 2 mod 4）を同パラメータ
（M ≤ 4e6・q0 = 3..49）で走査:

- 出版帯の完全再現: 99,136 類・slackHist {4:12, 6:4, 8:40, …, −2:12}・
  slack ≤ 4 は 24 類（slack 4 の 12 類 a/b + slack −2 の 12 類 a/b）。
- 拡張帯 406,728 類。**非対称 slack ≤ 4 が 32 類**（4 完備オービット）:

| M | q0 | slack | size | 素因数分解 |
|---|---|---|---|---|
| 3036370 | 11 | 0 | 5 | 2·5·17·53·337 |
| 3272650 | 9 | 0 | 8 | 2·5²·29·37·61 |
| 1596130 | 11 | 4 | 5 | 2·5·17·41·229 |
| 2785450 | 11 | 4 | 8 | 2·5²·17·29·113 |

- 偶数側の新現象（出版帯には存在しなかった）: a/b 対称類が
  slack 0（M=1817810・q0=3・M=1149850・q0=7）と slack 2
  （M=1036850・2544050・3534980・q0=3）に到達（20 類）。
- 偶数側 L4 違反（slack −2）は 12 → **40 類**に拡張
  （すべて type a/b 対称のまま・非対称違反は 0）。
- 偶数側 c/d の最小 slack は 8（M=2605114・q0=5）で高水準を維持。
- 独立検証: verify_counter.js で偶数詳細 200/200 PASS・
  非対称 slack ≤ 4 は 32/32 PASS。
- 決定性: details/cdlow は 3 回 byte-identical。summary は
  meta.elapsedSec（46/47/62 秒）のみ変動・データフィールドは全走査で
  完全一致（JSON 比較で確認）。

### witness（最適類）との無交差

49 出版 witness（q0 = 3..99）の witnessM と 11 オービットの
(M, q0) は **0 交差**。よって「最適類 ⟹ slack ≥ 4」（K2567・
first(2q0) ≤ first(q0)−3 の残る経路）は本反証の影響を受けない。
K2568 恒等式 slack = 2(ncut5(C)−ncut5(S(C))−1) の言葉では、
反例類は倍化で ncut5 が 1（slack 0）〜 2（slack 2）しか落ちない
「難クラス」だが、first(q0) を達成しないため二分法・−3 問題に無害。

## 第 2 成果: slack の普遍下界と −2 類の構造（K3271）

- **補題 F（床・初等証明）**: slack ≥ −2（全 M・全 q0）。
  K2567 の観測「−2 は最小負値」が証明に昇格。
- **補題 AR（縦横比）**: 全 span-argmin で min(W,H) ≥ span−2−slack。
  低 slack 幾何（反例の 195×197 など）は対称性ではなくこれが強制。
- **補題 SQ**: slack = −2 ⟹ 全 span-argmin は正方形 + 対角/反対角
  コーナー対（ケース3署名）。**定理 OM**: 奇数 M ⟹ slack ≥ −1
  （全 q0・K2606 定理A との合成・新規定理）。**系**: slack = −2 ⟹ M 偶数。
- **予想 2s²**: slack = −2 ⟹ M = 2s²。56/56（本次 40 + K2606 の 16）。
- **slack 0 の 2 経路**: A（|W−H|=2 飽和・AR 等号）と B（正方形非飽和・
  K2563 非キル分枝の実現・偶数 M のみ 8/24）。
- 検証: verify_neg2_structure.js 40/40 PASS（全列挙・span-argmin 一意）・
  analyze_slack_floor.py 832/832（AR 違反 0）・両スクリプト決定的。

## 第 3 成果: 定理 2s²（K3272）

- **slack = −2 ⟹ M = 2s²（全称・初等証明）**: 境界キル
  （C∩∂bbox = コーナー対・点分母キル）+ 窓数え上げ（内部点 = 3）+
  軸鏡映 ρ の作用（不動点ちょうど 1 個）+ 不動点での円方程式
  (q0x*−w0x)² = M/2。K2606 系A2 の機械観測を定理化。
- 系: v₂(M) 奇・奇数部分は完全平方・ncut5 ≤ √(2M)/q0+1・
  (1+i)/2 縮約像の M は平方数・閉 bbox 内は 6 点構造。
- 検証: verify_2s2_structure.js 56/56（奇数q0 40 + 偶数q0 16
  （K2606 出版 M 値から再発見・ちょうど 16 類）・全列挙・決定的）。

## 副結果

1. **L4（奇数 M）の有限支持を 5 倍拡張**: 全 622,388 奇数類
   （出版帯 125,888 + 拡張帯 496,500）で slack < 0 の違反は **0**。
   slack 0（L4 等号）は出版帯の M=883745（対称 a/b）に加え
   拡張帯の非対称 M=3265445 でも実現（L4 のタイト性は対称性に
   依存しない）。
2. **Lemma CD（c/d ⟹ slack ≥ 4）は拡張帯でも生存**: 拡張帯の
   c/d 類 168,324 個の最小 slack は 4（M=2679421・q0=5・w0=(0,4)・
   8 点・n=401・nd=794）。c/d の slack ≤ 10 明細は census-cdlow.jsonl
   （252 レコード）。偶数側でも c/d の最小 slack は 8
   （M=2605114・q0=5）で反例なし。
3. **出版センサスの完全再現（キャリブレーション）**: 出版帯は
   125,888 類・slack≤4 は 76 類（a:28・b:28・c:10・d:10）・
   非対称最小 slack 6（M=40885）・slack 0（M=883745）・slack 2
   （M=576665）・c/d 最小 4（M=325）まで出版値と完全一致。
   偶数帯も 99,136 類・slackHist・slack ≤ 4 の 24 類が出版値と
   完全一致。
4. **q0=37 witness の交叉照合**: 拡張 q0 域の witness
   (M=2401165, q0=37) の 8 類（各 5 点）は独立実装で n=80・nd=116・
   s=40、出版 witness-slack.json と完全一致。

## 定義（出版 0530z キットからの逐語移植）

- 類: reps(M)（x²+y²=M の符号つき整数解）を (x mod q0, y mod q0) で
  分割し、gcd(ρx, ρy, q0) = 1 の剰余類 ρ について
  w0 = q0 − ρ、点集合 {(x+w0x)/q0, (y+w0y)/q0}（中心 w0/q0・
  半径² M/q0² の円の格子点）。
- ncut5 = min over 5 点部分集合 of (max(range x, range y)) + 1。
- ndiagMin = min over 5 点部分集合 of max(range(x−y), range(x+y))。
- slack = 2·ncut5 − 4 − ndiagMin。slack ≤ 4 ⟺ ndiagMin ≥ 2·ncut5 − 8。
- 対称タイプ（w0 ∈ [0,q0)²・q0 奇数で排他的）: a: w0x+w0y=q0・
  b: w0x=w0y・c: w0x=0・d: w0y=0。それ以外は非対称。

## 検証の構成

- **census_slack_ext.js**: センサス本体。公開 verify_doubling.js の
  classesOf/ncut5/ndiagMin を逐語移植（reps 生成のみ等価なバケット
  化に置換、min は順序非依存）。前セッションで ncut5 の warm start
  +1 忘れ・ndiagOf の二重変換の 2 バグを修正済み
  （selftest_metrics.js: 56 類ブルートフォース照合 0 不一致・
  argmin 整合 0 不良）。
- **verify_counter.js**: 独立検証器。reps は直接 sqrt 全走査、
  ncut5/ndiagMin は候補値集合上の二分探索 + sliding-window
  feasibility（センサスの組合せ再帰と別アルゴリズム）、対称性は
  外接円中心を固定する Z² 鏡映 4 族（x→k−x・y→k−y・
  (x,y)→(y+c,x−c)・(x,y)→(c−y,c−x)、k, c ∈ Z）の直接全列挙。
  **632/632 レコード PASS（size・ncut5・ndiagMin・slack・対称性すべて
  一致）、うち非対称 slack≤4 は 88/88 PASS。**
- **決定性**: センサス 3 回実行で summary/details/cdlow すべて
  byte-identical。
- 実行: `node scripts/census_slack_ext.js`（既定 MMAX=4000000・
  Q0MAX=49・DETAIL_SLACK=8・49 秒）。
  `node scripts/verify_counter.js outputs/census-details.jsonl`
  （全詳細レコード検証）。

## エピステミック状態

- **反証は厳密**: 全称予想の否定は反例 1 つで完結。反例は 2 実装
  （センサス逐語移植 + 独立アルゴリズム）で数値一致し、非対称性は
  「格子鏡映は外接円中心を固定する」「中心 (2/11,5/11) を固定する
  格子鏡映は存在しない」という初等論証でも裏付けられる。
  奇数側・偶数側の両方で反例あり（K2569 全体が反証）。
- **センサスは有限計算**（M ≤ 4e6・q0 ≤ 49・奇数 M ≡ 1 mod 4 と
  偶数 M ≡ 0, 2 mod 4）。Lemma CD・「最適類 ⟹ slack ≥ 4」は有限観測
  のまま全称未証明。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。

## ファイル

- `scripts/analyze_slack_floor.py` — 床・縦横比・SQ 補題の機械検証（832 明細）
- `scripts/verify_neg2_structure.js` — slack = −2 全 40 類の全列挙再構築（K3271）
- `scripts/verify_2s2_structure.js` — 定理 2s² の構造鎖検証 56/56（K3272）
- `scripts/census_slack_ext.js` — 奇数 M センサス本体
- `scripts/census_even_ext.js` — 偶数 M センサス（K2569 偶数側検証）
- `scripts/verify_counter.js` — 独立検証器（別アルゴリズム）
- `scripts/selftest_metrics.js` — メトリクス自己テスト
- `outputs/census-summary.json` — 奇数 M 集計（pub/new 別・タイプ別
  最小 slack・ヒストグラム・L4 違反リスト）
- `outputs/census-details.jsonl` — 奇数 M slack ≤ 8 の全 632 類の明細
  （argmin 部分集合・ペア構造つき）
- `outputs/census-cdlow.jsonl` — 奇数 M c/d 類 slack ≤ 10 の 252 レコード
- `outputs/census-even-summary.json` — 偶数 M 集計
- `outputs/census-even-details.jsonl` — 偶数 M slack ≤ 8 の 200 類の明細
- `outputs/census-even-cdlow.jsonl` — 偶数 M c/d 類 slack ≤ 10 の 44 レコード
- `outputs/verify-counter.jsonl` — 独立検証の全出力（奇数 632 レコード）
- `outputs/verify-counter-even.jsonl` — 独立検証の全出力（偶数 200 レコード）
- `outputs/neg2-structure.jsonl` — slack = −2 40 類の SQ 検証レコード
- `outputs/floor-analysis.json` — 832 レコードの AR/SQ・slack0 経路集計
- `outputs/2s2-structure.jsonl` — 56 類の定理 2s² 構造検証レコード
- `MANIFEST-sha256` — 全ファイル SHA-256
