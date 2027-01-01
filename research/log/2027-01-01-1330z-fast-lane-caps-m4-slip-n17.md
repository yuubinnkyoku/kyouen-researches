# 2027-01-01 1330z fast lane: slip n=17 (j=455) 掃引的中 — master 則事前予測 累計 8/8

## 背景

1330z fast lane セッション。開始時に最新 main・AGENTS.md・research/knowledge/README.md
を確認。並走状況: 1230z fast lane が K8445 (CONJ-BEATTY 統一形式) を出版済みで、かつ
slip n=15/16 (j=401/428) の独立確認まで出版済み。よって n=15/16 の再掃引は重複と
判断し、1230z 時点で**未検証だった次予測 n=17 (j=455)** を本レーンで掃引した。

## 予測 (K8445 master 則 27n−4 による事前計算)

- n=17 → j = 27·17−4 = 455 (奇)。
- g 予測 (奇 j: 37+2⌊(j−185)/54⌋) = 37+2·5 = **47** (前回奇 slip j=401 の 45 から +2)。
- k_frontier 予測 = ⌊(446·455+380)/27⌋+1 = ⌊203310/27⌋+1 = 7530+1 = **7531**
  (27·7530=203310 割り切り)。

## 手法: ckscan.py (チェックポイント分割掃引)

bash 1 call の上限 300s を掃引が跨ぐため、kit fastfront.py (MANIFEST sha e28ff849
一致を sha256sum で照合) の DiagScan を pickle チェックポイントで分割実行する
ラッパーを作成。k_lo=10 固定 (kit の _base_stirling DP テーブルは k_lo≫10 で
OOM するため分割不可、チェックポイント方式で回避)。セマンティクスは kit の
cell()/step() をそのまま使うため fastfront.scan(j,3,k_hi) と厳密等価。

実行: `python3 ckscan.py 455 7611 240 ckpt455.pck` → 1 call 目で checkpoint、
2 call 目で done (240s+222s の 2 call 制)。

## 結果: 予測どおり的中

- **frontier = 7531** (Beatty 予測 7531 に厳密命中)、**g = 47** (閉形式予測 47 に一致、
  g = 2k−33j = 15062−15015)。
- zeros 142 個、zeros_max = 151 = ⌊454/3⌋ ✓、mono (frontier 後の正値復帰) 違反 0 ✓。
- no-slip ピン (本レーンで追加取得): j=399 → frontier 6605 (g=43)、j=426 →
  frontier 7051 (g=44)。いずれも Beatty+1 (= 非slip 則) を維持し、slip が正確に
  j=401/428 だけに存在することを裏付け。

## 意味

- master 則 27n−4 の事前予測は**累計 8/8**
  (266,293,320,347,374 by 1215z; 401,428 by 1230z; **455 by 1330z 本レーン**)。
- **v=3 厳整除類 (j≡23 mod 27) の x+1 維持が j≤455 に拡張**。ディップ窓は
  j≤455 では未開放のまま (K8445 OPEN (4) の継続データ)。
- CONJ-BEATTY の機械確認範囲 v=3 は j≤428 → j≤455 に拡張 (有限センサスの
  拡張であり、全称主張ではない)。

## 次予測 (未実施・次回以降の掃引候補)

- n=18 → j = 482 (偶): g_偶 46→**48**、k_frontier 予測 =
  ⌊(446·482+380)/27⌋+1 = ⌊215352/27⌋+1 = 7976+1 = **7977** (27·7976=215352 割り切り)。
- 推定 ~530s → ckscan 3 分割 (budget 240s)。

## 再現

    # kit の fastfront.py と同一ディレクトリで
    python3 ckscan.py 455 7611 240 ckpt455.pck   # budget 切れで checkpoint JSON を出力
    python3 ckscan.py 455 7611 240 ckpt455.pck   # 再実行で done JSON (frontier=7531, g=47)

## ckscan.py 全文

