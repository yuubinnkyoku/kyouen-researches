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
| w6j | 2,128,387,404 = lam(#6) | 1 | [[0,1]] | 未結果（2 回の起動がいずれも環境リセットで死亡。`output/principal-w6j-hits.log` は header のみ） | 予測 (a) period・events 的中。hits=62（=#6 groups 予測）は未検証・Amendment 2 で記録 |
| w6k | （周期 ~18.3G、eventful cycle 未着地） | — | — | — | 予測 (c) 未検証 |

- w6g の pool: `e15-cf-step-conjugacy-20261211/data/w6g-pool-assigned.txt`
  （cyclesDone=35 時点の割当済み 2615 状態、出版済み）。
  principal orbit は #6 の 71 状態すべてを含み、#14（等周期の別軌道）の 75 状態は
  1 つも含まない。→ **(6,14) は偶然一致の equal-λ 対**（K2147 Amendment 1）。
- w6h の state set（73 状態）: `data/w6h-states.txt`（出版済み
  `e15-cf-step-conjugacy-20261211/data/w6h-assigned-steps.json` の鍵と集合一致を確認済み）。
- w6j の state set（1050 状態）: `data/w6j-states.txt`（同 `w6j-assigned-steps.json`
  の鍵と集合一致を確認済み）。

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
- `output/principal-w6j-hits.log` は **header のみ**（34 バイト）: w6j 1050-state pool
  検定は 2 回起動されたが（20:24Z・20:46Z）、いずれも実行コンテナのリセットで
  未結果のまま死亡した。予測 hits=62（= measure census cycle#6 の groups）は
  **未検証のまま**であり、空き CPU レーンでの再実行結果は K2149 Amendment 2 に
  記録される。header-only ファイルは検定の開始事実と set サイズ（1050）の
  証拠としてそのまま収録した。

## 再現

```sh
node scripts/principal_selfconj_verify.js          # 9 Ds checked, BAD=0
node scripts/principal_orbit.js w6g  <pool-file>    # w6g: RESULT period=1107244314 events=1 hits=71
node scripts/principal_orbit.js w6j  data/w6j-states.txt   # w6j: RESULT period=2128387404 events=1 hits=<#6 groups 予測 62>
node scripts/principal_orbit.js w6h  data/w6h-states.txt   # w6h: RESULT period=6750659430 events=1 hits=16
node scripts/principal_orbit.js w6k                 # ~18.3G 歩行・eventful cycle 未着定
```

計算量: w6g 431s/1546s、w6j 898s、w6h 1644s（full CPU 換算; 実行時の共有率で延びる）。

## エピステミック状態

- 定理（principal orbit の自己共役性）は機械検証つきの代数的事実。
- 「各 family の唯一の eventful cycle = principal orbit」は w6g/w6h で三方向一致、
  w6j で period/events 的中（hits 検定は未結果・予測 hits=62 は未検証、Amendment 2 で
  確定値を記録）、w6k 未検証の **予測** であり、一般命題としては未証明。
- repo の check.py/build.py は checkout なしで未実行（慣例開示）。
