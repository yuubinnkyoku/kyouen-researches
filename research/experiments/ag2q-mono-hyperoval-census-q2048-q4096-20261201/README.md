# ag2q-mono-hyperoval-census-q2048-q4096 (2026-12-01, K1488)

単項 hyperoval 指数センサスの q=2048 (h=11)・q=4096 (h=12) 拡張。
K1484 が残した q=2048 (16MiB 問題) と K1486 予想E の h=12 直接検証を、
M 表不要の slope-injectivity 判定で実行。

## 結果

- q=2048: **45 指数** (translation 27 + Segre 6 + Glynn σ+γ 6 + Glynn 3σ+4 6・完全帰属)
- q=4096: **9 指数** {2,32,128,1322,2048,2774,3968,4064,4094} (= closure(2) ∪ closure(32)・**K1486 予想E 検証成立**)

## ファイル

- census_a.js / census_b.js: 2 独立実装 (多項式・走査順・RNG 相違)
- closure_attribution.js: 六変換閉包による帰属・整合検査
- out/: canaries・両実装出力・帰属分析・比較結果
- run_all.sh: 再現手順 (node 必須)

詳細は PROOF.md。item: K1488-monomial-hyperoval-exponent-census-q2048-q4096.md
