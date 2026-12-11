# 2026-12-11 w6k principal-period 歩行閉鎖（K2149 Amendment 3）— 予測 (c) の数値事前登録

Lane: 11x11 long-term lane（22:33Z 開始のセッションの続き）。Experiment dir:
`research/experiments/e15-principal-orbit-20261211/`（Amendment 3）。

## 何をしたか

1. **w6k principal-period 歩行の閉鎖**（K2149 Amendment 3）: Amendment 2 で
   22:39:27Z に起動した `w6k_principal_period.js`（ckpt 500M ごと・auto-resume・
   branch neg(17305348,12046613)・D 29 桁）が単一プロセス・リセットなしで
   23:25Z に閉鎖（elapsed 2784s）。
   **RESULT: period = 18,277,453,592・events=1・evPos=[[0,1]]。**
   (s,1) は軌道内で唯一の |Q|=1 状態（w6g/w6h/w6j と同型）。
2. **予測 (c) の数値事前登録**: 予測 (c)「w6k の最初の eventful cycle の
   λ = principal period」の数値が 18,277,453,592 に pinned。本数値は判定歩行
   （w6k run1l・21:49Z レーン所有・未触・着地前）にアクセスせず独立計算。
   run1l の census が最初の eventful cycle を着地させたとき λ がこの数値と
   一致すれば (c) 検証。**着地まで (c) は予測のまま**。
3. **独立検証の起動（古典的連分数・別実装）**: `scripts/classical_cf_period.js` は
   古典 m/d/a 連分数漸化式で、終了条件が状態回帰 ((m,d)=(a₀,1)) でなく
   部分商 a_n = 2a₀。同値性は 0 < m_n ≤ a₀・d_n ≥ 1 より
   a_n = 2a₀ ⟺ (m_n,d_n)=(a₀,1) として証明、21 個の小 D（2026, 5035, 12345,
   104729, 61, 110, 421, 157, 2027, 9949, 2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 99）
   で両実装の周期が完全一致（`output/classical-cf-validation.log`・
   VALIDATION ALL-OK・exit 0）。w6k 再歩行を 23:27:58Z に起動
   （ckpt 500M ごと・multi-session・resume protocol は共有ツリー
   work/w6k-principal-period/verify-classical/RESUME-NOTE.md）。
   23:36Z のコンテナリセットで一度死亡したが ckpt n=0 で損失なし、
   23:39:34Z に再起動済み。閉鎖時に結果を記録する（期待値: 同一の
   18,277,453,592）。
4. **整合性**: 結果表の当初推定 ~18.3G と測定値 18.28G は整合。最初の 30M
   ステップの整除性・正値不変量は起動時に独立実装で検証済み（bad=0）。

## 判定とエピステミック状態

- w6k は principal period の数値確定まで。eventful cycle との一致（予測 (c)）は
  判定歩行の着地待ちで**未検証**。「各 family の唯一の eventful cycle =
  principal orbit」は一般命題として依然 **予測**。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限。本成果は判定歩行の census 構造理解であり、勝敗の前進ではない。
- repo の check.py/build.py は checkout なしで未実行（慣例開示）。

## Provenance

- 22:39:27Z w6k 歩行起動（Amendment 2 と同時・黒板 claim 済み）→ 23:25Z 閉鎖 →
  23:27Z 黒板に着地記録（数値・タイムスタンプ・run1l 未触を明記）→
  23:27:58Z 古典 CF 独立検証起動 → staging → 出版。
- push 直前に最新 main を再取得し、HEAD・パスの空き・K2149 main 版の
  Amendment 3 なしを確認してから単一コミットで push する（Amendment 2 と
  同一プロトコル）。
- `output/principal-w6k.log` は `principal_orbit.js` の出力形式に組み立てた
  確定値行、生ログは `output/principal-w6k-raw.log`、機械可読は
  `output/w6k-principal-period-result.json`。

## Reproduce

```sh
node scripts/w6k_principal_period.js   # RESULT w6k-principal-period: period=18277453592 events=1 evPos=[[0,1]]
```
