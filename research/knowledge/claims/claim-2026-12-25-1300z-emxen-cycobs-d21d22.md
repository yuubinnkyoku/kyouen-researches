# claim 2026-12-25 1300z: emxen-cycobs-d21d22

- **status: CLOSED**
- session: 2026-12-25 1300z fastlane（同一実行内第5キット）
- kit: research/experiments/emxen-cycobs-d21d22-1300z-20261225/
- K item: K3266-emxen-cycobs-d21d22（新規）・K3265-emxen-cycobs-ext（更新）

## claim

K3265 の open_questions「dim ≥ 21 のケース（(4,20)・(6,18)・(8,16)・
(10,14)・(12,12) など）」を解決し、gcd>1 積符号の非 cyclic 掃引を
**dim ≤ 22（43 ケース）に拡張**する定理パッケージ
emxen-cycobs-d21d22 を出版する。あわせて A_2 判定の全称補題を確立する。

主要な結果:

1. **A2-LEM（全称・初等・証明つき）**: g | x^N+1 なる cyclic 候補について
   **A_2(⟨g⟩) > 0 ⟺ ∃ e | N, 1 ≤ e < N: g | x^e+1**。
   証明は gcd 多項式の標準恒等式による（item・検証器 docstring に記載）。
   機械検証: 両方向の代表 (N,g) ペア 6 種で a2_positive 判定と
   全語列挙 A_2 の一致。
2. **SWEEP-D21-22（computed・有限完全）**: dim 21/22 の 7 ケース
   （(3,21)・(4,20)・(6,18)・(8,16)・(9,15)・(10,14)・(12,12)）の
   **全 264 候補（制限なし）**の重量分布（Gray-code 全語列挙・
   2^21〜2^22 語/候補）が W_C とすべて不一致 → **7 ケースすべて
   非 cyclic**。(3,21) は候補 168（最多・squarefree・N=63）。
   (8,16) は N=128 = 2^7 の repeat-root 候補 (x+1)^107 のみ。
3. **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・dim ≤ 22 は
   ちょうど 43 ケース（36 + 7）。
4. **境界の有限陈述（更新）**: gcd > 1 ∧ dim ≤ 22 で
   「cyclic ⟺ min(m,n) = 2」。
5. **FAC**: 40 N（K3265 の 35 + 新規 5: 63, 128, 135, 140, 144）の
   derive-from-scratch 因子分解。EDF の一般化（反復分割・Φ_63 の
   6 分割）。K3265 JSON の factors_hex 表と 35 N 全一致。
6. **K3265-CANDS（独立アンカー）**: K3265 の 36 ケースの候補数が
   本キットの FAC から 36/36 再現。

**訂正の記録（ネガティブ結果）**: 本キット作成中に
「(x+1) | g ⟹ ⟨g⟩ に重量 2 語あり（LEM-W2）」という候補削減補題を
一旦立て、(4,20) 等が「候補 0 で即決着」と見積もったが、多項式除算の
直接検査で**偽と判明**（g の (x+1) 以外の既約因子が x^i(x+1) を
割れない）。候補削減の主張は撤回し、全 264 候補の W 比較を実施した。
結論（7 ケース非 cyclic）は不変。正しい A_2 判定は A2-LEM。

検証: 単一ファイル検証器 scripts/emxen_cycobs_d21d22_verify.py
（stdlib のみ・決定的・約 3 分・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **5 checks ALL PASS**:
fac_verify・coverage_check・a2lem_check・sweep_d21_22・
k3265_cands_recheck。

## 反映

- kit 4 ファイル（README・scripts/emxen_cycobs_d21d22_verify.py・
  outputs/emxen_cycobs_d21d22_verify.json・
  outputs/emxen_cycobs_d21d22_verify.log）。
- K3266 item（新規）: A2-LEM・SWEEP-D21-22・COVERAGE・境界・
  LEM-W2 廃案の記録。
- K3265 item（更新）: open_questions を解決扱いに更新（dim ≤ 22
  掃引完了・残りは dim ≥ 23）・K3266 への related 追加・artifacts 更新。
- log: research/log/2026-12-25-emxen-cycobs-d21d22-1300z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明**のまま
  （43 ケースは計算証拠・K3266 open_questions に記録）。
- LEM-W2 は偽の補題として item・README・検証器 docstring に記録
  （再発見防止）。
- K番号 K3266 は出版直前に search_commits で空き確認。
  K3265 item は編集基底の remote SHA 48c1b6d1（当方の同日出版版）
  を再取得して編集（並走による同時更新なしを確認）。
- 本 claim は同一セッションの K3260 出版（2af143c3）・leak54 kit
  （c85ed666）・emxen-cycobs（400ebaad・再掃番 07260d60/b22880f5/
  00bd587a で K3263）・emxen-cycobs-ext（7819e773・CLOSE 8e9ac687 で
  K3265）に続く第5キット。

## CLOSE

- 出版コミット: 54b6d75f（fastlane 1300z: emxen-cycobs-d21d22 - 8
  ファイル: kit 4・K3266 item・K3265 item 更新・claim・log）。
- fetch-back 照合: **8/8 byte-exact**（get_file_contents の git blob
  SHA-1 が push 前ローカル計算値と全一致: README 0cb21e2c・
  verify.py 9447b6c0・verify.json 501b4ef5・verify.log a445ec3b・
  K3266 0883ed39・K3265 6e7186ae・claim 84bc8ae3・log 9f464ec4）。
- 本 CLOSE コミット後に claim のみ再度 fetch-back 照合（blob SHA 一致を
  記録）。
- 検証: ALL PASS・5 checks・決定的（別 cwd 再実行で log
  byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）・
  stdlib のみ・約 3 分。
- K番号 K3266 は出版前に search_commits で空き確認。