```python
#!/usr/bin/env python3
"""Checkpointed wrapper around kit fastfront.DiagScan (MANIFEST-pinned
e28ff849). Replicates fastfront.scan(j,3,k_hi,k_lo=10) semantics exactly,
using the kit's own cell()/step(); adds only state persistence so a sweep
can span multiple 300s-capped bash calls. Usage:
  python3 ckscan.py J K_HI BUDGET_S CKPT_FILE
"""
import sys, time, pickle, os, json
from fastfront import DiagScan

def main():
    j = int(sys.argv[1]); k_hi = int(sys.argv[2])
    budget = float(sys.argv[3]); ckpt = sys.argv[4]
    if os.path.exists(ckpt):
        with open(ckpt, "rb") as f:
            st = pickle.load(f)
        assert st["j"] == j and st["k_hi"] == k_hi, "ckpt mismatch"
        sc, frontier, neg = st["sc"], st["frontier"], st["neg"]
        mono, zeros = st["mono"], st["zeros"]
    else:
        sc = DiagScan(j, 3, 10)
        frontier, neg, mono, zeros = None, False, [], []
    t0 = time.time()
    while sc.k <= k_hi:
        D = sc.cell()
        if D < 0:
            if not neg:
                frontier = sc.k; neg = True
        elif D == 0:
            zeros.append(sc.k)
        else:
            if neg:
                mono.append(sc.k)
        if sc.k < k_hi:
            sc.step()
        else:
            break
        if time.time() - t0 > budget:
            with open(ckpt, "wb") as f:
                pickle.dump({"j": j, "k_hi": k_hi, "sc": sc, "frontier": frontier,
                             "neg": neg, "mono": mono, "zeros": zeros}, f)
            print(json.dumps({"status": "checkpoint", "j": j, "k_reached": sc.k,
                              "k_hi": k_hi, "frontier_so_far": frontier,
                              "n_zeros": len(zeros), "sec": round(time.time()-t0, 1)}))
            return
    with open(ckpt, "wb") as f:
        pickle.dump({"j": j, "k_hi": k_hi, "sc": sc, "frontier": frontier,
                     "neg": neg, "mono": mono, "zeros": zeros, "done": True}, f)
    print(json.dumps({"status": "done", "j": j, "k_hi": k_hi, "frontier": frontier,
                      "g": 2*frontier - 33*j if frontier else None,
                      "mono": mono, "n_zeros": len(zeros),
                      "zeros_max": max(zeros) if zeros else None,
                      "sec": round(time.time()-t0, 1)}))

main()
```

## 追記 (同セッション継続): n=18 (j=482) も的中 — 事前予測 累計 9/9

- 上記「次予測」を同セッション内で実施。ckscan 3 call 制
  (240s+240s+109s, k_hi=8060)。
- **frontier = 7977, g = 48 — 予測どおり**。Beatty 式
  ⌊(446·482+380)/27⌋+1 = 7977 厳密命中 (27·7976=215352 割り切り)、
  g_偶 閉形式 36+2⌊(482−158)/54⌋ = 48 一致 (g = 2k−33j = 15954−15906)。
- zeros 151 個・zeros_max = 160 = ⌊481/3⌋ ✓・mono 違反 0 ✓。
- master 則 27n−4 の事前予測は**累計 9/9** (455 に続き 482 も本レーン)。
- v=3 厳整除類 (j≡23 mod 27) の x+1 維持は j≤482 に拡張、ディップ窓は
  未開放 (K8445 OPEN (4) の継続データ)。CONJ-BEATTY 機械確認範囲 v=3: j≤482
  (有限センサスの拡張であり全称主張ではない)。
- 次予測 (未実施): n=19 → j=509 (奇, g_奇 47→49,
  予測 k=⌊(446·509+380)/27⌋+1=8423, 27·8422=227394 割り切り)。推定 ~570s。
- provenance 注記: セッション中にサンドボックスがリセットされたため、
  j=455 の掃引 (リセット前) と j=482 の掃引 (リセット後) は別プロセスで
  実行。両者とも出版済み kit fastfront.py (sha256 e28ff849…, MANIFEST 照合)
  から復元した同一バイト列で実行しており、評価器の差異はない。

## 追記2 (同セッション継続): n=19 (j=509) も的中 — 事前予測 累計 10/10

- 追記の「次予測」をさらに同セッション内で実施。ckscan 3 call 制
  (240s+240s+231s, k_hi=8503)。
- **frontier = 8423, g = 49 — 予測どおり**。Beatty 式
  ⌊(446·509+380)/27⌋+1 = 8423 厳密命中 (27·8422=227394 割り切り)、
  g_奇 閉形式 37+2⌊(509−185)/54⌋ = 49 一致 (g = 2k−33j = 16846−16797)。
- zeros 160 個・zeros_max = 169 = ⌊508/3⌋ ✓・mono 違反 0 ✓。
- master 則 27n−4 の事前予測は**累計 10/10**。
- v=3 厳整除類 (j≡23 mod 27) の x+1 維持は j≤509 に拡張、ディップ窓は
  未開放 (K8445 OPEN (4) の継続データ)。CONJ-BEATTY 機械確認範囲 v=3: j≤509
  (有限センサスの拡張であり全称主張ではない)。
- 次予測 (未実施): n=20 → j=536 (偶, g_偶 48→50,
  予測 k=⌊(446·536+380)/27⌋+1=8869, 27·8868=239436 割り切り)。推定 ~660s。

## 免責

- 本エントリの結果は有限センサスの拡張であり、全称定理ではない
  (CONJ-BEATTY は K8441 の機構帰着による証明が本命の予想)。
- 11x11 empty board UNKNOWN / verdicts NOT consumed / WIN/LOSS adjudication
  is the chain owner's exclusive right.
- check.py/build.py not run (PC unreachable, scheduled task).
