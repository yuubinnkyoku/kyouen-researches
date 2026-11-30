# K1486 — 偶数 h の translation 軌道構造と member 総数公式

## 1. 主張

h = 4, 6, ..., 30 の全偶数 h (q = 2^h, m = q−1) について検証した計算事実:

- **(i)** 単位元 i (gcd(i, h) = 1) の Theorem 2.13 六変換軌道は
  orbit(2^i) = orbit(2^{h−i}) (逆元類 {i, h−i} に merge)。
- **(ii)** 逆元類の異なる軌道は互いに disjoint。
- **(iii)** サイズ: orbit(2^1) = 3 要素 {2, 2^{h−1}, q−2}
  (1−2 = −1 = q−2・1/(1−2) = q−2 の縮退)、他の類は 6 要素。
- **(追加・verify チャンネル)** 各軌道の 2 べき要素はちょうど
  {2^a, 2^{h−a}} (他の 4 変換値 1−2^a 等は非 2 べき)。これが
  軌道 disjointness の機構 (2 べき部分の非交差性)。

**系 (member 総数公式)**: 偶数 h の translation 軌道 member 総数は

  N(h) = 3 + 6(φ(h)/2 − 1)

(h=4,6→3・h=8,10,12→9・h=14,18→15・h=16,20,24,30→21・h=22→27・h=26,28→33)。

## 2. 予想 (計算事実との区別)

- **予想 E (h ≤ 10 で確認済み)**: 偶数 h の単項 hyperoval census は
  translation 軌道 ∪ orbit(2^i) に等しい (Segre/Glynn は h 奇限定)。
  h=6 (q=64: 3 指数)・h=8 (q=256: 9 指数)・h=10 (q=1024: 9 指数) で
  K1481–K1485 センサスと精確一致。**h=12 (q=4096) では census = 9 指数、
  そのうち 6 は orbit(2^5) = orbit(32) の要素**という予測を生成。
  h ≥ 12 は census が未計算のため予想であり、q=4096 センサス
  (16MiB M 表問題) が直接的検証手段。
- 予想 E の全称化には「census に非 translation member が存在しない」の
  証明 (Glynn Theorem 2.14 の h ≤ 28 依存) が必要で本項の範囲外。

## 3. 検証

- probe (反復拡張 Euclid): (i)(ii)(iii) と member 総数を h=4..30 全偶数で
  70 group checks ALL_OK・2 走 byte 同一。
- verify (独立実装・再帰拡張 Euclid・六変換直接適用): 同判定に加え
  2 べき要素の精確性を確認、120 checks ALL_OK errors=0。
- h ≤ 30 は 2^h < 2^53 で double 演算が正確 (それ以上は BigInt 要)。

## 4. 開発ノート

- verify 初版は brute-force 逆元 (h=30 で m≈10^9 の線形走査) で
  timeout したため再帰拡張 Euclid に変更 (アルゴリズム差異は保持)。
