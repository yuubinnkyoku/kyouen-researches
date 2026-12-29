# 残余P/N packedの独立予算付きディスパッチ

K8045の疎word判定を現行残余kernelの入口に接続できるか、本番コードを変更せず同一clutterで検査する。

## 適用と正しさ

現行 cpp/solvers/kyouen_dfpn_root.cpp の residual_verdict は exact clutterを生成し、outcome_onlyならoutcome、その他はSGを用いる。独立exact recursion (2114付近) とDFPN frame (2478付近) は証明DAG収集中でない場合かつ残余予算正の場合にだけこの入口を使い、UNKNOWNを確定保存しない。shadow checkはSGを別途呼ぶ。提案は opt-in の outcome_only にのみ適用し、既存SG・証明収集・既定動作を変えない。実際のDFPN本体には未統合。

dispatchは閉形式closed_grundyを優先し、任意の既存compressの後、live maskを密に振り直す。閉形式・compressはSGの零非零を保存し、密な頂点再ラベルは同型。サイズgate以下なら K8045 のpacked recurrenceを実行、rootがP/N確定した時だけ値を返す。サイズ超過・予算不足時は従来outcomeにfallbackし、未完了ならUNKNOWN。従って確定した値は正しい。shadow/SGを置換も証明DAG生成もしない。

legacy予算は従来再帰呼出しの費用、packedは独立work-token予算（root単位、さらに一試行上限）を用いる。packed admissionは再帰枠を1消費し、preflightの準備5W+各辺高位superset数、各round 1+L(2(n+1)+1)を前払いする。W=ceil(2^n/64)、Lは非零word数。予算不足の部分計算を捨てても消費済み枠は戻さない。legacy初期−残=legacy_calls+admissions、work初期−残=packed_units。これは決定的な処理課金proxyでありCPU命令数や時間の厳密上界ではない。n≤20では4word配列+activeのpayload約576KiB以下（別の構造処理・コンテナ等除く）。root別quota・統合時の全体時間計測が必要。

## 有限監査

現行 main aaeb616bf41c18fc5831786efc0e0778b3b8f4d8、残余header blob 7273772f8391b11c3a5a4f91fe43949ad766cb33。K8045の18局面に9局面の合法凍結延長を足した計27実11×11終盤 (n≤20) と80小乱数の全安全SG audit、疎ラベル・7704予算設定を照合。2675 UNKNOWN・795 packed途中abortを含み、確定値と残予算恒等式が全一致。UBSan監査もPASS。

O3・101回順序交互、fresh memoの各9局面合計中央値μs（独立2回）：

|組|既存root|dispatch20 root|強い配列memo root|既存cold全子|dispatch20 cold全子|
|---|---:|---:|---:|---:|---:|
|0|63.463 / 61.601|4.336 / 4.236|8.452 / 7.320|127.299 / 118.014|54.651 / 52.527|
|1|476.255 / 467.281|38.147 / 37.916|50.755 / 50.745|1080.9 / 1095.61|311.42 / 311.19|
|2 (n9–20)|3346.27 / 3057.61|878.637 / 844.408|249.758 / 246.464|7016.76 / 6656.83|1482.54 / 1334.8|

既存root比約3.6–14.6倍、cold全子約2.2–5.0倍。しかし広い組2では強い配列memoの約3.4–3.5倍遅い。compress前処理は全組で悪化傾向。よって20点を一律packedに渡すことは勧めず、未解決初期盤への影響は未測定。実際のDFPNとの統合、quota校正、各局面構造による適応選択は次の検証課題。

再現（本ディレクトリから）:
```sh
python scripts/make_cases.py > output/cases.txt
g++ -O3 -std=c++17 -I ../../../cpp/solvers -I ../sparse-word-retrograde-20261230/scripts scripts/dispatch.cpp -o /tmp/packed-dispatch
/tmp/packed-dispatch < output/cases.txt > output/audit.json
```
K8045 bench.cppをmain改名して参照する。印字の時間は環境依存、UBSan時間は速度比較に利用しない。
