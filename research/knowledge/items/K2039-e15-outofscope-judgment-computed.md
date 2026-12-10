---
id: K2039
title: "e15 機械検証: out-of-scope 38分岐へのBigInt共有周期代数CF判定機 — wave-1 13分岐を完全判定 (7560類・unres=0)、neither-orbit 上界 20,432 → 18,060"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e15-outofscope-judgment]
relations:
  - {type: extends, target: K2038, note: pinned e11_corelock.js (41291ee2…) + e13_block.js (118281a6…) のスプライス構成を再利用し、float64 安全範囲外 (4Δ′≥2^53) の out-of-scope 38分岐に初めて厳密判定機を拡張。e12 cycle 列 ≠ maxlam の erratum を S1 ログ行に明示化 (e12 cycle は sqrt(D) 周期系の別量、例 pos(12385,109) e12 cycle=1,273,422 vs 真の周期センサス {635,311, 636,773, 1,270,614, 1,273,422})}
  - {type: supports, target: K2036, note: neither-orbit 上界 20,432 → 18,060 (judged-57 exact neither 412 + wave-1 exact neither 68 + 未判定25分岐の kept boundD3 17,580)。wave-1 13分岐は boundD3 2,440 → exact neither 68 に直接縮小、構成点33個 (skip 125 は firstPrimHit>25,000 cap で bound 保持)、うち9個の neither-point 証明書 (g,z,α,γ,fph) をログに明示出力}
artifacts:
  - {path: research/experiments/e15-outofscope-judgment-20261210/scripts/e15_outofscope_judgment.js, role: verifier, note: 生成は make_e15.py (e11 pin 41291ee2… + e13_block pin 118281a6… を行 382 でスプライス・境界 assert)。2 実行 byte-identical (9a014fd6…), E15_TOTAL_BAD=0}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run1/e15.log, role: data, note: 完全ログ (S1 57/57 + S2 wave-1 13分岐 + S3 上界算術 + neither-point 9証明書)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/output/run2/e15.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/data/lambda-measurements.jsonl, role: data, note: セッション計測 (29分岐試行・28測定 λ=5..171,635,415・1 timeout)。代表類λであり run ログの per-branch maxlam とは別量}
  - {path: research/experiments/e15-outofscope-judgment-20261210/data/out-of-scope-38-branches.jsonl, role: data, note: out-of-scope 38分岐の D 昇順全表 (boundD3 総和 20,020 = e12.log 156行目と一致)}
  - {path: research/experiments/e15-outofscope-judgment-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e15 機械検証 (2026-12-10)

out-of-scope 38分岐 (4Δ′≥2^53、e12 で kept boundD3 20,020 のまま残っていた
最大の上界桶) に初めて厳密判定機を拡張した。設計は「巨大rootを漫然と
回す」の対極: 類の削減状態 (hp,hq) が一致する類は同一周期を共有する
ので、**distinct な周期だけを BigInt で 1 回ずつ歩行**し、歩行中に
pending の入口状態を照合、判定は素数 ℓ 毎の mod-ℓ 2×2 転移行列代数
v = CP_j·T^(k+wrap)·CP_π^{-1}·v_r で行う。構成点は純 BigInt
(e15ConstructAt) で、Pell 方程式・gcd・合同・aL|gα の 4 チェックを
機械内検証する。

## 検証構造

- **差分検証**: λ≤256 の全類は直接歩行 (e13CF 準拠) と代数パスの二重判定
  で一致要求 (diffAlg=0/N)。500k≥λ>256 は各分岐第1類を直接歩行で交差検証。
- **S1**: in-scope 57分岐を pinned e12.log の機械列 (classes/DEAD/live/
  hardFpp/D2/D3/boundD3/pl/census/unreal/unres) と全列照合 — 57/57 MATCH、
  exact neither 412・boundD3 5,032 の内部和も一致。e12 cycle 列は比較対象外
  (erratum)。
- **S2**: wave-1 = セッション実測 λ≤1.5M の 13分岐 (選定は測定に基づく)。
  7,560類、unres=0、boundD3 2,440 → exact neither 68、構成点 33。
- **S3**: neither-orbit 上界 20,432 → 18,060 = 412 + 68 + 17,580
  (未判定25分岐の kept boundD3)。

## 主要な確定値 (wave-1)

neg(24373,12356) neither=14・pos(10933,3265) neither=22・neg(8465,8356)
neither=18・pos(28225,1261) neither=6・neg(13108,9113) neither=4・
pos(53353,1405) neither=4 (計68)。neg(33973,17876)・neg(46804,28013)・
pos(21865,3074) は代表類 λ={5,5,9} の自明周期で pl=1 both=1。

## 未出版の後続 (wave-2 設計確定・実行は env reset で喪失)

- E15_MU_CAP=2M が wave-1 の λ≤1.5M 選定の実体。中λ 11分岐
  (neg(128644,98093) 808k 〜 neg(252601,127513) 15.6M、boundD3 計 3,990)
  は cap 20M で判定可能。
- **メモリ障壁の特定**: 旧実装の aMod (Int32Array(λ)×np) を全周期保持すると
  neg(252601,127513) (6周期 {15.6M×4, 7.8M×2}・np=5) で ~1.5GB → cgroup
  1GB 超過で SIGKILL (exit 137 を実測)。
- **スナップショット再設計**: aMod/aTmp を廃止し、状態スナップショット
  (snapP/snapQ、strideCP と同じ 1024 刻み・index 0 は入口状態) から
  e15CPat が末尾 ≤1023 歩を BigInt 再歩行で復元。メモリ O(λ/1024)。
  **この再設計で S1 57/57 + wave-1 13分岐が出版 run1 と byte-identical
  再現することを確認済み** (回帰検証合格) — ただし実行環境リセットで
  編集済みファイル・実行中ランが喪失し、wave-2 結果は未取得。
  再実装は出版キット + 本項の設計から約15分。
- wave-2 実行時の注意: 単体トレースで neg(252601,127513) は周期歩行
  67.7s (6 walk)・判定込みで ~3-5 分/走と実測。背景実行は setsid 必須
  (プレーン nohup はツール呼び出し間でハーネスに kill される)。

エピステミック状態: 11×11 空盤は UNKNOWN のまま。verdicts 不消費・
WIN/LOSS 裁定は chain owner 専限・check.py/build.py 未実行 (repo checkout
なし・慣例開示)・K2039 は仮番号・パソコン到達不可 (scheduled task 実行)。
