# 2026-12-10 e15 out-of-scope judgment (長期レーン・第31セッション)

## 概要

e12 で kept boundD3 20,020 のまま残っていた out-of-scope 38分岐
(4Δ′≥2^53) に初めて厳密判定機を拡張し、wave-1 13分岐を完全判定、
neither-orbit 上界を 20,432 → 18,060 に直接縮小したキットを出版した
(commits 01e159c0 + 954b8393、post-push fetch-back 13/13 byte-exact)。

## キット

`research/experiments/e15-outofscope-judgment-20261210/`
(README・MANIFEST-sha256・scripts 7本・output/run1+run2・data 2本)。
生成物 e15_outofscope_judgment.js (79,583B・sha256 7275e961…) は
make_e15.py が pinned e11_corelock.js (41291ee2…) + e13_block.js
(118281a6…、行 382 スプライス・境界 assert) + e15_block/e15_main/
e15_sections から byte-identical 再生成する。実行は
`NODE_NO_WARNINGS=1 node e15_outofscope_judgment.js <input_dir>`
(~200s/走・run1==run2 byte-identical 9a014fd6…・exit 0×2・
E15_TOTAL_BAD=0)。

## 結果

- **S1**: in-scope 57分岐、pinned e12.log 機械列と 57/57 全列 MATCH
  (classes/DEAD/live/hardFpp/D2/D3/boundD3/pl/census main/flip/both/
  neither/unreal/unres)。exact neither 412・boundD3 5,032 の内部和も一致。
- **S2 (wave-1 13分岐・7,560類)**: unres=0・diffAlg=0 (λ≤256 全類の
  直接歩行 vs 代数パス差分検証)。boundD3 2,440 → exact neither 68
  (内訳: pos(10933,3265)=22, neg(8465,8356)=18, neg(24373,12356)=14,
  pos(28225,1261)=6, neg(13108,9113)=4, pos(53353,1405)=4)。構成点 33
  (skip 125 = firstPrimHit>25,000 cap・bound 保持)、neither-point
  証明書 9件をログに明示出力 (数百〜数千桁の α,γ と fph)。
- **S3**: neither-orbit 上界 20,432 → **18,060** = 412 + 68 + 17,580
  (未判定 25分岐の kept boundD3)。

## セッション固有の確定事項

1. **「停滞」の正体**: 背景 nohup 実行が V1 42/57 で止まる現象は
   コードの停滞ではなく、ツール呼び出し終了後にハーネスが背景
   プロセスを kill していた (exit 137・ログ凍結・エラー行なし)。
   前景実行 (290s cap 内) で全体が ~200s で完了することで特定。
   第30セッションの「setsid で完全デタッチ」教訓の再確認。
2. **pos(12385,109) の周期構造**: 1,296類 → 1,296 distinct 入口状態
   → 4 distinct 周期 {635,311 (269類), 636,773 (215), 1,270,614 (449),
   1,273,422 (359)}、周期歩行合計 1.6s。e12 cycle 列 (=1,273,422) は
   最大周期と偶然一致するが maxlam とは別量 — S1 の maxlam 比較は
   e14 に続き削除、ログ行に erratum を明記。
3. **λ 実測 (data/lambda-measurements.jsonl)**: 決定論的 step-cap
   BigInt 歩行で 29分岐試行・28測定 (λ=5..171,635,415)・1 timeout
   (pos(2062141,205))。BigInt 歩行は ~10M steps/s (feas4 の rate 表示は
   単位バグで過小表示だった — 訂正)。μ≤2 (スイッチ後 2歩以内に
   削減状態) を probe で実測 — 共有周期設計の根拠。
4. **out-of-scope 38分岐表 (data/out-of-scope-38-branches.jsonl)**:
   D 昇順・boundD3 総和 20,020 (e12.log 156行目と一致)。

## 未出版: wave-2 拡張 (設計確定・env reset で喪失)

- E15_MU_CAP=2M が λ≤1.5M 選定の実体。cap 20M で中λ 11分岐
  (λ 808k..15.6M・boundD3 計 3,990) が判定可能。
- 旧実装の aMod (Int32Array(λ)×np・全周期保持) が λ≥10^7 でメモリ破綻:
  neg(252601,127513) (6周期・np=5) は ~1.5GB → cgroup OOM kill
  (exit 137 実測)。
- **スナップショット再設計を実装し回帰検証合格**: aMod/aTmp 廃止、
  snapP/snapQ (1024 刻み・index 0 = 入口状態) から e15CPat が末尾
  ≤1023 歩を BigInt 再歩行で復元 (メモリ O(λ/1024))。この版で
  S1 57/57 + wave-1 13分岐が出版 run1 と byte-identical 再現。
  その後 24分岐拡張 run を setsid で起動したが、実行中 (W 13/24) に
  **env reset で作業ファイル・ランが喪失** (第29セッションと同じ障害
  2回目)。wave-2 の結果は未取得。再実装 ~15分 (K2039 に設計記録済み)。
- neg(252601,127513) 単体実測: 周期歩行 67.7s (6 walk・λ~15.6M×4 +
  7.8M×2・~1.1M steps/s は pending 照合の BigInt toString 込み)。
  792入口状態 → 6周期への集約を確認 (共有周期設計の効率の実証)。

## エピステミック状態

11×11 空盤は **UNKNOWN のまま**。verdicts 不消費・全行 adoption-pending・
WIN/LOSS 裁定は chain owner 専限・nodes は df-pn 帳簿で距離ではない・
check.py/build.py 未実行 (repo checkout なし・慣例開示)・
パソコン到達不可 (scheduled task 実行)。
