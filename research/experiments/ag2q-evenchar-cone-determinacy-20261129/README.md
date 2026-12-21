# ag2q-evenchar-cone-determinacy-20261129 — AG(2,q) s=2 cone determinacy at EVEN characteristic (q=4, 8)

高速レーン (publish-then-execute・単一オーナー)。宣言は [DECLARATION.md](DECLARATION.md) (HEAD pin `babe9e73`・事前登録値は開示済み scratch から機械抽出)。完了 log は `research/log/2026-11-29-ag2q-evenchar-cone-determinacy.md`、知識正本は `research/knowledge/items/K1408-ag2q-evenchar-cone-parity-collapse.md`。

## 中央結果 (有限完全列挙・fail-closed)

1. **q=4 (GF(4)): cone 16 位置・q=8 (GF(8)): cone 5564 位置**。cone 内極大 cap は全て偶数サイズ (q4: {4,6}・q8: {6,8,10})。
2. **パリティ崩壊: 全 cone 位置で G(S)=|S| mod 2** (maxG=1・positions_by_k_g は各 k で単一値)。全称補題「終端が全て偶数サイズなら G=|S| mod 2」(証明は DECLARATION F) + 有限前提で説明。
3. **全12キー純粋** (kM から K5 まで混合 0)・mixed_signatures 空。K3 (子profileのみ) は q=4,8 でも純粋 → K3 崩壊は引き続き q=13 (奇数標数) 固有。
4. **縮退配置の k 衝突は q=4,8 で 0** (q4: 1群・q8: 5群・各 (profile,nc) 群は単一 k)。縮退群の G は常に K1298 単一Mパリティと整合。
5. 奇数標数との対比: G=(min M−k) mod 2 則は q=4,8 で違反 0、q=5/7/9 で 7/30/4365 違反。
6. **板全体の cap 完全列挙**: AG(2,4) 1793 cap・極大 {4:120, 6:48}; AG(2,8) 9,136,801 cap (出版 K1300 センサスと正確一致)・極大 {6:959616, 8:20160, 10:12544}。「**AG(2,q) 偶数 q の全極大 cap が偶数サイズ**」は q=4,8 で確認、一般は予想。
7. sechist 閉公式 (hist[2]=C(k,2), hist[1]=k(q+1)−2C(k,2)) が q=4..9 の直線掃引と完全一致 (全称証明つき・K1407 強化形の全標数拡張)。

## 構成

- `scripts/cone_keys_even.c` — 出版 K1407 `cone_keys13.c` への偶数体四則 (GF(4)=GF(2)[x]/(x²+x+1), GF(8)=GF(2)[x]/(x³+x+1)) と HBITS の q=8 ヘッドルームのみ追加 (他は不改変・奇数 q 出力の全 field 一致で較正)。
- `scripts/py_cone_even.py` — 独立第2実装 (from scratch・profile は終端超集合の直接部分集合計数・割り算漸化式不使用)。
- `scripts/boardwide_caps.py` — 板全体 cap 完全列挙。
- `scripts/verify_even.py` — fail-closed 検証器 V1..V9。
- `scripts/fresh_run.sh` — 全出力の fresh 再生成 + 検証 (zig cc 0.13.0 pin `d45312e6`)。
- `out/` — fresh 出力: cq{4,5,7,8,9}.json, deg{4,5,7,8,9}.json, cq{4,8}F2.json, pycq{4,5,7,8,9}.json, boardwide_q{4,8}.json, fresh_run.log。
- `calibration/` — 出版 K1407 kit の cq{5,7,9}.json / deg{5,7,9}.json (main `a7e1598d` 時点・sha は MANIFEST 参照)。

## 再現

```sh
sh scripts/fresh_run.sh   # ~3分 (板全体 q8 列挙が律速)
```

標準 11×11 盤の verdict は消費しない (全時点 UNKNOWN)。数値は有限計算結果であり、偶数 q への一般外挿は「予想」と明示して扱う。
