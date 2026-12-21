# 2026-12-14 n11 cohort C v2 manifest 監査 — addendum 17 セッションログ (0800z)

## 実行概要

- 前回（addendum 16, 0700z）の done 187 から再開。idx 226 の未確認バッチ結果の確認から始め、supervisor2 + runner7 で軽量スコープを順次クローズ。
- 本セッションで idx 220-266, 268 の 48 スコープをクローズ（idx 220-225 は前回セッションの未出版クローズを含む出版）。done 235 / light 275（heavy 34）。
- 出版: `research/experiments/n11-manifest-repo-audit-cohortc-restart-addendum17-0800z-20261214/`（README + MANIFEST + scripts 2 + output 3、fetch-back 6/6 sha256 一致）+ 修復コミット d78cb9f0。

## FINDING（新規 4 件）

1. **FINDING C13**（idx 247, g-reconfiguration-census-20261209）: README.md と scripts/g10.js が manifest 出版コミット fba93b70d8（23:42Z）の 15 分後のコミット 08ffaef14f（23:57Z）で改変されたのに manifest が再生成されていない。出版時リビジョンでは plus-newline で pin 一致を実証。owner action: manifest 再生成または repin（現行実効 pin を addendum 17 README に記録）。
2. **FINDING C14**（idx 253, hesse-embedding-q-mod3-theorem-20261128、良性）: manifest のルート相対パスに対し実体は scripts/（6）と out/（3）に配置。全 9 ファイル再配置先で byte-exact pin 一致。runner7 の再配置候補に out/ を追加する構造改善を実施（出版済み）。
3. **FINDING C15**（idx 255, k1922-box-2-2-9-20261209）: scripts/verify_grundy_mask_py.py の manifest pin が実内容 hash と 1 桁のみ相違（…e66**4**fb vs …e66**2**fb）。雪崩効果により内容変化でないことを根拠に pin 転写 typo と確定。owner action: repin 先 hash を記録。
4. **FINDING C16**（idx 255, 同キット）: 4 つの output log（quad_classify_22m, sbound_22m, verify_cross3_237_335_2210, verify_tau_2_2_10）が repo 内容と全改行変換で不一致。log は 05:25Z が最終 push、MANIFEST は 07:14Z まで 5 回再生成 → 最終再生成は未 push ローカル内容から計算と判定。owner action: repin または pin 対応版の push。

## 修復

- **FINDING C8級 #6**（idx 247, g9bridge.js）: 出版時末尾改行輸送損失。修復コミット d78cb9f0058bd808ac15161f23700c0f5e2544d6（末尾改行復元、pre-push hash gate + fetch-back 検証済み）。

## 構造改善・運用

- idx 267（planar-k2d-8x9-exact-20261207）は 767 行 manifest と判明 → heavy 再分類（heavy 34 に）。部分状態 25/767 行は冪等再開可能。
- idx 269（planar-k2d-a9-column、70 行）は 1/70 行で進行中。次回 supervisor2 id=0269 から再開。
- JSONL 出版物は jq -c で 1 record 1 行に正規化（pretty-printed JSON が混入する事故を未然に防止、本セッション中に発見・修正）。
- read_file の 64KB 黙切断対策として 6 行チャンクページングで 65KB 級 JSONL を無損失読み出し（sha256 gate で確認）。

## エピステミック状態（不変）

- **11×11 空盤は UNKNOWN のまま**。本監査は kit 輸送整合の検証であり探索の再実行ではない。
- verdicts 不消費・WIN/LOSS 裁定は chain-owner 専限・nodes は df-pn ledger counts。
- check.py / build.py 未実行（repo checkout なし・慣例開示）。
- 所有者の PC は到達不可（scheduled task 実行）。

## 次回への引き継ぎ

1. idx 269 から supervisor2 + runner7 で継続（残り light 40）。
2. owner actions 累積: C12 repin、C9級#13 repin、C13（g-reconfig README/g10.js manifest 再生成）、C15 repin、C16 repin、ほか addendum 16 記載分。
3. heavy 34（idx 267 含む）は light 完走後。
