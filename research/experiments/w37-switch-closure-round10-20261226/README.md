# w37-switch-closure-round10-20261226

Round10第二世代trade switching。Round9で得た新m4 cover1,670個をsourceへ追加し、
さらにrandom Sp画像でtrade switchingを繰り返した。worker REPORT詳細、WORKER_README、
root独立検証を統合。

## 第二世代sweep

- source catalog = 既知27,480 ∪ round9新1,670 = **29,150**（補集合閉、全件loads4検証）。
- 8 seeds 20261227..20261234、各100,000、walk16、両a24 trades・両向き = **800,000 samples**。
- **17,112 valid switch events**、全件独立再検証bad0。内訳:
  - 15,360 eventsがaugmented外の新coverへ。
  - **11,524 distinct new masks =5,762相補対**、augmentedと不交、補集合閉。
  - 1,752 rediscovery events（knownへ872/544 distinct、round9へ880/692 distinct）。
  - source: known13,762 events/2,790 distinct covers、round9新3,350 events/1,284
    distinct covers。round9→outside2,470 eventsでtrue second generation。
  - trade1 10,650、trade2 6,462。向き8556/8556。
- 最大既知profile383、round9新profile76と厳密比較:
  - 11,524 masksは**147 skew-CN profiles**。
  - round9 profile一致76類（9,960 masks）、既知383 profile一致6類（54 masks）、
    **既知383∪round9 76のどちらにも無いNEW-ONLY 65類（1,510 masks=755 pairs）**。
  - よって新profileクラスはround9の76に加え少なくとも65増加。既知profile一致の
    新maskもcatalog外の新規cover（hist一致は同型を証明しない）。
- Y0重なり: min**27**,max**73**、47種の値、overlap100=0/overlap0=0。
- **CaDiCaL195 direct exactly-2-of-4を全11,524 masksへ実行: 11,524 UNSAT, SAT0,
  split witness0**（46.15秒、200vars,3200clauses/cover）。
- 別root検算: result_gen2_s20261228のunique1,894を独立に全件loads4確認・
  CaDiCaL判定1,894 UNSAT、ovY0 27..73、overlap1000（`root/split_summary_s28.json`）。

## Complement-profile補正（重要）

skew-CNヒストグラムは**相補coverで不変でない**。round9 canonical pair0の
canonical histは保存gzipと一致するが、相補のhistは異なる。round9 REPORTの
「complements preserve this profile」等の表現は誤りであり本項で訂正する。
Round10は11,524全maskを個別にprofile化。相補対の両員はしばしば異なるclass idに
入るが、gen2では両員とも同じstatus bucket（755 NEW-ONLY pairs,4,980 round9-profile
pairs,27 known-profile pairs）。Round9のK3393の数値（1,670 masks/76 classes/
全件NEW-ONLY）は個別計算に基づき影響なし。非等histは非同型の十分条件、
等histは同型を証明しない。

## 独立root発見との統合

`output/profile_union.json`はrank9既知383＋round9 76＋本gen2 147＋独立trade差
由来newtrades162 53 profiles＋extra12 8 profilesを厳密ヒストグラムで和集合化:
- 明示的に出現したm4 profileは合計**528クラス**。うち既知383を除く
  **新profile 145クラス** = round9 76 + gen2-only65 + trade差newtradesが2追加 +
  extra12が2追加。
- `output/cover_union.json`: gen2新11,524、trade差base162中78はgen2と重複し
  84がgen2外、extra12はgen20・base1620で全部新規 → gen2∪trade系の新cover
  **11,620個**（既知・round9以外）。gen2全11,524、base162全162、extra12全12は
  それぞれ分割UNSAT確認済（rootがextra12も判定）。よって新11620全件分割不能。
- Round9+round10で明示されたcatalog外新m4は少なくとも1,670+11,620=13,290個。
  ただしgen2はrandom sample下界で、全Aut軌道・全coverの分類ではない。

## ファイル

- `REPORT.md`, `WORKER_README.md`: worker詳細・制限・canonical witness例。
- `output/gen2_unique_masks_all.txt.gz`: 11,524 mask hex。
- `output/gen2_canonical_pairs.jsonl.gz`: 5,762対のhex/SHA/lines/hists/status/overlap/seeds。
- `output/gen2_profiles_all.jsonl.gz`: 全mask個別profile。
- `output/gen2_all_verified_events.jsonl.gz`: 17,112 event。
- `output/profile_gen2_summary.json`, `profile_gen2.log`: class一覧・status・overlap。
- `output/split_gen2_result.json`, `.log`: 全11,524 UNSAT証人。
- `output/analysis_gen2.json`, `analyze_gen2.log`, `catalog_stats.json`: sweep集計。
- `root/split_summary_s28.json`: root独立seed28検算。`output/profile_union.json`,
  `cover_union.json`: root独立profile/cover和集合。
- scripts: sweep/profile/split/build/prep/analyze。catalog npy等大容量中間は削除。
