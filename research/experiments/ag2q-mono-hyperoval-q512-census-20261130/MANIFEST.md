# MANIFEST — ag2q-mono-hyperoval-q512-census-20261130

K1483: 単項 hyperoval 指数センサス q=512 (h=9・Glynn が存在する最小の h>7)。

## files

- `probe_k1483.ts` — 第一実装 (modulus x^9+x^4+1・slope-injectivity 判定)。全 509 指数。
- `verify_k1483.ts` — 第二実装 (modulus x^9+x+1・全指数 witness det 確認・代表 6 member の C(514,3) 完全列挙)。
- `out/probe_k1483.txt` — probe 出力 (6 checks ALL_OK・2 走 byte 同一)。
- `out/verify_k1483.txt` — verify 出力 (11 checks ALL_OK・2 走 byte 同一)。
- `PROOF.md` — 結果・Glynn 予言の確認・追加 7 逆元対・検証・開示。
- `fresh_run.sh` — 再実行手順。

## 結果要約

- q=512: **27 指数** (EXHAUSTIVE・全 509 指数)。
- 既知族はすべて出現: translation 6 本・Segre {6,426}・**Glynn {160,412},{100,46} (σ=32, γ=128 の一意解どおり)**・CN3 {510}。
- 古典族を超える **14 指数 = 7 逆元対** {34,496} {86,410} {102,506} {170,508} {342,384} {352,466} {478,480}。
- 追加対の個数: h=7 で 5 対・h=8 で 2 対・h=9 で 7 対 (偶数 h で少ない・観察)。
