# 2026-11-29 REMO cap16 r=3 境界レーン 完了記録（宣言 `7a1008623` wave 5）

- 実験dir: `research/experiments/remo-k-branch-cap16-boundary-20261128/`
- 位置づけ: 2026-11-27 の単一オーナー宣言 `7a1008623`（publish-then-execute）
  の最終波。sweep 段階（2026-11-28 commit 34e2c949c）まで済みの受入条件 1 に
  対し、受入条件 2-5（部分列全件再現・cap15 センサス再現・fail-closed 検証器 +
  tamper 電池・有限完全列挙の事実のみ）と K 項目を完成させた。

## 判定（有限完全列挙の事実）

- cap16（r=3・正準 285,252 プロファイル・3,876 キー）の mixed キーは
  **定理H15の110キーと完全一致。サイズ16境界で新キー族は出現しない**。
  K0886 限界節の検証課題「16≡1 (mod 3)・これまで未観察の剰余での新キー族の
  出現」に対する答えは**不在**。サイズ15の新キー世代は15で止まった。
  サイズ16枝を含む816キー（cap16 で新しく現れたキー全体）はすべて坍縮。
- 全称昇格はしない（サイズ≤16 の有限完全列挙の事実。サイズ≥17 は未走査）。
  順位決定性は扱わない。verdict は消費しない。11×11 空盤は UNKNOWN のまま。

## 実装と実行順

1. `scripts/measure_cap16_constants.py`: コミット済みレコード（6 部分>'+
     joined sha `7fe1ea79…`）から cap16 センサス・新キー・位置写像・剰余類・
     枝サイズ統計を測定 → `output/measure_cap16_constants.json`。
     Burnside fix=(1,624,314, 28,770, 444) → 285,252、direct_constrained(16)
     74.9s、D_15⊂D_16 位置 189,864・D_14⊂D_16 位置 123,272・
     D_14⊂D_15⊂D_16 位置合成一致、K0886/K0883 出版レコード再現不一致 0、
     K0886 監査の 110 キー mixed_partition と完全一致を確認。
2. `scripts/probe_live_stride.py`: live check L2 のストライド較正。
     mask twin の重い profile（states 190,106・5.62s）を含む標本で外挿し、
     stride 32（8,915 サンプル・推定約53分）を維持決定。
3. `scripts/transform_cap15_to_cap16.py`: `verify_cap15_REFERENCE.py`
     （shaピン fe146541…）から `verify_remo_k_branch_cap16_boundary.py`
     を機械変換。shaピン入力 + 行範囲 + 先頭/末尾アンカーassertの19置換群。
     `--check` で再生成 byte 同一。
4. `scripts/verify_remo_k_branch_cap16_boundary.py` フル実行:
     AUDIT PASSED（29機械チェック全 OK）+ LIVE OK x3。
     監査 `output/remo_k_branch_cap16_boundary_audit.json`。
     assemble 二重実行で監査 byte 同一。
5. `scripts/tamper_battery_cap16.py`: 8 ケースの tamper 電池がすべて
     fail-closed → `output/tamper_battery.json`。
6. README 追記・MANIFEST 更新・K 項目（K1384 仮番号）。
   補記: 実行途中で K1382→K1384 へ再採番した際、旧検証器
   （verifier sha 5f2db733…、監査 meta "K1382-provisional"）が監査
   （29チェック全 OK・sha a6527a6c…）を書き出した後に停止されたため、
   最終検証器の再実行が「regenerated audit differs from committed file」で
   fail-closed に不一致を検出した。旧監査は削除し、最終検証器で書き直した。
   監査の committed-file 照合が経緯の異なる監査を黙過しないことを確認できた。

## 判断・発見

- **K 番号**: 宣言の暫定 K1346 は使用済みのため、作業開始時に origin/main の
  空きを確認して K1381 を使用予定だった。しかし並行レーン（w22-s4-game、
  commit 6ed6109e4）が origin/main で K1381 を使用し、作業の進行中には
  K1382（design-parity-census）・K1383 も使用されたため、**K1384** を
  仮番号として使用。統合時に衝突があれば AGENTS.md 規約で再採番すること。
