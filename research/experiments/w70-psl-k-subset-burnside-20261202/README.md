# w70: PSL(2,q) k-部分集合軌道数 N_k^PSL(q) の全称 Burnside 閉形式と G_split の全称閉形式

高速レーン w70（2026-12-02）。w68/K1540（AGL 側）・w69/K1541（PGL 側）の
直接の続編で、K1538 と K1541 が open として残した「PSL 分裂（G_split）の
一般則」を全称閉形式で解消する。

## 主張（詳細な証明は proof.md）

**定理1（全称・全素数冪 q・全 0 ≤ k ≤ q+1）**

- q 偶: N_k^PSL(2^f) = N_k^PGL(2^f)（K1541 式・PSL = PGL）。
- q 奇:
  N_k^PSL(q) = [ C(q+1,k) + (q²−1)·f_unip(k)
    + Σ_{d | (q−1)/2, d≥3} q(q+1)φ(d)/2 · f_split_d(k)
    + [q≡1 mod 4]·q(q+1)/2·f_split_2(k)
    + Σ_{d | (q+1)/2, d≥3} q(q−1)φ(d)/2 · f_non_d(k)
    + [q≡3 mod 4]·q(q−1)/2·f_non_2(k) ] / ( q(q²−1)/2 )
  （f_* は K1541 と同一・f_unip の C(q/p, ·) に注意）

構造的ポイント: unipotent は PSL に全所属（det=1）・split は
「λ が平方 ⟺ ord | (q−1)/2」・nonsplit は「torus ∩ PSL が半分で
位数 | (q+1)/2」・位数 2 の両項は q mod 4 で片方だけ寄与。

**定理2（G_split の全称閉形式・K1538 の open を解消）**
PGL 軌道のうち PSL で分裂するものの個数
G_split(k,q) = N^PSL − N^PGL の分子展開閉形式（proof.md §4・
GsplitCF 参照）。k=3 では [q≡1 mod 4] に特化し K1531/K1538 の
2 軌道則を独立に再現。

**系**: 補対称性 N_k = N_{q+1−k}・N_2 = 1・
N_3 = 2 ⟺ q ≡ 1 (mod 4)。
K1538 定理 R 経由で **p0 避け直線上 k 点族の Γ-軌道数が全 k・全 q で
閉形式確定**（K1541 では各 q の有限値のみだった）。

## 数値表

- `outputs/w70_identity_table.txt`: N_k^PSL(q) と G_split(k,q) の
  表（q ≤ 293 の素数冪・k = 2..6）+ 計数恒等式（q ≤ 1000 奇素数冪
  184 体）+ 補対称性全検証。

## 検証（すべて有限機械検査・claims と区別すること）

| # | 検査 | 範囲 | 結果 |
|---|---|---|---|
| V1 | PGL 全要素列挙・perm 全単射性・|PGL|, |PSL| | 21 体（q ≤ 49 + 32/16/8/4/2） | ALL OK |
| V2 | 要素ごと Burnside = 閉形式（PSL 側） | 21 体 × k=2..8 | ALL OK |
| V3 | 要素ごと Burnside = 閉形式（PGL 側・K1541 独立再実装） | 21 体 × k=2..8 | ALL OK |
| V4 | GsplitCF = N^PSL − N^PGL | 21 体 × k=2..8 | ALL OK |
| V5 | 独立 orbit センサス（全要素 orbit walking・PSL/PGL 両側・split も） | q ∈ {3,5,7,9,11,13} × k=2..6 | ALL OK |
| V6 | w69 出版 PSL 値との機械照合（正規表現抽出・手転写なし） | 18 ファイル・80 値 | ALL MATCH |
| V7 | 計数恒等式（補題B） | 奇素数冪 q ≤ 1000・184 体 | 0 不一致 |
| V8 | 補対称性 | q ≤ 300 素数冪 × 全 k | 0 不一致 |

PSL 所属判定は det の平方類（Frobenius 判定）で行い、
生成元・closure BFS・Schreier-Sims を一切使わない
（w69 §7 の SS 異常とは無関係の独立実装）。

## ファイル

- `proof.md`: 全称証明（補題A/B・定理1・定理2・系）
- `w70.js`: 主検証器（V1–V5・出力は `outputs/w70_output.txt`）
- `w70_w69_cross.js` → `outputs/w70_w69_cross.txt`: V6
- `w70_identity_table.js` → `outputs/w70_identity_table.txt`: V7/V8 + 表

再現: `node w70.js && node w70_w69_cross.js && node w70_identity_table.js`
（Node 22・約 66 秒）

## 標準盤への影響

なし。本項は Γ/p0 避け直線族の軌道数理論の一般化であり、
標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108} の
verdict は不消費（全時点 UNKNOWN）。

## 次候補

- k ≥ 5 の per-orbit 分裂判定（cross-ratio 類の一般化・k=4 の P4 対応物）
- H 内 4 点族（nExt ≥ 1・part211 q=9 残差）への再接続
- r 人対戦・d 次元版・Grundy・極大配置（元の優先課題）
- base.js SS 異常の再監査（w69 §7 引き継ぎ）

