# claim 2026-12-25 1535z: emxen-cycobs-heavy

- **status: CLOSED**
- session: 2026-12-25 1535z fastlane
- kit: research/experiments/emxen-cycobs-heavy-1535z-20261225/
- K item: K3268-emxen-cycobs-heavy（新規）・K3267-emxen-cycobs-d23d24（更新）・K3266-emxen-cycobs-d21d22（更新）

## claim

K3267 の open_questions「残る未掃引: dim 23 の (6,20)（176 候補）・
(12,14)（393 候補）の W 比較」を解決し、gcd>1 積符号の非 cyclic
掃引を **dim ≤ 24 で 51/51 ケース完結**させる定理パッケージ
emxen-cycobs-heavy を出版する。あわせて open「A2-LEM の一般化
（A_w 判定の多項式割り算版）は未開拓」を w = 3, 4 について解決する。

主要な結果:

1. **SWEEP-D23-HEAVY（computed・有限完全）**: dim 23 の重い 2 ケース
   （(6,20)・(12,14)）の**全 569 候補（制限なし）**の重量分布
   （全語 2^23 語/候補・packed bulk-popcount 路）が W_C と
   すべて不一致（matches = 0）→ **2 ケースとも非 cyclic**。
   - W_C は閉形式 × mask 語列挙 × packed-basis 列挙の三重一致
     （(6,20): min 12・A_12 = 190・(12,14): min 24・A_24 = 91）。
   - 候補数 176/393 は指数列挙 × 母関数の二重一致
     （K3267 HEAVY-DEFER アンカーと一致）。
   - 全候補 A_2 = 0 を A2-LEM 約数ルートと x^i 相異性ルートの
     両路で確認（K3267 アンカーと一致）。
2. **A34-LEM（全称・初等・証明つき）**: A2-LEM の w = 3, 4 一般化。
   A_2(⟨g⟩) = 0（⟺ p_i = x^i mod g が相異なる）なら
   A_3 = #{(i<j): p_i+p_j ∈ {p_k}}/3・
   A_4 = (Σ_s C(P(s),2))/3 が O(N^2) ハッシュで出る。
   N ∈ {10..36} の A_2 = 0 の全 578 符号で全語列挙と完全一致
   （A_2 > 0 の 95 符号は仮定外として正しく除外）。
3. **二重実装一致**: packed bulk-popcount 路と O(1) メモリ Gray-code
   参照路（独立実装）が代表 4 候補で全分布一致・全 569 候補で
   A_3/A_4 がハッシュ路と一致。
4. **COVERAGE-COMPLETE**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 24 は
   ちょうど 51 ケースで 51 全て掃引済み（36+7+6+2）。
   **境界の有限陈述が確定: gcd > 1 ∧ dim ≤ 24 ∧ m,n ≥ 3 ⟹ 非 cyclic**
   （⟸ は K3225 全称定理）。
5. **構造観察**: 全 569 候補で A_2 = A_3 = A_4 = 0（低重量不変量に
   よる削減は 1 つも働かない・重いケースの正体）・
   deep mimics（(6,20) で A_12 = 190 まで一致する 4 本・
   first_diff 32・(12,14) で A_24 = 91 まで一致する 3 本）・
   候補 hex 表（176+393 本）を初記録。

検証: 単一ファイル検証器 scripts/emxen_cycobs_heavy_verify.py
（stdlib のみ・決定的・約 10-11 分・別 cwd 再実行で log
byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）が
**6 checks ALL PASS**: fac_verify・wc_triple・a34lem_small・
sweep_heavy・coverage_complete・(meta.all_pass)。

## 反映

- kit 4 ファイル（README・scripts/emxen_cycobs_heavy_verify.py・
  outputs/emxen_cycobs_heavy_verify.json・
  outputs/emxen_cycobs_heavy_verify.log）。
- K3268 item（新規）: SWEEP-D23-HEAVY・A34-LEM・二重実装一致・
  COVERAGE-COMPLETE・構造観察。
- K3267 item（更新）: open_questions を解決扱いに更新・
  K3268 への related 追加。
- K3266 item（更新）: open_questions を解決扱いに更新・
  K3268 への related 追加。
- log: research/log/log-2026-12-25-emxen-cycobs-heavy-1535z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明のまま**
  （51/51 ケースは計算証拠・K3268 open_questions に記録）。
- K3268 は出版前に search_commits で空き確認（total_count = 0）・
  出版直前に list_commits で直近 K32xx 系コミットの再確認。
