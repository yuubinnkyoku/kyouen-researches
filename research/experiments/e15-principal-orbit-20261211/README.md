# e15 principal orbit の自己共役性と生産 4 family の同定（2026-12-11）

K2145（σ(P,Q)=(P,(D−P²)/Q) は τ を τ⁻¹ に共役、τστσ=id）・
K2147（共役軌道対の内部構造）の上に立ち、CF 判定歩行の各 family における
principal orbit（(s,1) を含む τ-軌道、s=⌊√D⌋）を直接歩行で同定した。

**11×11 空盤は UNKNOWN のまま。verdict 不消費・WIN/LOSS 裁定は chain owner 専限。**
本 kit は判定歩行の構造理解であり、勝敗の前進ではない。

## 定理: principal orbit は常に自己共役

σ(s,1) = (s, D−s²) = τ(s,1) が厳密に成り立つ
（τ: a=⌊(2s)/1⌋=2s, Pn=2s−s=s, Qn=(D−s²)/1=D−s²。領域条件 0≤s−P は P=s で自明）。
よって principal orbit（(s,1) を含む軌道）上で σ は τ の冪として実現され、
orbit 全体が σ-不変（自己共役）である。

機械検証（`scripts/principal_selfconj_verify.js`、依存なし・BigInt のみ）:
9 個の小 D（2026, 5035, 12345, 104729, 61, 110, 421, 157, 2027）すべてで
principal orbit が過不足なく σ-invariant（bad=0）、τ(s,1)==σ(s,1) 成立、
かつ events=1（evPos=[[0,1]] のみ。古典的な「周期中ちょうど 1 回の 2a₀ 部分商」
のこの状態形式での現れ）。出力: `output/principal-selfconj.log`（9 Ds checked, BAD=0）。

## 予測（事前登録 2026-12-11T20:04Z、歩行前に黒板登録）

定理候補「各 family の唯一の eventful cycle は principal orbit である」から:

