# w87: k=8/k=9 subset-orbit counts of PGL(2,q) via Burnside / twisted Burnside (no stabilizer classification) + the general full-split criterion

実行: 2026-12-03（高速レーン w87）。着手時 HEAD `6040be4c`。

## 成果

1. **定理 A（全称・証明済み）**: k=8/k=9 の N_k^PGL・N_k^PSL・G_split の
   Burnside / twisted-Burnside 単一和閉形式。安定化群分類不要
   （K1557 の k=6 13 型目録・K1554 の k=7 型別解析と違い、
   PGL(2,q) 類解析 + Fix_k 分割表だけで計数が閉じる）。
   分割表・類サイズ・PSL 所属条件は proof.md §0–§1。
2. **補題 E（全称・証明済み）**: 偶数 k ≥ 4・奇素数冪 q・q+1 ≥ k では
   完全分裂（G_split = N^PGL）は起きない。
   split/ns 両対合の Fix_k > 0 と、ちょうど一方が PSL 外
   （4\|q−1 xor 4\|q+1）による。
3. **定理 B（全称・証明済み・主結果）**: 奇数 k ≥ 3・奇素数冪 q ≥ k では
   **完全分裂 ⟺ 2^{v₂(k−1)+1} \| q−1**。
   k=5（8\|q−1・K1556 定理W(a)）・k=7（4\|q−1・K1555）・k=9（16\|q−1）
   を一つの式に統一し、k=3（4\|q−1）・k=11（4\|q−1）・k=13（8\|q−1）を
   新規予言・検証。証明は twisted Burnside（Σ_off Fix = 0 ⟺ 完全分裂）
   + 「条件を破るのは split 偶数 d \| k−1 のみ」という類解析。
4. **§4 構造（構造導出 + 機械抽出）**: 素数上の準多項式。
   上位係数の類間普遍性: N_8^PGL は x⁵..x²（類依存は x¹ から）、
   N_9^PGL は x⁶..x²（d=3 split/ns の補完性で x² まで共通）、
   G_split(8) は対合の twisted 寄与が x³ でキャンセルし x² から、
   G_split(9) は ns 対合不在のため x³ から。
   周期: 構造的には 168/336（k=8）・504/1008（k=9）、
   機械検出値 840/1680・2520/5040 は除外類 {5},{7} の store 欠落の
   反映（5 倍）。k=8: 384/386 類・k=9: 1152/1154 類の
   degree-(k−3) 有理数フィットはホールドアウト全点 0 不一致。

## 検証 5 系統（すべて ALL OK）

| 系統 | 範囲 | 検査 | 結果 |
|---|---|---|---|
| sweep | 全素数冪 q ≤ 10⁶ × k∈{8,9} | 157,468 | 0 失敗・631ms |
| direct | 42 素数冪 q ≤ 125（全要素掃引・類解析非依存） | 84 | 全一致 |
| census | 24 体（k=8: q≤31、k=9: q≤29）全 subset BFS | 24 | 全一致（q=32 k=8 は 32bit 限界で SKIPPED・direct で代替） |
| fits | 素数 5 ≤ q ≤ 10⁶ 類別フィット | 1536 類 | 0 不一致 |
| gsweep | 全素数冪 q ≤ 10⁶ × k∈{3..13}（補題E・定理B） | 866,074 | 0 失敗・2,321ms |

## ファイル

- `proof.md` — §0 類解析・§1 定理 A・§2 補題 E・§3 定理 B・§4 準多項式・§5 検証・§6 数値・§7 限界。
- `w87.js` — k=8/9 検証器（sweep/direct/census/fits/values モード。
  出版コード = 実行コード。GF(p^f) は log/exp 表 + 自己検証、
  既約多項式は monic 明記、census は combinadic + 32bit ガード）。
- `w87g.js` — 一般 k（3..13）検証器（gsweep/gvalues モード）。
- `outputs/w87_sweep.txt` — 系統 1 ログ。
- `outputs/w87_direct.txt` — 系統 2 ログ（42 体の全要素掃引）。
- `outputs/w87_census.txt` — 系統 3 ログ（24 体 + q=32 SKIPPED 行）。
- `outputs/w87_fits.txt` — 系統 4 ログ（周期・普遍性・サンプル多項式）。
- `outputs/w87_gsweep.txt` — 系統 5 ログ（一般定理の全数検証）。
- `outputs/w87_gvalues.txt` — 一般 k の代表値（完全分裂の実例）。

## 実装メモ（lesson）

- GF(p^f) の既約多項式は monic 形式で明記すること。
  今回 x²+2（GF(25)）が −2 ≡ 3 が平方のとき既約でないバグを踏んだ
  （正しく x²+3）。GF(121) も x²+2 → x²+1 に修正。log/exp 表の
  自己検証（log[x] ≥ 0・mul·inv = 1）で即検出できた。
- census の生成系で x ↦ 1/x を P[x] = x と書く初歩ミス（inv 忘れ）で
  軌道が 1 個に崩壊。fail-fast（len > n で throw）と GF 自己検証で
  早期検出。
- n = q+1 > 32 は JS の 1 << 32 === 1 で壊れる。SKIPPED ガード必須。
- 有理数フィットの Gaussian 消去は係数の桁爆発で遅い。Lagrange 補間に
  替えると 100 倍速。
- k=2 は d ≤ k 打ち切りが成立しない特異ケース（任意の位数の split 元が
  2 不動点対を固定）。一般 k の掃引では k ≥ 3 に制限し、k=2 は
  2 重可迁性から自明（N_2 = 1・G_split = 0）。

## 限界・開示

- 主張の根拠は proof.md の全称証明。機械検証は実装検証。
- §4 の周期の最小性の厳密証明は今後課題（w85 定理Q ルート）。
- census は n ≤ 32。check.py/build.py 未実行（慣例的開示）。
  generated README は K1559 再採番・K1560 で stale（再生成は owner 待ち）。
- 11×11 は全時点 UNKNOWN・verdict 不消費。本実験は 11×11 に直接効く
  構造補題なし。

## 次候補

- k=4 の同構造分析（w85 次候補。偶数なので補題 E で完全分裂なし確定済み、
  残るは N_4 の閉形式と準多項式の類間比較）。
- 系 D（K1559）の c12 の 4 値の初等導出（w86 次候補）。
- k=10/11/12/13 の閉形式表の整備（定理 B で規準は既に一般化済み、
  分割表とフィットの出版だけなら軽い）。
- 定理 Q 方式の類間多項式比較による周期の最小性の厳密証明。
- k=2 の正しい閉形式（d ≤ k 打ち切りの修正: split 全類が +1）。
