# claim 2026-12-25 1825z: emxenreconcile

- **status: CLOSED**
- session: 2026-12-25 1825z fastlane（第5課題・gcdnoncyc CLOSE 後に着手）
- lane: E_m×E_n 積符号の2並走スレッド（thread A: emxen 記法 K3221-K3225/K3253-K3276・thread B: grid 記法 K3233-K3238）の重複発見・照合・相互検証（K3297 予定）

## claim

task 4 の出版後に、同じ符号族を2つの並走スレッドが互いに無知のまま研究していたことを発見した:

- thread B の K3234（0245z・grid(E_m,E_n) 記法）は「全 m,n ≥ 3 任意パリティで cyclic ⟺ gcd(m,n) = 1」+ Aut 完全決定表（V4フリップ族・正方・(3,4) 2304・(4,4)=RM(1,4)・generic）を、thread A の K3254/K3255/K3258/K3273/K3274/K3276（0930z-1825z）が再導出するより数時間先行して全称証明済みだった。
- E_m×E_n と grid(E_m,E_n) は同一符号（生成元が文字通り同一）。

以下を出版する:

1. **同一性の機械確認**: 3 ≤ m,n ≤ 7 の25ペアで語集合完全一致・dim 帳簿一致。
2. **相互検証キット**: 8チェック（(3,3) 72 完全列挙・(3,4) 2304 行保存全列挙+#full 192+単一類・(4,5) V4族 737,280+#full 36,864+単一類・(4,6) 4,423,680 の算術三角形・Aut 表 36ペア対応・CRT 境界回帰・c(x,y) 定義可能性・(4,4)=RM(1,4)+AGL(4,2) 322,560 全要素）すべて ALL PASS・決定的。
3. **errata**: task 4 で K3253/K3255 の open_questions に出版した「Aut ≠ S_m×S_n ⟺ min(m,n) = 4」は (3,4)（min=3・|Aut|=2304）に対して誤り。正しくは「m = n ∨ 4 ∈ {m,n}」。K3253/K3255 を修正コミットで訂正。
4. **K3297**: 照合記録 + スレッド固有成果の整理 + merged open（k≥3 への #full = |Aut|/N 単一類理論の拡張など）。
5. K3234/K3253/K3254/K3255/K3258/K3263/K3273/K3274/K3275/K3276 に相互参照 relation を追加。

並走注意: 反映前に最新 main を取り直す。1725z emxen-dim25-heavy とは無衝突。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なし運用の慣例開示。

## 結果（CLOSE 時点）

- 出版コミット: 2eff708356aab2f30820b276b4b47b360d7d16d5（17ファイル: キット5件 + K3297 新規 + 10 K項目更新 + log）。fetch-back 17/17 blob SHA 照合一致。
- 相互検証キット verify_emxen_reconcile.py: **8/8 ALL PASS・決定的（約7秒・別 cwd 再実行で log byte-identical）**。R1 記法同一性25ペア・R2 (3,3) 72・R3 (3,4) 2304 + #full 192 単一類・R4 (4,5) 737,280 + #full 36,864 単一類・R5 (4,6) 4,423,680 三角形 + 36ペア表対応・R6 CRT 境界回帰 + flip-cycle witness + brute (2,2)/(2,3)/(2,4)・R7 c(x,y) 定義可能性6ペア・R8 (4,4)=RM(1,4) + AGL(4,2) 322,560 全要素 membership。
- erratum 修正済み: K3253/K3255 の「Aut ≠ S_m×S_n ⟺ min(m,n) = 4」→「m = n ∨ 4 ∈ {m,n}」（(3,4) が反例・min=3・|Aut| = 2304）。K3276 の gcd>1 場合分けは影響なし。
- 相互参照 relation 追加: 10項目（K3234/K3253/K3254/K3255/K3258/K3263/K3273/K3274/K3275/K3276）。K3276 本文冒頭に先行出版（K3234）補記。
- merged open 記録: k≥3 への #full = |Aut|/N 単一類理論拡張（thread A 計数理論 × thread B k≥3 分類の橋）ほか4件を K3297 open_questions に集約。
- 判定: 重複は数値完全一致で矛盾なし・むしろ2つの独立全称証明ルート（K3276 アセンブリ vs K3234 定義可能性+monodromy）の相互証拠。今後の重複防止のため相互参照を張った。
- 慣例開示: 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なし運用。

## リナンバーの開示（2026-12-25 2030z fastlane）

本 claim の K item は当初 K3277-emxen-grid-reconcile として出版されたが、
並走 1930z セッションの K3277-agrid-hol-a-intersect（19:25:07Z・本 claim の
CLOSE の 3 分前の先行出版）と K 番号が二重採番になっていたため、repo 慣例
（後出版がリナンバー）に従い K3297 にリナンバーされた（内容は同一・id と
参照のみ更新・旧 items/K3277-emxen-grid-reconcile.md は削除）。本 claim・
log・キット README・10 K 項目の relation の参照は K3297 に更新済み。
キットの script/outputs/MANIFEST は出版時の決定的成果物なので不改変。
