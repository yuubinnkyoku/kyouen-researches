# claim 2026-12-25 1300z: emxen-cycobs

- **status: CLOSED**
- session: 2026-12-25 1300z fastlane（同一実行内第3キット）
- kit: research/experiments/emxen-cycobs-1300z-20261225/
- K item: K3263-emxen-cycobs（新規）・K3254-emxen-gcd-cyclic（更新）・
  K3256-emxen46-supergrid（更新）

## claim

K3254 の open「残りの gcd>1 積ケース（E_4×E_6・E_6×E_6・E_3×E_9 等）の
cyclic 判定」と K3256 の open「E_4×E_6 の cyclic 判定（G_6 に 24-cycle
なしは確定済みだが full Aut 未知）」を、**Aut を一切列挙しない**
2 つの妨害手法で解決する定理パッケージ CYC-OBS / DIM-OBS を出版する。

主要な結果:

1. **LEM-CYCEQ（全称・初等）**: Aut(C) が full N-cycle を含む
   ⟺ C がある点置換で cyclic 符号と同値。K3223 以来の判定原理の
   両向きの同値形。K3259/K3260 の full N-cycle 類構造論の適用範囲を
   「cyclic 同値符号」に特徴づける（非 cyclic 同値なら #full = 0）。
2. **CYC-OBS（全称手法）**: C ≅ cyclic ⟹ W_C = W_D（重量枚挙子は
   置換不変）。長さ N・dim k の cyclic 符号は g | x^N+1・
   deg g = N−k と 1 対 1。よって**約数 g を全部列挙して重量枚挙子が
   全不一致なら非 cyclic**。Aut の情報を一切使わないため
   K3254 の懸念「E_4×E_6 は N=24 で完了法が重い」を回避。
3. **DIM-OBS（全称手法）**: deg g = N−k なる約数が存在しなければ
   候補なし ⟹ ただちに非 cyclic。
4. **掃引結果（有限完全）**: m,n ≥ 3・gcd > 1 の 15 ケースすべて
   **非 cyclic**:
   - DIM-OBS: (3,3)・(3,9)・(5,10)・(9,9)（候補 0）
   - CYC-OBS: (4,4)*・(3,6)*・(4,6)・(4,8)・(6,6)・(3,12)・(6,8)・
     (4,12)・(4,10)・(6,9)・(8,8)（全候補と W 不一致）
     （* は K3223/K3254 の Aut 列挙判定の独立 Aut-free 再証明）
   - **(4,6) は K3256 の resume open の解決**（G-NO24 を full Aut に強化）。
   - K3254 が名指しした E_4×E_6・E_6×E_6・E_3×E_9 はすべて解決。
5. **正の witness（構的）**: (2,4) wreath 8-cycle・(3,4) CRT 12-cycle・
   (5,4) CRT 20-cycle: いずれも σ ∈ Aut を直接確認し、σ-軌道順に
   relabel した語集合が一致候補の cyclic 符号の語集合と**集合として
   一致**（パイプラインの妥当性検証・LEM-CYCEQ ⟸ の構成を実演）。

検証: 単一ファイル検証器 scripts/emxen_cycobs_verify.py
（stdlib のみ・決定的・約 0.25 秒・別 cwd 再実行で log byte-identical・
JSON は meta.elapsed_sec 以外 byte-identical）が **3 checks ALL PASS**:
- fac_verify: 16 個の N の x^N+1 因子分解を機械検証
  （既約性: x^(2^d) ≡ x mod f・gcd 条件・全因子の積 = x^N+1）。
- cycobs_sweep: 18 ケース（正 3・負 15）。各ケースで W_C の語列挙と
  閉形式 wt = m|v|+n|u|−2|u||v| の二重計算一致・期待候補数・
  候補の dim 健全性（ちょうど 2^k 語）・候補間の語集合相異性・
  回帰アンカー（(3,3)/(4,4)/(3,6)/(4,6) の重量分布が
  K3221/K3254/K3256 記録値と一致）。
- pos_witnesses: σ の full cycle 性・σ(C) = C・relabel 集合の
  shift 不変性・一致候補との集合一致。

## 反映

- kit 4 ファイル（README・scripts/emxen_cycobs_verify.py・
  outputs/emxen_cycobs_verify.json・outputs/emxen_cycobs_verify.log）。
- K3263 item（新規）: LEM-CYCEQ・CYC-OBS・DIM-OBS・15 ケース掃引・
  正 witness・分類の現状更新。
