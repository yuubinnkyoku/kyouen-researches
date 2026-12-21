# Kit: 古典族 × translation 非交差の全称証明と closure サイズ分類 (K1496)

K1495 次課題 1 の「seg/sg/34 の translation 非交差」を全称証明で閉じる。
数学的内容は `PROOF.md` を参照（定理 T1–T5・系 C1・K1495 予測表 erratum）。

## ファイル

- `PROOF.md` — 全称証明（T1: orbit(6) は全 2 冪と交わらない / T2: orbit(σ+γ)
  の例外は h=5 のみ / T3: orbit(3σ+4) の例外は h=5 のみ / T4, T5: closure
  サイズ / 系 C1: 古典族 ∩ Trans(h) = ∅）
- `verify_a.js` — 実装 A（egcd 逆元による軌道 BFS）。h = 5,7,…,61 全奇数で
  T1–T5・cross-family・N(h) 公式・既知センサス一致を検査。決定論的。
- `verify_b.js` — 実装 B（独立: 逆元を使わない PGL(2, Z_n) 分数表現）。
  同一主張を検査。
- `run_all.sh` — 両実装 2 走ずつ + byte 同一性検査 + 両実装表一致検査。
- `out/` — 実行出力（verify_a_run1/2, verify_b_run1/2）。各実装 2 走 byte 同一、
  両実装の数値表は完全一致。

## 主な検証内容（各 h 奇数 5..61、BigInt・決定論的）

1. |orbit(6)| = 2 (h=5) / 6 (それ以外)、|orbit(σ+γ)| = 2 (h=7) / 6、|orbit(3σ+4)| = 6。
2. orbit(6) ∩ {2^k} = ∅（全 h）、orbit(σ+γ) と orbit(3σ+4) は h ≥ 7 で 2 冪と交わらない
   （h=5 の例外要素 {4,8} を厳密に再現）。
3. cross-family: h=5 orbit(A)=orbit(B)、h=7 orbit(B)=orbit(6)、h=9 orbit(A)=orbit(B)、
   h ≥ 11 で pairwise disjoint（計算確認・全称証明は残務）。
4. translation 部分 |∪_{gcd(i,h)=1} orbit(2^i)| = N(h) = 3+6(φ(h)/2−1)（K1494 と独立一致）。
5. 古典族軌道 ∩ Trans(h) = ∅（h ≥ 7）、h=5 は orbit(A)=orbit(B) ⊂ Trans(5)。
6. U(h) = 2 (h=5), 8 (h=7), 12 (h=9), 18 (11 ≤ h ≤ 61)。
7. h ≤ 15 の既知センサス（11, 23, 27, 45, 51, 39）と |N(h)+U(h)| 全件一致。
   h ≥ 17 の `union_known` 列は既知構成族の和集合サイズ（census と等しいとは
   限らない。Glynn Th 2.14 は h ≤ 28 まで）。

## 再実行

```sh
./run_all.sh   # KIT_OK が出れば全検査 pass
```

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class
は全時点 UNKNOWN・verdict 不消費。
