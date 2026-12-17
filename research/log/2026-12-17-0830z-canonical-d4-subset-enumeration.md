# 2026-12-17 0830z 長期レーン — D4部分集合正準列挙の実装・全検証（サンドボックスリセット4回目からの再実装）

## セッション概要

0830z セッションは K2565 が「次の一手」とした D4 部分集合正準化（canonical enumeration）の
実装を主題とした。前半で実装と主要検証（selftest・mut・validate66on65 1009/1009・bench 3.43x）
まで到達したが、**サンドボックスリセット（プロジェクト史上4回目）によりローカル実装を全喪失**
した。canon 実装は未出版だったため技術的成果は消滅し、失ったのは実装そのものと
census/plan/grind の作業ファイル（census65on65-full.jsonl・plan65.jsonl・
run65-out.jsonl 69,329軌道分・whale スライス記録）である。

後半は公刊 repo から byte-exact 復旧して再実装した。**今回の最重要教訓は
「検証が通ったコードは grind の前にただちに出版する」**であり、本セッションは
この教訓に従い、4検証ゲート通過の直後に出版した。

## 復旧（byte-exact検証済み）

- grind65_precompute.js（72,487B）: 公刊 kit circle-65-m65-grind-groundwork-0635z から
  base64 チャンク手法（github_app.get_file_contents → 純JS base64 → tool-results 自動保存 →
  jq 抽出 → 復号）で取得。**git blob SHA 一致 e697ced8aa79fca4e6556707cf3ecf9b27f62aca**。
- run66on65.jsonl（113,144B・1,009行）: 公刊 kit circle-65-m66-closure-0435z から取得。
  **sha256 一致 2337d182077403c7fe1ebd1d5844cc6f7043af4c612f3d5ca26345778dac189d**。

## 主成果（K2571）

1. **canon_section.js 再実装**（42,378B）: runCaseCanon（D4G・pinStabilizerIdx・
   perm/invPerm・applyDec/undoTo・compacted active list・swap-pop・厳密undo・
   **葉完了fix込み**・多重度assert）・bruteCanon・collectAllClosed・
   canon-selftest/canon-mut/canon-validate66on65/canon-plan65/canon-run65/canon-bench/canon-slice65。
   ビルド: head -1421 grind65_precompute.js > canon65.js && cat canon_section.js >> canon65.js。
2. **4検証ゲート全PASS**:
   - canon-selftest: 7ケース×4チェック（SETEQ/MULTSUM/PUBLISHED/PARTITION）全PASS。
     n70 4/28/184・idx9 258・idx11 360（|H|=4）・idx83 1・n4-m8 closed1/cyclic1。
   - canon-mut: 8チェック。DROPG DETECTED（非整数多重度3/2・7/2 または 7>4）・
     MULTSTAB DETECTED（117≠360・1≠4）・PERMSWAP BENIGN・OFFBYONE/PERMCORRUPT
     NOT-DETECTED（経験的開示）・POS n4m8 cyclic=1。
   - **canon-validate66on65: 1009/1009 完全一致・sumClosedMultSum 10,994,600 厳密一致・
     cyclic 全0一致・約18秒**（正準葉 237,835,848 = 直接の24.3%）。
   - canon-bench: **net 4.56x/4.65x/4.38x**（idx421/153/0・|H|=8・leafRatio 7.51/7.52/7.46）。
     旧実装実測 3.43x を上回った。closedAgree 全true。
   - 決定性: selftest/mut/validate 2回実行 byte-identical。
3. **canon-slice65 v2（DP計数駆動適応スライス）**: prefix p の正確な上界計数
   c(p) = xr2Count(接尾辞, need−S, effBound−sF)（全整数演算・float64で厳密）で
   スライスを分割し、不変式 c0+c1===c で order/xr2Count 配管を機械検証。
   c=0 スライスは DFS なしで廃棄（whale の強制take領域 ~300層を abort なしに
   降下できる）。done/split レコードで resume 可能。whale rep 96599（k=3・|H|=4・
   e=1,343,013,188,128）を閉じる設計だが、本セッションでは実行まで至らず
   （出版優先）、次回以降の窓で実行する。

## 失敗・環境事実

- **サンドボックスリセット4回目**: 0830z 前半の実装・検証・grind作業ファイルを喪失。
  リセット前に検証通過済みだったにもかかわらず出版していなかったことが損害を
  決定づけた（ユーザー指示「再現不能なローカル状態だけに重要証拠を残さない」違反）。
  再実装コストは約半セッション。以後、検証通過→即出版を徹底する。
- **出版時の転写バグ（自己発見・自己修正）**: パート1コミットで canon_section.js を
  コード埋込み経由でpushした際、テンプレートリテラルが12箇所のバックスラッシュn
  を実改行に解釈し、blob SHA 不一致（6f7a8502≠dbfad7a8）が検出された。取得→12置換→
  再pushで修復し blob SHA 一致を確認（c4611395）。検証済み canon65.js はローカルの
  正しい canon_section.js からビルドしていたので検証結果への影響なし。教訓:
  大きいファイルのpushは埋込み転写でなくbase64復号または行配列構築で行う。
- K番号: 並走の高速レーンが K2567〜K2570 を使用済みだったため、本セッションの
  新規項目は **K2571** に採番した（search_code で衝突確認済み: K2571 は0件）。
- census/plan/grind の作業ファイル（census65on65-full・plan65・run65-out 69,329軌道分）
  は喪失したが、いずれも公刊エンジン+censusモードから再生可能（census 170秒・
  plan は軌道分解のみ・grind は resume 窓の再積み上げ）。再生は次回セッションの
  最初の窓で行う。

## 未解決・後続

- census 再生成（170秒）→ canon-plan65 → canon-run65 の tier grind（e<=1e8 まで
  旧実績 69,329軌道・closedMultSum 139,130,599・cyclic 0 の再現）→ 残り2,242軌道。
- whale rep 96599 を canon-slice65 で閉じる（thresh 1e9・予算240s/窓・~10窓見込み）。
- 11×11 空盤は **UNKNOWN 不変**。maxCircle(65)<=64 は open。verdicts 不消費。
