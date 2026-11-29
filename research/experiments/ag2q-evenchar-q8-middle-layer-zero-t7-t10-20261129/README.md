# K1435: AG(2,8) t=7..10 中間層ゼロ census (2026-11-29)

**主結果**: AG(2,8) のサイズ 7..10 の cap はすべてただ一つの hyperoval のアフィン部分に
含まれる [EXHAUSTIVE q=8 + 計数証明]。構造相関 u(S) = |H∩ℓ∞| ∈ {0,2} を全数で確認。
サイズ別 cap 全数ヒストグラム (1..10 = 64/2,016/37,632/404,544/2,145,024/4,158,336/
1,666,560/584,640/125,440/12,544、総 9,136,800) を出版。詳細は PROOF.md。

## 構成

- `src/census_a.js` — impl A (Node, 2×32bit mask 増分 DFS, 0.7s)
- `src/census_c.py` — impl C (Python, 完全独立: 共線判定で線構築・単一 int mask, 19s)
- `src/verify_k1435.py` — 65 checks (実装間一致・事前登録表・出版値較正・組合せ恒等式・
  K1434 出版 census (sha256 pin `79e1ddfd…`) からの中間層ゼロ導出・u=|H∩ℓ∞| 全セル)
- `out/` — census 出力 (各2走 byte-identical)・verify.json (ALL=PASS)・expected_sha256.txt
- `fresh_run.sh` — 全出力を src から再生成 (~25s)

## 再現

```sh
sh fresh_run.sh
```

宣言: `research/log/2026-11-29-ag2q-q8-middle-layer-zero-t7-t10-K1435-declaration.md`
完了: `research/log/2026-11-29-ag2q-q8-middle-layer-zero-t7-t10-K1435-completion.md`

標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費。
