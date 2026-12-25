# claim 2026-12-25 1300z: emxen-cycobs-ext

- **status: CLOSED**
- session: 2026-12-25 1300z fastlane（同一実行内第4キット）
- kit: research/experiments/emxen-cycobs-ext-1300z-20261225/
- K item: K3265-emxen-cycobs-ext（新規）・K3263-emxen-cycobs（更新）

## claim

K3263 の open_questions「未掃引ケース (3,15)（Φ_45 の EDF が必要）・
(5,15)（Φ_75 同様）・m,n ≥ 11 の大規模ケース」を解決し、
CYC-OBS/DIM-OBS による非 cyclic 掃引を **dim ≤ 20 の全ケースで
完全化**する定理パッケージ emxen-cycobs-ext を出版する。

主要な結果:

1. **FAC-EXT（computed・機械検証）**: x^N+1 の既約因子分解を
   35 個の N で scratch から導出（cyclotomic 剰余除法 + trace EDF
   による Φ_7・Φ_15・Φ_45・Φ_49・Φ_75 の決定的 2 分割）。
   各 N で全因子の既約性・積 = x^N+1 を機械検証し、**K3263 の
   ハードコード表（16 N）と完全一致**を確認（独立クロスチェック）。
2. **COVERAGE（有限全称・機械検証）**: 3 ≤ m ≤ n・gcd > 1・
   dim ≤ 20 のケースはちょうど 36 個（15 + 21）。検証器が完全性を
   列挙で機械検証。この検査は実効性を実証済み（作成中に (5,5)・
   (7,7) の取りこぼしを実際に検出・修正）。
3. **SWEEP-36（computed・有限完全）**: 全 36 ケース**非 cyclic**:
   - DIM-OBS 9（新規 5: (5,5)・(7,7)・(5,15)・(7,14)・**(11,11)**
     （N=121・Φ_121 は 110 次既約・「m,n ≥ 11」最小例が候補 0 で
     即決・K3263 open の名指しケースを解決））
   - CYC-OBS 27（新規 16: (3,15) 候補 9・(10,12) 候補 109 最大ほか。
     全候補と W_C 不一致）
   - 各ケースで W_C の語列挙 × 閉形式の二重計算一致・候補数の
     指数列挙 × 母関数係数の二重計算一致・全候補の g | x^N+1・
     2^k 語健全性・生成多項式相異。
   - K3263 の 15 ケースは本検証器で独立再検証（アンカー完全一致）。
4. **M2-WREATH（computed・再検証）**: E_2×E_n（n 偶 2..20）の
   wreath σ が full 2n-cycle・Aut 内・relabel 像が K3225 予測
   g = (x+1)(x^n+1) の cyclic 符号と集合一致、かつ CYC-OBS の
   W 一致候補がちょうど 1 個でそれが予測 g。**K3225 全称定理の
   独立再検証**（機械検証範囲 n ≤ 7 → n ≤ 20。新定理ではない）。
5. **境界の確定した有限陈述**: gcd > 1 ∧ dim ≤ 20 で
   「cyclic ⟺ min(m,n) = 2」（⟸ K3225 全称定理・⟹ 本掃引 36 ケース）。

検証: 単一ファイル検証器 scripts/emxen_cycobs_ext_verify.py
（stdlib のみ・決定的・約 65 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **4 checks ALL PASS**:
fac_verify・coverage_check・sweep_36・m2_wreath_recheck。

## 反映

- kit 4 ファイル（README・scripts/emxen_cycobs_ext_verify.py・
  outputs/emxen_cycobs_ext_verify.json・
  outputs/emxen_cycobs_ext_verify.log）。
- K3265 item（新規）: FAC-EXT・COVERAGE・SWEEP-36・M2-WREATH・
  境界陈述。
- K3263 item（更新）: open_questions を解決扱いに更新（dim ≤ 20
  掃引完了・残りは dim ≥ 21）・K3265 への related 追加・artifacts 更新。
- log: research/log/2026-12-25-emxen-cycobs-ext-1300z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明**のまま
  （36 ケースは計算証拠・K3265 open_questions に記録・過大主張しない）。
- m=2 側の cyclic 性は K3225 の既存全称定理であり、本キットの
  M2-WREATH は独立再検証であって新定理ではない。
- K番号: K3264 は並走 1315z（evhol）が取得済み（出版前に
  search_commits で確認）だったため K3265 を使用（空きは
  search_commits で確認済み）。
- 本セッションの実行環境リセット (503) により作業ディレクトリが
  一度喪失したが、影響はローカル探索スクリプトのみで、再掃番済みの
  K3263 出版物はすべて main 上で無事（SHA 照合済み）。検証器は
  書き直して再実行し、結果は文脈内記録と一致することを確認
  （候補数・matches=0・ALL PASS）。
- 本 claim は同一セッションの K3260 出版（2af143c3）・leak54 kit
  （c85ed666）・emxen-cycobs（400ebaad・再掃番 07260d60/b22880f5/
  00bd587a で K3263）に続く第4キット。

## CLOSE

- 出版コミット: 7819e773（fastlane 1300z: emxen-cycobs-ext - dim<=20 complete
  non-cyclic sweep of gcd>1 product codes - 8 ファイル: kit 4・K3265 item・
  K3263 item 更新・claim・log）。
- fetch-back 照合: **8/8 byte-exact**（get_file_contents の git blob SHA-1
  が push 前ローカル計算値と全一致: README eb23342e・verify.py a9855866・
  verify.json 8cd8ce5f・verify.log 7e38f843・K3265 48c1b6d1・
  K3263 11f29147・claim 37fabc44・log 8a94ce01。文字数も全一致）。
- 本 CLOSE コミット後に claim のみ再度 fetch-back 照合（blob SHA 一致を
  記録）。
- 検証: ALL PASS・4 checks・決定的（別 cwd 再実行で log
  byte-identical・JSON は meta.elapsed_sec 以外 byte-identical）・
  stdlib のみ・約 65 秒。
- K番号 K3265 は出版直前に search_commits で空き確認。
  K3263 item は編集基底の remote SHA 7c98cb8b（再掃番版）を再取得
  して編集（並走による同時更新なしを確認）。
