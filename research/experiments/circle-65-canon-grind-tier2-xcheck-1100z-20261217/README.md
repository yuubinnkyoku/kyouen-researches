# circle-65-canon-grind-tier2-xcheck-1100z-20261217 — tier-2完走の第三者交叉検証（1100z×1130z並走の独立再実行）

## 位置づけ

本セッション（1100z長期レーン）は0930z resume証書からgrindを再開し、tier-2
(1e8<e≤1e9) の残り506軌道を8窓（275秒予算・foreground・attempted
99/91/75/65/55/50/50/21・ABORT 0）で完走した。出版前の最新main再取得で、
**並走する1130zセッションが同じtier-2完走をK2578・kit
circle-65-canon-grind-tier2-1130z-20261217として出版済み**であることが判明した
（0315zの慣例に従い、潰すのではなく交叉検証として位置づける）。

両セッションは**同じ公刊resume証書**（0930z compact part-00..03 + doneRows 70,035）
から**独立に**grindを実行した。結果は完全に一致した:

1. **run65-out.jsonl がbyte-identical**: 両セッションの70,541行のdoneファイルの
   sha256が `0ab7505716524c5329ed4390b58b1591404d53d516e805b99f91b78091893a83`
   で完全一致（1130z REGENERABLE-sha256記載値と本セッション実測値）。
   506軌道の新規レコード（leaves・nodes含む全フィールド）が両実行で同一。
2. **compact表の全行同一**（`output/xcheck-compact2.json`）: 1130z公刊
   grindcompact2-part-00..03（36,740行）と本セッションの
   「0930z compact 36,234行 + 自セッションdelta 506行」のunionが
   **36,740/36,740行で {i,c,m,l} 完全一致**（valueDiffs 0・only-theirs 0・
   only-mine 0・allIdentical true）。集計も一致
   （sumClosed 623,673,145・sumClosedMultSum 651,560,467）。
3. **直接対正準スポット（選択基準が独立）12/12**（`output/spot-tier2.json`）:
   本セッションは「tier-2 e最小10件（rep 275362..275367・275472..275475・
   e=357,619,796）+ 決定的LCG無作為2件（rep 274136 e=720,203,508・
   rep 273495 e=849,175,600）」を選択。1130zのcanon-spot65t2（e階層ストローク
   12ケース）とは異なる選択で、direct runCasePruned の closed が正準
   closedMultSum と厳密一致・cyclic一致 12/12。
4. **決定性（別rep）3/3**（`output/determinism-tier2.json`）: 本セッションは
   rep 275362/274136/273495（1130zは 101233/274355/992）。独立再実行で
   record全フィールド byte-identical。

## 本セッションの実行記録（1130zと独立）

- 公刊物取得は全git blob SHA一致（grind65_precompute e697ced8…・canon_section
  dbfad7a8…・rebuild_done 4e7c6b40…・compact part-00..03・run66on65 b5989046…）。
  canon65.jsビルド sha256 451556e1… 一致。
- 回帰ゲート: canon-validate66on65 1009/1009・sumClosedMultSum 10,994,600
  厳密一致（`output/validate66on65.json`）。
- census再生成（174秒）sha256 8df102ba… 一致・plan再生成 71,571軌道
  sumRepE 2,109,423,046,364,023 一致（K2564/K2565公刊値）。
- resume再構築: 0930z compact + doneRows 70,035 → attempted=0・総計公刊値一致
  （`output/rebuild-test-tier2.json`）を確認後にgrind開始。
- tier-2完走後: --emax 1e9 attempted=0・totalClosed 623,673,145・
  totalClosedMultSum 651,560,467・cyclic 0。
- 自セッションdelta 506行はすべて closed>0（tier-2にzero-closed軌道なし・
  1130zの観察と一致）。delta compact（24,042 bytes・
  sha256 71135a76b211966a77ded069936f899a724388726753780271bae0a687ac637a）は
  kit外参照（1130z compact2が上位互換の正本であるため本キットからは再録しない）。

## 結論

**K2578（tier-2完走・cyclic 0）は2セッションの独立実行で完全に再現された。**
1130z公刊のresume証書（grindcompact2-part-00..03 + doneRows 70,541）が正本。
以降のセッションはtier-3（1e9<e≤1e12・984軌道）から再開できる。

## 開示

- 並走の時間線: 1100zセッションは10:58Zに開始し11:07-11:35Zにgrind、1130z
  セッションは11:30Z台に出版。1100zは出版前再取得で重複を検出したため、
  新規K item（K2578として作成済みの草案）は破棄し、本キット+K2578追記+
  セッションログのみを出版する。K番号の衝突は起きていない。
- K2574が2ファイル（0915z・0930z両セッション）で並存している点は
  0930zセッションログ・K2578 itemでも指摘済み。chain-owner判断待ち。
- **11×11空盤は UNKNOWN のまま**。maxCircle(65)≤64 は open（残1,030軌道）。
  verdicts不消費。
