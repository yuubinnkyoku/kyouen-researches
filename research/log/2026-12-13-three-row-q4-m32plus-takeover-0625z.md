# 3×m・q=4 m≥32 掃引レーンの単一オーナー宣言（2026-12-13 06:25Z fast lane）

- 宣言時 HEAD: eca475ce（2026-12-13T06:35:25Z の 0600z lane K2238 出版まで確認済み・three-row/q4 関連の並走なし）
- **当レーン（0625z fast lane）が 3×m・q=4 の m≥32 掃引（K1183 残課題「32..68 の 37 幅」）の実行を所有する**。
  - 根拠: K1183 は m≥32 を「pinned wsearch34.js の m≤31 上限超過のため治具拡張（BigInt 化等）が必要」と明記し、未掃引。m≥32 の存在/非存在主張は一切ない。
- 手法（published protocol の直接延伸・SAT 非依存の列挙閉包）:
  1. **m=32**: pinned wsearch34.js/dx34.js への最小パッチ版（(1<<32)-1===0 の JS int32 オーバーフロー修正のみ・wsearch34p.js/dx34p.js）。m≤31 では pinned と byte-identical（m=23 陽性対照 a2=2・witness 一致・selftest8 defTotal=11542・m=28 13プロファイル count 一致で較正済み）。
  2. **m≥33**: 2語 (lo,hi) int32 マスクへの忠実移植版（wsearch34x.js/dx34x.js・m≤63 対応・fast222 の t7 はオンザフライ化でメモリ制約対応）。較正: m=23 対照・m=28 published 行との全数値一致、m=11/12 は非零カウント（38/14/38, 4/4）含め pinned と完全一致、selftest8/12 一致。
  3. 各幅で family 9（(3,a,3) 構造完全探索・チャンク分割 resumable）+ fast 13（dx34 fast・m=32 は pinned系と2語系の交叉）+ lemma 41（crossing-supply 算術キル・closure_check.py で各幅再確認）の 63 プロファイル完備。
- 意味論: witness 発見なら M_{3,4} ≥ m+1（K1183 への amend・witness は witness_check.py で独立検証）、全滅なら P(m)（witness-free）。M_{3,4} ∈ [24,69] の不確定幅 32..68 を上から順に閉じる。
- 実行はチャンク台帳付き resumable（環境リセット対策）・成果は research/experiments/ の新キット + K1183 amend + セッションログとして出版。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
