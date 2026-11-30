# MANIFEST — ag2q-mono-hyperoval-q256-census-20261130

K1482: 単項 hyperoval 指数センサスの q=256 拡張。

## files

- `probe_k1482.ts` — 第一実装 (modulus 0x0b/0x13/0x25/0x43/0x83/0x11b・carryless 乗算表・slope-injectivity 判定)。q∈{8..256} 全指数。
- `verify_k1482.ts` — 独立第二実装 (modulus 13/25/41/91/137/299・Rabin 既約性検査・log/exp 乗算・(q+2) 点完全 3 点列挙・非 member witness を det 確認)。q=256 期待値は probe センサスを埋め込み、不一致なら FAIL。
- `out/probe_k1482.txt` — probe 出力 (36 checks ALL_OK・2815 byte・2 走 byte 同一・再生成と diff 一致確認済み)。
- `out/verify_k1482.txt` — verify 出力 (20 checks ALL_OK・11152 byte・2 走 byte 同一・FNV1A32 census-lines 6be8f2ed・q=256 witness 245 件収録)。
- `PROOF.md` — 判定補題の証明・結果表・構造観察・3 検証チャンネル・文献との関係・開示。
- `fresh_run.sh` — 再実行手順。

## md5sums (本 kit)

```
71d992d2d882612e7590d192cf58c592  probe_k1482.ts
0adf5552fa9bf881134c8fe8cbdb0a84  verify_k1482.ts
b3660207a6d45cf7f6624cb8dc6740b9  out/probe_k1482.txt
26cdaade99569ba9be98c7e03039c43f  out/verify_k1482.txt
```

## 結果要約

- q=256: **9 指数 {2, 8, 32, 74, 128, 182, 224, 248, 254}** (EXHAUSTIVE・全 253 指数)。
- 既知族 = translations {2,8,32,128} + CN3/regular {254}。新規 {74,224}, {182,248} (2 逆元対・3/5 bit 指数)。
- q≤128 は K1481 出版表と probe/verify 両実装で完全一致。
