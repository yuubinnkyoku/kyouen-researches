---
id: K8459
title: 各列ちょうど2点のuniform-2安全配置はn=4..9で存在しない
kind: computation
status: computed
topics: [maximum-safe, geometry, verification]
aliases: []
relations:
- type: related
  target: K0029
  note: 既知のK_n値は変更しない。K_7=14とn=9の18石下界について、2n点証人は一様2列では実現できないことを有限計算で示す。
- type: related
  target: K0143
  note: 最も単純な係数2の列プロファイルに対する有限な負の構造結果。n≥10や漸近的な2n−O(1)構成を否定しない。
artifacts:
- path: research/experiments/column-profile-safe-sets-20270102/README.md
  role: source
  note: 定義・代数恒等式・事前登録cap・結果・再現手順・trust boundary。
- path: research/experiments/column-profile-safe-sets-20270102/scripts/column_profile.cpp
  role: solver
  note: 直接det4による禁止四点組生成、全数census、完全DFS。
- path: research/experiments/column-profile-safe-sets-20270102/scripts/verify.py
  role: verifier
  note: repoのdet4を使う独立Pythonによるcensus・DFS・既存証人の再計算。
- path: research/experiments/column-profile-safe-sets-20270102/scripts/sat_verify.py
  role: verifier
  note: pair selectorと点変数の独立SAT符号化、2 backendのcalibrationとUNSAT検査。
- path: research/experiments/column-profile-safe-sets-20270102/output/verification.json
  role: data
  note: 103,345 checks、mismatches 0の統合検証記録。
- path: research/experiments/column-profile-safe-sets-20270102/output/sat_results.json
  role: data
  note: complete=true、12/12 UNSAT、DFS一致、CNF hash、solver calibration。
- path: research/experiments/column-profile-safe-sets-20270102/output/identity_checks.json
  role: data
  note: 2つの行列式恒等式についての2,000個の厳密な値比較。
- path: research/experiments/column-profile-safe-sets-20270102/output/reproduction.json
  role: data
  note: 全8個のC++ JSONを別temporary directoryで再生成し、timingのみを除いたcanonical比較が8/8一致。
- path: research/experiments/n7-all-maximal-20261221/README.md
  role: source
  note: n=7の14石極大配置完全catalogという既存記録。本項目ではその完全性を再証明せず、16配置の性質だけを独立に再計算する。
scope: "[0,n-1]^2上で各列ちょうど2点を持つ配置のうち、共円または共線する4点を含まないものを、n=4..9について全数censusまたは完全DFSで調べた有限計算。3点共線は禁止しない。n≥10、2点/列以外のプロファイル、K_nの値、漸近構成には主張しない。"
evidence: "直接det4によるC++ DFSと、repoのdet4を使う独立Python、2つのcalibrate済みSAT backendのUNSATが一致。n=4,5は全配置のcensus、n=4..9は完了したDFS。Pythonのn=9 replay timeoutは成功に含めず、n=8,9はSATで独立検査した。"
---

# Uniform-2列プロファイルの有限な排除（n=4..9）

安全性はrepo標準の `K_n` と同じく、**共円または共線する4点を持たない**ことである。3点共線は許可する。uniform-2は、各列 `x` にちょうど2点 `(x,f(x)),(x,g(x))`（`f(x)<g(x)`）を持つ配置を意味する。

直接 `det4` から作った禁止四点組だけでpruneする完全DFSは、次の全枝を完了し、safe配置を1つも見つけなかった。

| n | pair trials | safe uniform-2配置 | 完了 |
|---|---:|---:|---|
| 4 | 318 | 0 | yes |
| 5 | 3,390 | 0 | yes |
| 6 | 34,800 | 0 | yes |
| 7 | 324,492 | 0 | yes |
| 8 | 2,881,396 | 0 | yes |
| 9 | 26,943,228 | 0 | yes |

したがってn=4..9では、uniform-2の安全な2n点配置は存在しない。`K_7=14` および18石安全配置が存在するn=9では、安全な2n点配置は必ず混合した列プロファイルを持つ。転置により、各行ちょうど2点の安全な2n点配置も同じ範囲で存在しない。これは **`K_n` の値の更新ではない**。

## Censusと代数恒等式

n=4の全1,296配置とn=5の全100,000配置について、直接行列式と列多重度別の式を比較した。不一致は0である。最小禁止四点組数はn=4で2（12配置）、n=5で1（2配置）だった。n=5の2最小配置はいずれも `(2+2,2+1+1,1+1+1+1)=(0,0,1)` で、下の2レベルを同時に零にしても4列パターンの残差が1個残る。

使用した厳密な恒等式は次の2つである。

```text
det4[(x,u),(x,v),(z,s),(z,t)]
  = (z-x)(v-u)(t-s)((u+v)-(s+t))

det4[(x,u),(x,v),(y,w),(z,t)] = (u-v)E
E = (t-u)(t-v)(y-x)+(z-x)(z-y)(y-x)-(z-x)(w-u)(w-v)
```

これらは行基本変形と3次行列式の展開から導かれる。`identity_checks.json` の2,000個の厳密な値比較は回帰検査であり、証明の代替ではない。存在DFSはこれらの式を使わず、直接 `det4` だけで禁止四点組を作る。

## 独立検査と範囲

統合記録 `output/verification.json` は **103,345 checks、mismatches 0** である。repoの `round25_forced_verify.py:det4` を使うPython実装がn=4,5の全censusとn=4..7のDFSを再計算し、節数・safe数・証人まで一致した。n=9までのPython replayは外部timeout 300秒に達したため成功に含めず、n=8,9は独立SAT符号化で検査した。別temporary directoryでのC++再走は、`elapsed_seconds` だけを除いたcanonical JSONで8/8一致した（`output/reproduction.json`）。

SAT側では、CaDiCaL 1.9.5とGlucose 4.2がそれぞれSAT/UNSAT基本例と100個のランダム小CNFのbrute-force比較を通過した。両backendともn=4..9の全12ケースでUNSATを返し、DFSと一致した。n=9のCNFは405変数・35,560節で、`sat_results.json` にCNF hashと `complete=true` を記録する。Kissat 4.0.4はcalibration中のnative crashにより除外した。

n=7の既存完全catalogから展開した16配置は、全て安全・極大・非uniform-2であることを独立に再計算した。ただしcatalog自体の完全性は既存記録への依存であり、ここで再証明したわけではない。W9も安全で混合列 `[3,2,2,1,1,2,2,3,2]` を持つことを再確認した。

本項目はn=4..9のuniform-2という特定プロファイルだけを排除する。n=10はK8470が別項目で扱う。混合列プロファイル、`K0143` の明示的な `2n−O(1)` 無限族、漸近下界には影響しない。

## 統合メモ

originの別laneとのK8459衝突について、先に公開された本項目がK8459を維持し、別laneのT18-EXACT項目がK8461へ改番されることがorigin上で確認された。本項目のIDと数学内容・証拠は維持する。
