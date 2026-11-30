# MANIFEST — kit `ag2q-q128-conic-census-monomial-20261130` (K1474)

## 内容
M_4 = {(t^4,t,1)} ∪ INF（GF(2^h), h=5,6,7）上の quadric C∩M_4 で
|C∩M_4| ≥ 8 となる (q, C) の完全列挙（国勢調査）。flats（b=0,
Theorem F）と非 flats（b≠0, Vieta 経由）の双方を数え上げ、polar 型
（conic / line pair / double line）で分類、q=64 では 4 点直線の幾何的
交叉検証、q=128 では Frobenius 軌道構造まで記録。

## ファイル
- `probe_k1474.py` — 一次実装（第一原始多項式、log/exp 表、c・q+g0 grid、e-外側）。全 assert PASS。実行 `python3 probe_k1474.py`（~36 s）。
- `verify_k1474.py` — 独立実装（第二原始多項式、carryless 乗算、g0・q+c 転置 grid、f-外側、canonical basis 部分空間列挙、ガウス消去による polar 型判定）。`python3 verify_k1474.py`（~26 s）→ ALL_OK (77 checks)。
- `fresh_run.sh` — probe/verify 各 2 走 + sha256 + cmp の自動再現性確認。
- `PROOF.md` — 数学的証明鎖 (L1)〜(L9)、主結果表、開発バグ開示、制限。
- `out/probe_k1474.json` — 主数値（kit id, probe_moduli, q32/q64/q128 辞書、例題、flat checks）。
- `out/verify_k1474.json` — 検証結果（V1〜V5、all_ok: true）。

## 主数値（詳細は PROOF.md §0）
- q=32: k≥8 計 620（全て flat）。非flat 0。
- q=64: k≥8 計 51,480 = flats 11,160 + 非flats 40,320。内訳 conic 8,640（全 flat）+ line pair 42,840（flats 2,520 + 非flats 21・1,920）。k=9: 72（全 flat conic）。4 点直線 336、外点 pair 42,840 と一致。
- q=128: k≥8 計 774,192 = flats 188,976 + 非flats 585,216（= 127・4,608、全て conic 型）。k=9 計 18,288（flats 2,032 + 非flats 16,256）。Frobenius: 660 orbits（658×size7 + 2×size1）。
- 部分空間サーベイ（既知値の再確認）: h=4,5,6,7 → 15/155/1395/11811、a2=0 は 0/0/9/127。

## 再現性
- probe 2 走 sha256 一致: ae0f5af23bb4ed0915bb9d2a0e49cf93b42b8dcd0f62728d75013c3ba327e10a
- verify 2 走 sha256 一致: 2a9583f39bf3b4109d283abd14362ec7d420f6e342b4395c05ba9bcda9838ab3

## ステータスの区別
- q=32/64/128 の d=4 k≥8 総数・内訳・Frobenius 軌道数: **有限全称・完全列挙・証明つき（PROVEN-EXHAUSTIVE）**。
- q=128 非flat 全例の conic 型・129 点・τ-mirror: 列挙された全例での検証（全称は列挙が担保）。
- N_norm=4608 の理論的説明: **なし（open）**。
- d=6, q=256, k=6/7 sporadic, 11×11 空盤: 本 kit の範囲外（open / UNKNOWN）。