- K3254 item（更新）: open_questions の残ケースを解決扱いに更新・
  分類表に 15 ケース結果を追記・K3263 への related 追加・artifacts 更新。
- K3256 item（更新）: open_questions の (4,6) cyclic 判定を解決扱いに
  更新・エピステミック状態更新・K3263 related・artifacts 更新。
- log: research/log/2026-12-25-emxen-cycobs-1300z.md。

## 運用上の開示

- 11×11 空盤の勝敗 UNKNOWN は不変。verdicts は不消費。
- check.py / build.py は未実施（repo checkout を伴わない運用・慣例開示）。
- branch/PR は作らず main に直接反映（repo 方針）。
- 「m,n ≥ 3 ∧ gcd > 1 ⟹ 非 cyclic」の全称予想は**未証明**のまま
  （15 ケースは計算証拠・K3263 open_questions に記録・過大主張しない）。
- 本 claim は同一セッションの K3260 出版（2af143c3）・leak54 kit
  （c85ed666）に続く第3キット。
- **K番号奪合の開示**: 出版前の空き確認は自キットの新規パス 7 件の
  取得 404 のみで、K番号 K3261 自体の他ファイル名での使用を検出できる
  形ではなかった。出版後の list_commits/search_commits で、並走
  1315z セッション（lerch-sign・出版 0db774b4・当方の 400ebaad より
  先）が同一 K番号 K3261 を取得済みだったことが発覚。
  **K3252→K3254 前例と同じ手順で当方を K3263 に再掃番**して解消した
  （item ファイルを K3261-emxen-cycobs.md → K3263-emxen-cycobs.md に
  改名し、id・K3254/K3256 の relations/open_questions・kit README・
  検証器 meta.k_numbers・claim・log の参照を更新。旧 K3261 item は
  削除。内容は出版時と同一・検証器の出力変化は meta.k_numbers のみ）。
  教訓: K番号空き確認には自ファイル名 404 に加えて
  search_commits での K番号照合が必須。

## CLOSE

- 出版コミット: 400ebaad（9ファイル・1コミット・main）。
- 再掃番: K番号奪合（上記開示）により K3261 → K3263 に再掃番
  （item 改名・id・K3254/K3256/README/検証器 meta/claim/log の参照
  更新・旧 K3261-emxen-cycobs.md の削除・検証器出力の再生成。
  出力変化は meta.k_numbers と meta.elapsed_sec のみ・log は
  byte-identical）。再掃番コミット 07260d60（8ファイル・verify.log は
  不変のため再 push なし）+ 旧 item 削除コミット b22880f5。
  再掃番の fetch-back 照合: 9/9 byte-exact・git blob SHA-1 全一致
  （kit README 46edad9b・verify.py a64514bd・verify.json a4cb36e6・
  verify.log bee7bee2（不変・再確認）・K3263 item 7c98cb8b・
  K3254 item 7b772ac5・K3256 item 61a54934・claim c5308159・
  log 747fe73f）・旧 K3261-emxen-cycobs.md の取得 404 を確認。
  再掃番 push 直前の再確認: search_commits K3263 → 0 件・
  K3254/K3256 の remote SHA が編集基底（d8422084・7bbee227）と
  一致・並走による同時更新なし。
- fetch-back 照合: 9/9 byte-exact（remote 取得内容 == local 生テキスト・
  git blob SHA-1 全一致: kit README 27ce8f0f・verify.py d5339912・
  verify.json 3b473ee8・verify.log bee7bee2・K3263 item 53a6e685・
  K3254 item d8422084・K3256 item 7bbee227・claim a4144304・
  log c1da5def）。
- 検証: ALL PASS・3 checks・決定的（別 cwd 再実行で log byte-identical・
  JSON は meta.elapsed_sec 以外 byte-identical）・stdlibのみ・約0.25秒。
- K番号 K3263 は再掃番時点の最新 main で空き確認
  （search_commits K3263 → 0 件・items/K3263-emxen-cycobs.md の
  取得 404。当初の K3261 は並走 lerch-sign との奪合により再掃番・
  上記開示参照）。K3254/K3256 は出版直前に再取得して SHA が編集基底と
  一致することを確認（1f386ebb・34d0e83c・並走による同時更新なし）。
- 同一セッション合計: K3260（regcyc-class・2af143c3）・
  leak54-singleclass（c85ed666）・emxen-cycobs（400ebaad・再掃番
  07260d60 + b22880f5 で K3263）の 3 キット出版・全 claim CLOSED。
