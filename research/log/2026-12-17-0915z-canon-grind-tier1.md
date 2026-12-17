# 2026-12-17 0915z 長期レーン — m=65-on-65 正準grind tier 1（e≤1e8）完走・0830z喪失実績の再現と出版

## セッション概要

0830z並走セッションの出版物（K2571: D4部分集合正準列挙・canon-run65道具群）を引き継ぎ、
同セッションがサンドボックスリセット4回目で喪失したgrind作業ファイル
（census65on65-full.jsonl・plan65.jsonl・run65-out.jsonl 69,329軌道分）の再生と
tier 1完走を主題とした。**「検証が通った成果はgrindの前にただちに出版する」**
（0830zの最重要教訓）に従い、tier 1完走の直後に出版した。

## 主成果（K2574）

1. **環境再構築（全ハッシュ一致）**: 公刊kitから grind65_precompute.js
   （blob e697ced8…）・canon_section.js（sha256 44dbb5fa…）・run66on65.jsonl
   （sha256 2337d182…）を取得し canon65.js を構築（sha256 451556e1… 完全一致）。
   回帰ゲート: canon-selftest 7/7 PASS・canon-validate66on65 1009/1009完全一致
   （sumClosedMultSum 10,994,600・約18秒）。
2. **census/plan再生成**: census65on65-full.jsonl（170秒・565,278行・
   sha256 8df102ba… 公刊K2564値と一致）→ plan65.jsonl（19秒・71,571軌道・
   sizeHist/totalE/sumRepEすべてK2565公刊値と一致）。
3. **tier 1 grind完走**（canon-run65 --emax 1e8・225秒予算×7窓・resume・計約27分）:
   **69,329軌道・ΣclosedMultSum 139,130,599・cyclic 0・budgetStop false・ABORT 0**。
   0830z喪失記録（69,329軌道・139,130,599・cyclic 0）と数値完全一致。
   窓別完了数 25,342/40,410/1,983/823/449/304/18。Σ正準葉 12,671,757,980。
4. **カバレッジ**: 割当548,543/565,278 = **97.04%**（D4軌道代表のみで決着・
   closed/cyclicのD4不変性はK2565実証済み）。割当レベル閉鎖総数 1,076,445,824。
5. **canon-spot65検証電池（新規・18ケース全PASS）**: canon65x.js
   （= canon65.js + dispatch 1行 + spot_section.js・本体不改変）で
   e階層ストローク18ケースについて (a) grind記録とのリプレイ完全一致（決定性）
   (b) runCasePruned直接実行との一致（closed==closedMultSum・cyclic一致）を検証。
   tier最大 e=9.674e7（rep 101743・k3）でも multSum 125,954 == 直接closed 125,954。

## tier構成（plan65.jsonl・e昇順）

- tier 1 e≤1e8: 69,329軌道・repE 1.0414e11・**完走（本セッション）**
- tier 2 (1e8,1e9]: 1,212軌道・repE 4.308e11・9,293割当
- tier 3 e>1e9: 1,030軌道・repE 2.109e15・7,442割当（whale群・canon-slice65対象）

## 開示・erratum候補

- 0830z kit READMEのcanon65.js byte数記載「113,420 bytes」は実測113,635 bytes
  （sha256 451556e1…は一致・内容誤りではない）。数値記載のerratum候補としてkit READMEに記録。
- run65-out.jsonl（12,533,042 bytes・69,329行・sha256 a58db821…）はサイズ制約で
  kit外REGENERABLE参照（README手順でbyte-identical再生可能）。
- 本セッションは1コア（node単発）で実行・CPU並列不使用。

## エピステミック状態

tier 1（e≤1e8・97.04%割当）は「これらの割当のpinned閉包はすべて非円循環」が
決定的再生可能な出版証拠で確定。tier 2/3は未着手で**maxCircle(65)≤64はopen**。
**11×11空盤はUNKNOWN（不変）**・verdicts不消費・check.py/build.py未実施
（repo checkoutなし・慣例開示）・PC到達不可（scheduled task）。

## 次回レジューム

1. **tier 2 grind**（1,212軌道・repE 4.31e11 ≈ tier 1の4.1倍・見積り約110分/1コア）:
   `node canon65.js canon-run65 --plan plan65.jsonl --out run65-out.jsonl --emax 1000000000 --budget-ms 225000`
   の繰り返し（resume）。run65-out.jsonlがなければtier 1から再生（約30分）。
2. **tier 3 whale**: canon-slice65（DP計数駆動適応スライス）で rep 96599
   （k3・|H|=4・e=1.343e12・thresh 1e9・予算240s/窓・~10窓見込み）から。
3. K番号: 本セッションはK2574を使用（search_codeでK2574空き確認済み）。