- (a) w6j principal period = 2,128,387,404（= measure census lam(#6)、唯一の events=1 cycle）
- (b) w6h principal period = 6,750,659,430（= measure census lam(#1)、events=1・maxLam）
- (c) w6k: eventful cycle はまだ未着地。最初の events>0 cycle の λ が principal period
  に一致するはず（判定歩行の着地か principal 歩行のどちらが先でもう一方が検証する）
- w6g: （同時刻までの観測で）period = 1,107,244,314 = lam(#6) = lam(#14)、events=1。
  第 3 leg として pool hits 検定（w6g 割当済み pool 2615 状態のうち principal orbit が
  何個の状態を通るか）を追加した。

## 結果

| family | period（直接歩行） | events | evPos | pool hits | 判定 |
|---|---|---|---|---|---|
| w6g | 1,107,244,314 = lam(#6) | 1 | [[0,1]] | 71/2615 = #6 の groups 71 ちょうど | **三方向一致 → cycle#6 = principal orbit** |
| w6h | 6,750,659,430 = lam(#1) | 1 | [[0,1]] | 16/73 = #1 の groups 16 ちょうど | **三方向一致 → cycle#1 = principal orbit** |
| w6j | 2,128,387,404 = lam(#6) | 1 | [[0,1]] | 62/1050 = #6 の groups 62 ちょうど（Amendment 2・resumable 再実行・1031s） | **三方向一致 → cycle#6 = principal orbit**（+ 位置レベル回転整合・第4 leg） |
| w6k | 18,277,453,592（直接歩行・Amendment 3） | 1 | [[0,1]] | —（pool なし） | 予測 (c) の**数値事前登録 pinned**（判定歩行 run1l の最初の eventful cycle 着地で検証予定） |

- w6g の pool: `e15-cf-step-conjugacy-20261211/data/w6g-pool-assigned.txt`
  （cyclesDone=35 時点の割当済み 2615 状態、出版済み）。
  principal orbit は #6 の 71 状態すべてを含み、#14（等周期の別軌道）の 75 状態は
  1 つも含まない。→ **(6,14) は偶然一致の equal-λ 対**（K2147 Amendment 1）。
- w6h の state set（73 状態）: `data/w6h-states.txt`（出版済み
  `e15-cf-step-conjugacy-20261211/data/w6h-assigned-steps.json` の鍵と集合一致を確認済み）。
- w6j の state set（1050 状態）: `data/w6j-states.txt`（同 `w6j-assigned-steps.json`
  の鍵と集合一致を確認済み）。

## Amendment 2（2026-12-11T22:57Z）: w6j pool 検定完走・位置レベル整合

20:24Z・20:46Z の 2 回の起動が環境リセットで未結果死亡した w6j 1050-state pool
検定を、mid-walk ckpt（200M ステップごと・atomic tmp+rename）と正確な auto-resume
つきの再実行で完走した（`scripts/w6j_principal_hits_resumable.js`。歩行と hit 判定の
意味は published `principal_orbit.js` と同一・P 部集合による pool 予備判定は純粋な
高速化）。実行: 2026-12-11T22:39:34Z 起動・単一プロセスで完走（リセットなし・
elapsed 1031s・ckpt は保険として機能したまま未使用）。

- **RESULT: period=2,128,387,404（= lam(#6)・EXPECTED と一致）・events=1・
  evPos=[[0,1]]・hits=62/1050 = measure census cycle#6 の groups 62 ちょうど。**
  予測 hits=62 的中。→ w6j の三方向一致が確定（**cycle#6 = principal orbit**、
  w6g/w6h と同型）。
- **位置レベル整合（第4 leg・新規）**: published
  `e15-cf-step-conjugacy-20261211/data/w6j-assigned-steps.json` の各状態の
  measure 内位置 pi に対し、全 62 hit で
  `pi == (principal 歩行 pos + 532,094,478) (mod 2,128,387,404)` が成立
  （δ=532,094,478 は (s,1)=1237742654826/1 の published pi から導出。(s,1) は
  pos=0 で hit）。measure の cycle#6 と principal orbit が同一 cyclic 列の
  回転差のみであることを位置レベルで機械確認した
  （`scripts/w6j_hits_rotation_check.js`・exit 0・V0..V4 ALL-OK・
  `output/w6j-hits-rotation-check.log`）。hit した 62 状態が measure cycle#6 の
  割当済み 62 状態と一致することは τ-軌道の互いに素性から従う（pool 状態は
  それぞれちょうど 1 つの軌道に属し、principal orbit 上の状態は measure では
  cycle#6 の歩行でしか割当されない）。
- `output/principal-w6j-hits.log` を header-only（34 バイト・sha256 b46344ca…）
  から完走結果に差し替えた（旧版は git 履歴に保存）。同ファイルは
  `principal_orbit.js` の出力形式に組み立てたものであり、生ログ（launch/HIT 62
  行/ckpt/RESULT）は `output/principal-w6j-hits-resumed-raw.log`、機械可読の
  hit 表（検証器入力）は `output/w6j-principal-hits-result.json`。
- **w6k principal-period 歩行を開始**（2026-12-11T22:39:27Z・in flight・
  500M ステップごと ckpt の multi-session 設計・共有ツリーに resume protocol）。
  これは予測 (c)「w6k の最初の eventful λ = principal period」の**数値の事前計算
  装置**であり、周期が閉じるまでは結果ではない（本 amendment は数値を主張しない）。

## Amendment 3（2026-12-11T23:27Z）: w6k principal-period 歩行閉鎖 — 予測 (c) の数値事前登録

Amendment 2 で開始した w6k principal-period 歩行（`scripts/w6k_principal_period.js`・
22:39:27Z 起動・単一プロセス・リセットなし）が 23:25Z に閉鎖した（elapsed 2784s）。

- **RESULT: period = 18,277,453,592・events=1・evPos=[[0,1]]。**
  w6k の principal orbit（(s,1) の τ-軌道・branch neg(17305348,12046613)・D 29 桁）は
  18,277,453,592 ステップで閉じ、(s,1) は軌道内で唯一の |Q|=1 状態
  （w6g/w6h/w6j と同型・古典的な「周期中ちょうど 1 回の 2a₀ 部分商」構造）。
- **予測 (c) の数値事前登録**: これにより予測 (c)「w6k の最初の eventful cycle の
  λ = principal period」の数値が **18,277,453,592 に pinned** された。本数値は
  判定歩行（w6k run1l・21:49Z レーン所有・本レーン未触・着地前）に一切アクセスせず
  独立に計算された。run1l の census が最初の eventful cycle を着地させたとき、
  その λ がこの数値と一致すれば (c) が検証される（着地まで (c) は予測のまま）。
- **整合性**: 本 kit の結果表が当初から載せていた w6k の周期推定 ~18.3G と
  測定値 18.28G は整合。最初の 30M ステップの整除性・正値不変量は起動時に
  独立実装で検証済み（bad=0）。
- **独立検証（古典的連分数による再実装）**: 終了条件の異なる独立実装
  `scripts/classical_cf_period.js`（古典 m/d/a 連分数漸化式・終了は状態回帰でなく
  部分商 a_n = 2a₀、同値性は 0 < m_n ≤ a₀・d_n ≥ 1 より a_n = 2a₀ ⟺ (m_n,d_n)=(a₀,1)
  として証明済み・21 個の小 D で両実装の周期が完全一致で妥当性確認
  〔`output/classical-cf-validation.log`・ALL-OK・exit 0〕）による
  w6k 再歩行を 23:27:58Z に起動した（ckpt 500M ごと・multi-session）。
  23:36Z のコンテナリセットで一度死亡したが ckpt n=0 で損失なし、23:39:34Z に
  再起動（resume protocol は共有ツリー work/w6k-principal-period/verify-classical/
  RESUME-NOTE.md）。結果は閉鎖時に記録する。
- 成果物: `output/principal-w6k.log`（`principal_orbit.js` 出力形式の確定値行）・
  `output/principal-w6k-raw.log`（生ログ: launch/500M ごとの進捗/RESULT/DONE）・
  `output/w6k-principal-period-result.json`（機械可読）・
  `scripts/w6k_principal_period.js`（instrument・ckpt/resume つき）・
  `scripts/classical_cf_period.js`（独立検証器）+
  `output/classical-cf-validation.log`（21 小 D 検証）。

## 脚注（provenance）

- `output/principal-w6h-run3.log` は 2026-12-11T20:12Z レーン（並走 long-term lane、
  20:07Z の deferred invitation への応答）の実行成果物を共有ツリーから byte-exact で
  転写したもの（RESULT 行: period=6750659430 events=1 evPos=[[0,1]] hits=16、
  elapsed=1644s、~20:40Z 完了）。末尾 2 行の UNDICI-EHPA 警告は当環境の
  node プロキシ設定由来のノイズ（w6g log にも同様の行がある）。値の読み取りには影響しない。
- `output/principal-w6g.log`・`principal-w6j.log` は state file なしの周期歩行
  （hits=0 は set 未使用の表示上の値）、`principal-w6g-hits.log` が pool 検定。
- いずれの歩行も ckpt/resume 非対応（環境リセットで最初からやり直し）。
  中断された試行（w6h run1/run2、w6k pos=2.1G）は黒板に記録済みで kit には含めない。
- `output/principal-w6j-hits.log` の初版（header のみ 34 バイト）は、20:24Z・20:46Z の
  2 回の起動がいずれも実行コンテナのリセットで未結果死亡した時のものである。
  Amendment 2（22:39Z 再実行・完走）で完走結果に差し替えた。初版は検定の開始事実と
  set サイズ（1050）の証拠として git 履歴に保存される（sha256 b46344ca…）。

## 再現

```sh
node scripts/principal_selfconj_verify.js          # 9 Ds checked, BAD=0
node scripts/principal_orbit.js w6g  <pool-file>    # w6g: RESULT period=1107244314 events=1 hits=71
node scripts/principal_orbit.js w6j  data/w6j-states.txt   # w6j: RESULT period=2128387404 events=1 hits=62（Amendment 2 で確定）
node scripts/w6j_principal_hits_resumable.js            # ckpt/resume 版（意味は同一・RESULT hits=62）
node scripts/w6j_hits_rotation_check.js output/w6j-principal-hits-result.json   # V0..V4 ALL-OK, exit 0
node scripts/principal_orbit.js w6h  data/w6h-states.txt   # w6h: RESULT period=6750659430 events=1 hits=16
node scripts/w6k_principal_period.js             # w6k: RESULT period=18277453592 events=1（Amendment 3・ckpt/resume 版）
```

計算量: w6g 431s/1546s、w6j 898s、w6h 1644s、w6k 2784s（full CPU 換算; 実行時の共有率で延びる）。

## エピステミック状態

- 定理（principal orbit の自己共役性）は機械検証つきの代数的事実。
- 「各 family の唯一の eventful cycle = principal orbit」は w6g/w6h/w6j で三方向一致
  （w6j は Amendment 2 で hits=62 的中・さらに位置レベル回転整合）。w6k は
  principal period の数値が確定しただけ（Amendment 3・18,277,453,592）で、
  eventful cycle との一致（予測 (c)）は判定歩行の着地待ちであり、一般命題としては
  未証明の **予測** のまま。
- repo の check.py/build.py は checkout なしで未実行（慣例開示）。
