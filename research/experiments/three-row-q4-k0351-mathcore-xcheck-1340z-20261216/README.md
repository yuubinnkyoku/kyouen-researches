# K0351数学的核心監査キットの第三者 xcheck + 2つの follow-up（1340z, 2026-12-16）

対象: `research/experiments/three-row-q4-k0351-mathcore-audit-20261216/`
（出版コミット 061115cc、1030z fast lane、K2512）。
本キットは別セッションの実行コンテナから GitHub 現 main のフェッチ資材に対して
行った第三者検証（xcheck）と、その過程で得た2つの follow-up 結果の出版である。

**新しい測定 claim はない**（xcheck は既出版アーティファクトの検証であり
閾値・ verdicts に触れない。m48plus/m49plus・gateesc xcheck 各キットと同じ
位置づけ）。**標準11×11空盤は UNKNOWN のまま。verdicts は不消費。**

## 1. X0: フェッチ整合 — PASS

- 出版キット全構成ファイルを GitHub からフェッチし、`output/sha256_manifest.txt`
  13/13 一致、witness 21件の git blob SHA 21/21 一致（期待値は input-pins.md から
  プログラム抽出）、witnesses.txt coord 21/21 一致、正本 pin 3/3 一致。
- 詳細と検証者の転写事故1件（wit_3x17_4・誤検出は検証者側の heredoc 手写し起因・
  出版キットは無傷）の開示は `evidence/pin_verification.md`。

## 2. X1: 全モード3回再実行 — PASS（107/0）

7モード（selftest・witnesses・completion 9 15・sweep 4 8・sweep 9 31・cross 9 23 300・
py witness）を独立コンテナで3回実行し、出版出力と byte-identical
（sweep 系は `,"ms":<n>` フィールド除外・出版決定論記録の規約どおり。
sweep_9_31 の除外本文 md5 は決定論記録値 `df1326f295e0f4e72d52ac42cfa81d37` を
そのまま再生）。

`output/xcheck_report.json`: **verdict=XCHECKOK, pass=107, bad=0**
（X0 manifest 13 + X1 モード別3回比較 21 + 決定論 md5 15 + 3回相互一致 7 +
決定論記録再生 1 + X2 正典比較 50 + witness サマリ 2 の計107チェック）。

## 3. X2: 正典との意味論照合 — PASS

出版正本 `q34_exact_threshold.json`（git blob `9cf5e1c4…`）の m=24..31 について
- three_sets == C(m,3) 8/8、cover_exists == [0,0] 8/8
- candidates[0] == キット L=0 pass2（8/8 桁一致）
- candidates[1] × 2 == キット L=1 pass2（8/8）
- candidates[1] == quotient 軌道数 below（8/8・下記 follow-up）
- quotient の pointwise 不変性・半減性（8/8）

## 4. 変異試験 — 6/6 検知（MUTOK）

出版成果物のスクラッチコピーに6種の腐敗を入れ、xcheck 層がすべて検出することを
確認（`output/mutation_results.json`）:

| # | 変異 | 検出層 |
|---|---|---|
| M1 | sweep pass2 桁ずらし | rerun-vs-published byte 比較 |
| M2 | completion extended 計数ずらし | 同上 |
| M3 | witness safe フラグ反転 | 同上 |
| M4 | engine det 符号反転 | selftest FAIL・rc=1・出版不一致 |
| M5 | manifest ハッシュ桁ずらし | sha256 実測比較 |
| M6 | 正典 candidates[1] +1 | cand1×2==kit / ==orbits の合同性 |

## 5. Follow-up 1: L=1 候補計数の2倍関係の機構解決

K2512 が観測として残した「出版 candidates[1] はキット L=1 pass2 の正確に
1/2」の原因が確定した。3つの独立した支柱:

1. **自由対合の紙証明**: L=1（中央行欠損）の survivor 集合に
   (B,C)↔(C,B)（鏡映 y→2−y）が作用する。不動点は B==C（両外側行に同一
   3-subset）だが、そのとき pairsum 集合が一致し cross-safety で排除される
   （同一 x 座標対からなる矩形は禁止共円4点）。よって対合は survivor 集合上
   **自由**であり、順序対数 = 2×軌道数。
