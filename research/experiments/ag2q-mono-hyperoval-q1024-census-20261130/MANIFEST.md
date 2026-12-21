# MANIFEST — ag2q-mono-hyperoval-q1024-census-20261130

K1484: 単項 hyperoval 指数センサス q=1024 (h=10)。EXHAUSTIVE 全 1021 指数。

## 結果

- member: **9 指数 {2, 8, 128, 146, 512, 878, 896, 1016, 1022}**
- 既知族: translation {2,8,128,512} (gcd(i,10)=1) + CN3 {1022}。
  Segre (gcd(6,1023)=3)・Glynn (2k≡1 mod 10 不能) は h=10 に存在しない。
- **beyond-classical: 4 指数 = 2 逆元対 {146,1016} {878,896}**
- 追加対個数: h=5,6: 0 対・h=7: 5 対・h=8: 2 対・h=9: 7 対・h=10: 2 対
  (偶数 h で少ない・観察)。

## ファイル

- `probe_k1483.ts` と同じ slope-injectivity 判定 (K1482 補題)。
  probe_k1484.ts: センサス・既知族交叉・逆元閉包 (modulus 0x409)。
- verify_k1484.ts: 第 2 modulus 0x40F によるセンサス再計算・
  全 9 member の完全 pairwise no-3-collinear 証拠 (525,825 点対 sort-scan)・
  非 member 1012 指数の witness (422 N 共線 + 590 slope 衝突 det 確認)・
  beyond-classical 4 指数のランダム直線 0/2 チャンネル。
- out/probe_k1484.txt・out/verify_k1484.txt: 実行出力 (各 2 走 byte 同一)。
- PROOF.md: 証明・開示記録。

## 検証境界

slope 補題は K1482 で証明済み。本項の追加検証は (a) 第 2 GF でのセンサス
一致 (b) 全 member の pairwise 直線全単射 (=no-3-collinear と同値・補題
不使用) (c) 全非 member の witness (d) ランダム直線 0/2。
全称定理 (一般 h の member リスト) は主張しない。
