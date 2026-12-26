# k63kill (2026-12-26 0545z fastlane)

K63 (q0=6) の p⁵/p⁶ に対する gap-18 ペア方程式 24 本を全滅させた
（**K63-P56-DEATH**）。K3332 K63-FORM と合わせて、
R型で k=3・D_x=3 ⟹ **M = p·q²（R型）** が確定した。

## 結果

1. **K63-P56-DEATH〔全称・初等〕**: q0=6・D_x=3 は A-gap = q0·h = 18 を
   強制する（K3330 INERT-FREE と同枠）。p⁵/p⁶ クラスの 3 点は
   同 flavor（f(w) = Σ e_p·f_p が指数分割に依存しない・K3332）なので、
   gap-18 ペア条件は q0=4 の P56-DEATH と同じ 24 方程式
   （3 ペア × 2 flavor × {diff, sum} × 2 form・因数分解は K3331 キットで
   4,032 検査済み）で RHS が ±18 になったものに尽きる。
   - **15 本は即死**: 9 本は 2-adic（例: 8mn²(m²−n²) = ±18 ⟹
     4·(整数) = ±9）、6 本は p ≥ 5 > 9/2（|小因子| = 9/p < 2 ⟹
     {0, ±1} がすべて素数条件と矛盾）。
   - **9 本は約数 | 9 の完全列挙**で閉じる（m | 9・n | 9・n² | 9・
     (m²−n²) | 9・mn | 9 の各場合、u² | c による双二次全列挙と
     (m−n)(m+n) = d の因数対全列挙）。
   - **全 24 方程式の整数解は 0 個**（q0=4 の ±8 のときの p=2 退化
     (±1,±1) すら解にならない・18/2 = 9 が奇数のため）。
   よって **M = p⁵/p⁶ の q0=6 クラスは gap-18 ペアを 1 つも持たず、
   特に D_x ≠ 3**。
2. **系（K3332 K63-FORM と合わせ）**: R型で k=3・D_x=3 ⟹
   M ∈ {p⁵, p⁶, pq²} のうち p⁵/p⁶ が死に、**M = p·q²（R型・
   1 乗素数の ε = 0）が強制**。(−3,3,0)@q0=6 の排除は
   pq² 側（R型）と I型側（k=3 分類 OPEN・M=12325 = 5²·17·29 が
   I型で D_x=3・z=−4 を実現する既知例）に残る。

## 検証（決定的）

- kill: 24 方程式の完全列挙・**解 0 個・ALL-DEAD**
  （badVerification も 0・候補すら現れない）。
- brute B=60: |m|,|n| ≤ 60 の全 (m,n) で |F| = 18 直探索・**0 hits**
  （約数列挙の交差検証・非素数 p も含めて 0）。
- scan p ≤ 5000: p⁵/p⁶ 全クラス（点を持つ 3,256 + k=0 が 2,008）で
  **D_x=3 は 0 件**。badk = 1,360 は I型 p⁶ の k=1 クラス
  （K3332 理論と整合・R型は一斉で k ∈ {0,3}）。
- control: 既知の q0=6・D_x=3 クラス M=12325（K3330 census の
  kernel (−4,3,0)）が本キットの classPoints + analyze で
  両 w0x について (X,T,Dx,Dy,z) = (27,28,3,0,−4) を正確に再現
  （**陽性対照 PASS**・q0=6 機械の妥当性を実証）。

## 24 方程式の死因内訳

| 死因 | 方程式 | 個数 |
|---|---|---|
| 2-adic（偶 = 奇） | p5-re-d01/d02/d12, p5-im-d02/s01/s12, p6-re-d02, p6-im-d02/s02 | 9 |
| p ≥ 5 > 9/2 | p5-re-s12, p5-im-d12, p6-re-d12/s12, p6-im-d12/s12 | 6 |
| 約数 9 完全列挙 | p5-re-s01/s02, p5-im-d01/s02, p6-re-d01/s01/s02, p6-im-d01/s01 | 9 |

## ファイル

- `scripts/k63kill.js`: 4 モード検証器（kill / brute / scan / control）。
  Node.js stdlib のみ・決定的。
- `outputs/k63kill-kill.json`: 24 方程式・解 0・ALL-DEAD。
- `outputs/k63kill-brute-60.json`: B=60 直探索 0 hits。
- `outputs/k63kill-scan-5000.json`: p ≤ 5000 掃引・dx3=0・k 分布付き。
- `outputs/k63kill-control.json`: M=12325 陽性対照 PASS。
- `MANIFEST-sha256`: 上記のハッシュ。

## エピステミック状態

K63-P56-DEATH は手証明（初等・全称・任意の p ≡ 1 (mod 4) 素数）。
残る OPEN: R型 pq² の gap-18 方程式（PQ2-FAMILY の q0=6 類似）・
I型を含む k=3 の M 形式分類（5·17·37² = 116365 型・
M=12325 は I型で D_x=3 を実現済み）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