2. **機械検証**（`scripts/k0351_quotient_check.js`・`output/quotient_24_31.jsonl`）:
   m=24..31 全8幅で pointwise 不変性（survivor bitset の (bi,ci)↔(ci,bi)
   闭合）nonInvariant=0、below==above、pass2==2×below 8/8。
   **below（軌道数）== 出版 candidates[1] が8/8 完全一致**
   （m=24: 1,321,971 = 出版 candidates[1]）。bi==ci の棄却対数は
   C(m,3) と一致（m=24: 2,024）し、不動点が全滅していることも確認。
   3回実行で ms 除外本文 byte-identical（`output/quotient_determinism.md5s`）。
3. **原典 cpp の確認**: xcheck 完了後に `q34_support_exclusion.cpp`
   （sha256 `6960331d…ecb89e4a`）の該当行を読み、`if(found[k]||(k&&j<i))continue;`
   を確認。k=1（中央行）のみ `j<i` の順序対カット＝軌道代表の列挙そのもの。
   K2512 の推定が確定に昇格。

なお quotient ツールは出版キットのスクラッチコピーへ quotient モードを追加した
ものであり、pass2 計数自体はキット再実行の byte 一致と同じ系統
（軌道構造の検証が新しい層）。cpp の読解は xcheck 完了後の確認層であって、
X1/X2 の独立性には影響しない。

## 6. Follow-up 2: K1203 replay キット pin 誤記（erratum）

`three-row-q4-k0351-replay-20261121/input-pins.md` の全文 sha256 欄2件
（cpp・threshold JSON）が12-hex prefix のあと崩れていることを発見。
**出版正本アーティファクトは無傷**（指定 HEAD `e9e3bea5` と現 main の
threshold JSON が byte-identical であることを確認済み）。誤りは pin 表の転写のみ。
影響範囲の調査記録は `evidence/replay_pin_erratum.md`。K1203 への追記も出版。
repo 方針により歴史 experiment ディレクトリは書き換えない。

## 7. 限界

- quotient の自由性証明は paper proof + m=24..31 の機械確認であり、m≥32 は
  32bit マスク上限で未検証（出版 candidates[1] の m≥32 は K1203 の bit-exact
  再生が別系統で裏付ける。cpp の j<i カットは全 m で同一コードパス）。
- xcheck 検証者はキット出版セッションとは別コンテナだが、出版キットの
  スクリプトをそのまま実行している（スクリプト自体の独立検証は
  K2512 第4実装の意味論照合・K1203 の別実装再生・M4 変異の FAIL 検知が担う）。
- 実行環境: 1コア cgroup（実効CPU ~25% throttling）、Node v22.23.5・
  Python 3.12.14。repo checkout を持たず check.py/build.py は未実行
  （repo 慣例の開示）。出版は GitHub API による直接 main 反映。
- 計算結果を全称定理として読み替えない。M_{3,4}=24 は K0351 が proved 済みで
  本キットは閾値を更新しない。

## 8. 再現手順

スクリプト内の `base = /home/user/work/k0351x` は xcheck コンテナのワーク
レイアウトであり、再現時は対象キットをフェッチした任意のディレクトリへ
読み替えること（コマンド列・比較論理は不変）。

```bash
# 1) 対象キットと正典・witness 21件を main からフェッチし manifest 検証
# 2) X1: bash scripts/rerun_all.sh            # 7モード×3回
# 3) X1/X2: python3 scripts/xcheck_report.py  # xcheck_report.json (107 checks)
# 4) 変異: python3 scripts/mutation_tests.py  # mutation_results.json (6 mutations)
# 5) quotient: node scripts/k0351_quotient_check.js quotient 24 31
#    (ms 除外して3回比較 — output/quotient_determinism.md5s)
```

## 9. ファイル一覧

- `scripts/` — rerun_all.sh（3回ドライバ）・xcheck_report.py（107チェック
  生成器）・mutation_tests.py（6変異）・k0351_quotient_check.js（追試ツール・
  出版監査エンジンの quotient モード拡張）
- `input/witnesses.txt` — witnesses モード入力（出版キットと同一・sha256 検証済み）
- `output/` — xcheck_report.json（107チェック）・mutation_results.json（6変異）・
  rerun_all.log・run1/（第1回再実行の7モード生体）・run1_rerun_md5s.txt
  （run1..run3 全モード本文 md5・3回同一==出版 の証明書。run2/run3 の生体は
  この md5 証明書で代替・stderr は PID 入りの環境警告行のみで出版対象外）・
  quotient_24_31.jsonl・quotient_run{1,2,3}.jsonl・quotient_determinism.md5s
- `evidence/` — pin_verification.md（X0）・replay_pin_erratum.md（erratum）・
  witness_blob_shas.txt（実測 git blob SHA 21件）