- **CRLF 問題**: `.gitattributes` は `.jsonl` を eol=lf 指定しておらず、
  `core.autocrlf=true` の Windows checkout では cap15/cap14 出版 packed
  parts の worktree コピーが CRLF 化する（blob は LF）。raw sha ピンだけの
  照合はこの環境で必ず失敗するため、検証器のピン付き読み取りは
  **raw → CRLF→LF 正規化の二段照合**にした（正規化は行指向レコード/監査
  ファイルに対して無損失・両モードは同一内容に解析され監査バイトは環境非依存・
  ピンはコミット済み LF blob の sha256 のまま・読み取りモードは stdout のみに
  記録）。fail-closed 性は落ちない（どちらの照合も不一致なら SystemExit）。
  副次的な事実として、この環境の worktree では cap15 出版検証器自体の
  per-part sha ピンが CRLF worktree ファイルと不一致になり実行できない
  （出版当時は LF 環境で実行されたと考えられる。出版 blob 自体の問題ではない）。
- **cap15 検証器の FL 計上範囲**: cap15 検証器は FL 違反を mixed キーの
  プロファイルのみで計上していた（チェック注記は「all profiles」と書いて
  いたため表記と実態がずれていた）。cap16 検証器は**全 285,252 プロファイル**
  で FL を検査し（違反 0）、注記にこの差を明記した。cap15 の出版物
  （レコード・監査・結論）自体はこの発見によって無効化されない
  （D_15⊂D_16 全件再現と本項の全域 FL 検査が補完する）。
- **変換実装のバグと修正**: 初版の変換は置換群を元の行番号のまま順方向に
  splice したため、前のグループの行数変化が以降の位置をずらし
  （py_compile で構文エラーとして検出）、**逆順 splice** に修正した。
  また検証器の配置が `scripts/` 配下になるため `output/` 参照と監査出力先に
  `..` レベルが必要だった（初回実行の FileNotFoundError で検出・修正）。
  いずれも失敗は fail-closed に表面化した。
- **監査書き出しの newline 問題（cap15 系譜の潜在バグ）**: cap15 REFERENCE の
  run() は監査を text モード（newline 指定なし）で書くため、Windows 実行では
  監査ファイルが CRLF になり、再生成（常に LF）との committed-file 照合が
  次回実行で必ず失敗する。cap16 検証器では run() の監査書き出しを
  `newline=""`（LF・main のコミット blob と一致）にし、committed-file 照合を
  CRLF→LF 正規化許容に変更した（read_pinned_bytes と同じ方針）。
  実際に LF 監査 (sha a6527a6c…) が 3 つの別プロセス（run5・run7・
  制御付き再生成）で byte 一致することを確認し、CRLF 書き出しによって
  生じた不一致（40a28f0f…）は監査を書き直して解消した。
- **ストライド決定**: cap15 と同じ stride 32 を維持（サンプルは D_16 の
  3.1%・8,915 verdicts）。実測では L2 約53分（probe の外挿と整合）。

## 受入条件の最終状態

1. sweep 2 走 byte-identical — **PASS**（前段・34e2c949c）。
2. K0886 cap15 レコード 189,864 件 + K0883 cap14 レコード 123,272 件の
   部分列位置全件再現（順序保存部分列性 D_14⊂D_15⊂D_16 の機械検証込み）—
   **PASS**（不一致 0・per-part + joined shaピン）。
3. cap15 キー数 3,060・非坍縮 110 キーの再現 — **PASS**
   （D_16 内 cap15 部分センサスが出版 cap15 センサスと完全一致 +
    K0886 監査 110 キー分割表と完全一致）。
4. fail-closed 検証器 + tamper 電池 — **PASS**（8/8 ケース検出）。
5. 主張は有限完全列挙の事実のみ・全称昇格なし・順位決定性不扱・
   r≥4 不触及 — **PASS**。

## 引き継ぎ（統合時）

- K1384 は仮番号。統合時に main の採番と衝突していれば再採番し、
  本項目・README・監査 meta（item は "K1384-provisional"）・本ログの参照を
  更新すること。検証器の再生成は
  `python3 scripts/transform_cap15_to_cap16.py`（`--check` で byte 確認）。
- 統合後の確認は AGENTS.md の統合前確認
  （check.py・unittest・build.py・generated/README の diff なし）を実行。
- 重い workflow（探索系）は本レーンでは走らせない。本レーンの計算は
  検証器実行（約65分・最大4スレッド制約下の単一プロセス）と tamper 電池
  （約50分）のみ。
- 次の検証課題（K1384 限界節）: 枝サイズ≥17（17≡2 (mod 3)）は未走査。
  2剰余は 8/14 と同じ剰余で、新キー族の再開有無は未観察。
