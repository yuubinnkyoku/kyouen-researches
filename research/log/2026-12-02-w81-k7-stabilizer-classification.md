# 2026-12-02 w81 高速レーン: k=7 安定化群分類（K1554）

- 着手時 HEAD: `13e606d8`（w80/K1553 出版済み）。着手後の並走 push なし（push 直前に再確認）。
- w72（k=5）・w73-80（k=6）シリーズの k=7 版として、PGL(2,q) の P¹(F_q) 上 7 点部分集合の安定化群の完全分類と軌道数 N₇(q) の閉形式を出版。

## 成果

1. **補題1（パターン制約・全称）**: Stab の元の位数は {1,2,3,5,6,7} に限定。S 上パターンは 2+2+2+1（ord2）/ 3+3+1（ord3 split, 3|q−1）/ 5+2（ord5, 5|q−1）/ 6+1（ord6, 6|q−1）/ 7（ord7: split・nonsplit・char7 unipotent）のみ。fp_S（S 内不動点数）が fp（P¹ 全体）と独立に選べる点が k=6 との違いで、3+3+1（fp 片方のみ S 内）と 5+2（fp 両方 S 内）が新規に現れる。
2. **定理1（型分類・全称・proved）**: T1, C2, C3, C6, S3, D5, D14, F42 のみ。S3 は char 3 のみ（char≠3 は split σ の fp 2点と τ 交換の矛盾で不可）。V4 不可（同一 torus の involution 一意性）、C4/S4/A4/F20/PSL(2,7)/D12 不可（位数 4 の元）。F42 = AGL(1,7) 型は char 7 のみ、Sylow-7 一意性で位数 7 元はちょうど 6 個。D5/D14 は normalizer lifting で 1 軌道。char 7 では 6+1 集合が F42 に吸収（N_C6 = [6|q−1] − [char7]）。
3. **定理2（軌道数閉形式・全称・proved）**: 上記 8 式。q=13 は N_T1 = 0。
4. **検証 4 レベル**: B1 全数 census 14 体（q=7..32）14/14 PASS・stabilizer 全件型判定、B2 witness 20/20（q=37..81、q=41 D14-nonsplit・q=49 F42/C6-absorbed・q=81 S3-unipotent 含む）、A 要素列挙 q=7..128 40/40、A extended 共役類公式 全素数幂 q≤100000（9696体）0 fail・cross-check 40/40 MATCH。三重独立実装で相互検証。

## 数値代表値（census 検証済み）

q=7: 1 orbit（F42, stab=42）/ q=8: 1（D14）/ q=9: 1（S3, 6+1 — PGL(2,9)≅S₆）/ q=11: 2（D5+C2）/ q=13: 5（D14+C6+C3+C2×2, T1=0）/ q=17: 10（C2×7+T1×3）/ q=27: 73（D14+S3×4+C2×17+T1×51）/ q=32: 148（C2×35+T1×113）。N₇(37)=276, N₇(49)=897, N₇(128)=47988。

## 開発中バグ（README にも記録）

divides のシフト演算子バグ、polymulRaw の負剰余符号バグ、primOf スコープ、(p,m) 引数仕様（w80 教訓反映）、witness D5@64 は 5∤63 で存在せずリストから削除、q=49 は census に --max-old-space-size=4096 不要（k=7 は C(50,7) で 99,884,400 subset…実際は q=49 を census ではなく witness のみ検証）。

## 制限・接続

11×11 は全時点 UNKNOWN・verdict 不消費・k-chain 測定なし。check.py/build.py は sandbox に repo 全体が無く未実行（慣例的開示）。cross-ratio 保存群として q 点版・r 人版の安定化群計算へ接続可能。w80 の L1-L3 論法の k=7 PSL 側（N₇^PSL）が次候補。

## 出版物

- `research/experiments/w81-k7-stabilizer-classification-20261202/`: README.md, proof.md, census.js, type.js, levelA.js, levelA2.py, witness.js, outputs/{w81_census.json, levelA_7_43.json, levelA_47_89.json, levelA_97_128.json, witness.log, la_ext.log}
- `research/knowledge/items/K1554-k7-stabilizer-classification.md`（push 直前 K1554 空き確認済み）
- この log。
