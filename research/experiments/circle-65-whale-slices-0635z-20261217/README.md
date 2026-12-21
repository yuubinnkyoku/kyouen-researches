# n=65 キャンペーン whale case スライス検証（k3 idx 153・k2 idx 421）— 0635z

0435z セッション（K2562）が残した検証負債の完全解消:

- **idx 153（k=3, extras=[], census e=1,119,365,128）**: 全 151 スライス（150 deviate + chain）で独立 Python 検証器（公刊 xr65_verify.py の `closure_indep` を verbatim import）とエンジンの per-slice 値が完全一致。Σ deviate = **119,753,757 / 1,319,600 / 0** = 公刊 run66on65.jsonl レコードと厳密一致。
- **idx 421（k=2, extras=[], census e=5,851,303,912）**: 同様に 151/151 スライス一致。Σ deviate = **566,827,278 / 6,691,460 / 0** = 公刊値と厳密一致。
- 各スライスで閉集合 3 件の Fraction 外接円監査（第3数体系）を実施し **(284+348)/(284+348) 一致**（cyclic 判定の偽陰性排除）。

## 偏差点分解（first-deviation partition）

公刊エンジンの補完側 DFS は自由方向を flo 降順に走査し、各位置で exclude(1)/include(0) を決める。nF=216・need=66・nE=150（extras=[] のため）。**chain** = [1]*150（flo 上位 150 をすべて exclude）。それ以外の葉は「最初に 0 を取る位置 d」で一意に分割される:

- `deviate@d` = prefix `[1]*d + [0]`（d=0..149）: 位置 d の方向を kept とする葉の集合
- `total = Σ_{d=0..149} deviate@d + chain_leaf_if_reached`

**構造的発見（0435z 記録の訂正）**: chain slice は葉 1 件（closed 0）を持つが、**非スライス実行ではこの経路は重心枝刈り（x/y 範囲）で到達前に刈られる**。したがって公刊 total = Σ deviate@d ちょうどであり、chain leaf は含まれない（0435z ログの "total=Σ_d deviate@d+chain leaf" は chain leaf の扱いが不正確）。スライスモードの prefix 適用は枝刈り検査を素通りするため chain slice では leaves=1 が数えられる。両実装（エンジン・検証器）とも同じ挙動で、per-slice 比較はこの点を含めて一致。

## 実行方法

```sh
# エンジン側 per-slice 表（slice65.js = 公刊 n65_closure.js + slice66on65 モード追加）
node slice65.js slice66on65 --idx=421 --devall > engine-slices-421.jsonl
node slice65.js slice66on65 --idx=153 --devall > engine-slices-153.jsonl
# 検証器側スライス実行（resume 式・wall 秒でウィンドウ打ち切り）
python3 slice_verify_driver.py 421 270
python3 slice_verify_driver.py 153 270
```

`slice66on65` モードは `runCasePruned(65, 66, k, extras, DOM65, {recordCyclic: true, forcePrefix: prefix})` を呼ぶだけの純追加で、`forcePrefix` は公刊エンジン由来（whale モードで n=67 から使用実績あり）。空 prefix での単発実行は公刊 idx421 レコードと nodes 含め完全一致（leaves=566,827,278 / closed=6,691,460 / cyclic=0 / nodes=1,888,606,399・md5 051116c21ed0f0804e7feb3cd7aa0525）。

## 検証電池

- X-ANCHOR: slice モード空 prefix が公刊レコードと完全一致（両 idx）
- X-SUM: エンジン 151 スライス表の Σ deviate = 公刊 total（両 idx・leaves/closed/cyclic すべて）
- X-MATCH: 検証器 151/151 スライス per-slice 一致（leaves/closed/cyclic + frac 監査）× 両 idx
- X-FRAC: Fraction 外接円監査 632/632（284+348、全閉一致）
- X-DET: センサス 1 ページ再実行 byte-identical（m=65 groundwork kit 側で実施したのと同一の決定性設計）

## ファイル

- `scripts/slice65.js` — 公刊 n65_closure.js（blob 4d225706）に slice66on65 モードを追加したスクラッチ拡張
- `scripts/slice_verify_driver.py` — 公刊 xr65_verify.py を verbatim import するスライスドライバ（resume 式）
- `output/engine-slices-{153,421}.jsonl` — エンジン per-slice 表（151 行ず）
- `output/verifier-slices-{153,421}.jsonl` — 検証器 per-slice 記録（151 行ず・match/frac/seconds つき）
- `output/whale-slice-summary.json` — 集計と整合チェック

## エピステミック状態

- K2562（maxCircle(65) ≤ 65）の大物 2 ケースの独立検証が**スライス粒度で完了**。X2 は 1,009 割当のうち 1,009/1,009（e≤1e9 の 1,007 件 + whale 2 件のスライス検証）となり、**キャンペーン全体が第三者検証済み**。
- **11×11 空盤は UNKNOWN（不変）**。verdicts 不消費。check.py/build.py 未実施（repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。
