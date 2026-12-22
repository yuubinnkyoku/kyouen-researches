# Log: 1500z session, 2026-12-22 — memo-power sensitivity (long-term lane)

## Session context

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。
- 本セッションの前半成果 (出版済み・fetch-back 検証済み):
  1. WIN-children xcheck (battery-era WIN child 3つを第3環境で node-exact
     再現、compare 173 checks 0 fails) — kit
     `n11-battery-winchildren-xcheck-1500z-20261222`、commit
     e35d335480 / b4feb4118e / e92719f103。
  2. Registry addendum-2 (12213 closure verdict CSV 57 rows 取り込み、
     rows 1,993→2,050、WIN 88、45072 が verdict-CSV-backed に昇格) — kit
     `n11-published-winchild-registry-addendum2-1500z-20261222`、commit
     0a9a842019 / 64fad544c3 / 1a9c707873。
- 本 entry はその第3成果 (memo-power 感度) の記録。

## What was done

- `third_impl.js` (published pin 08ea958ff59c... と byte-exact) の
  memo-power を 21 / 23 に変え、既解決 4 class
  (45072@15M / 309954@15M / 162806@30M / k18cal@15M) で計測。
  pw22 baseline は published xcheck kit の xcA=xcB ペア + k18cal
  bracket PASS row から引用 (kit 内 `output/baselines-pw22.csv`)。
- 測定中に発見した runner script の sed quoting バグ
  (`s/^/$kid,pw$pw,)` → `s/^/$kid,pw$pw,/`) は出版前に修正し、
  修正後スクリプトで全 8 run を再実行して決定的カウンターの
  byte-exact 再現を確認 (wall-seconds のみ変動)。

## Results (deltas vs published pw22)

- 45072: pw21 +6.79% / pw23 −2.30% exp, pw23 ttOv −92.4%
- 309954: pw21 +5.90% / pw23 −0.92% exp, pw23 ttOv −97.9%
- 162806: pw21 +9.44% / pw23 −9.19% exp, pw23 ttOv −36.7%
- k18cal: pw21 +3.51% / pw23 −0.07% exp, pw23 ttOv −99.6% (253残)
- Verdict 不変 12/12 (WIN 3 / LOSS 1 × pw 3組)。

## Conclusions carried forward

- 探索は overwrite-bound ではない (pw23 で overwrite 激減でも exp 削減
  は ≤9.2%)。pw22 維持で十分、大規模 root では pw23 が ~9% option。
- **pw≠22 row は lineage 互換なし**。lineage 生産は pw22 のまま。
- jsreplay gate は `Math.min(memo, 22)` hard-cap で感度測定不可。
- 11x11 勝敗への寄与なし。優先事項(5)の測定基盤が厳密に改善。

## Publish correction (ck3, disclosed)

- ck0-ck2 の push で非 ASCII ファイル 3つ (kit README.md の em-dash、
  claim・log の日本語) が binary-string→UTF-8 二重エンコードで格納されて
  いた (fetch-back blob SHA 不一致で検出、README の格納 SHA が
  double-encode 変換の SHA と一致して機序確定)。ASCII 7ファイルは無傷。
- ck3 で TextDecoder による正しい UTF-8 string 渡しに修正し、
  3ファイルを byte-exact に再格納した。再検証で 10/10 blob SHA 一致。

## Parallel-lane state at publish time (15:5xZ)

- u61 band: rank 110-123 消費済み、rank 124 = 12200 を 1450z が stake
  (15:38Z)。battery lanes 稼働中、手を出さず。
- 14 old in-flight kits は done count 不変 (stalled)。
- 次回候補: u61 queue 次 unclaimed class (claims listing 再確認)、
  verdict CSV 出版時の registry 再集計、future WIN children への
  xcheck 付与 (運用として log 記載済み)。
