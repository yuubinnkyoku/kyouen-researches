# 2026-12-04 n11 backlog prediction ledger (106th host, audit-only)

長期レーン・第106ホスト（audit-only・コンパイラなし・network 403・GitHubはconnector APIのみ）。
測定は行わず、出版bytesのみの機械検証。セッション開始時HEAD `2a94d7a3`。
**標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class（12643・13758・14103・16513含む）は全時点UNKNOWN・verdict不消費・全行adoption-pending・WIN行裁定はchain owner待ち。**

## やったこと

1. **104/105番ホスト出版物の再実行（全部不改変・全部byte-identical）**:
   104番 `gate-cost-preview` script（blob `8803d073`）は3ホスト目の再実行で出版出力とbyte-identical（104→105→106の3ホストで全部一致）。105番の独立検証script・throughput addendum scriptは2ホスト目でbyte-identical、FAILURES: 0。入力27ファイルは全てfetch-back git blob sha1一致（28回fetch・104番scriptは2回同一blob）。105番以降のmain移動はw139/w142の3コミットのみでn11パスは不変、主要7データdirは出版コミット以外触れていないことをpath-filterで確認。
2. **新規: 比モデルのLeave-One-Out較正** — 36 cleanペアでLOO残差 max |r| = **0.0191**（r512）・RMS 0.0063・median 0.0037・p90 0.0118（ノード級±2.2%の包絡）。105番が検証に使った6 held-out行（max |resid| 0.0123）は全部この包絡内に収まり、包絡は正直（タイトすぎない）。
3. **新規: 30M昇格判定の再精密化** — LOO帯で {r608, r611, r617} は帯全体が15M超えでrobustに30M必要。一方 {r616, r644} はLOO上帯が15.17M/15.12Mと15Mを超え、105番の「~1.5% margin」はモデル自身の誤差帯の**中に**ある。つまり「15Mに収まる」予測はrobustではなく、15Mで走らせてcapした場合もモデルを反証しない（run-at-15M-first protocolは維持・昇格は反証にならないと明記）。13758 batteryはLOO上帯でも15M到達なし（max r597 13.12M）。
4. **新規: 175行（529-703）のper-row予測台帳（CSV）** — measured-third 101行（条件付き予測・観測比帯・LOO帯・4-pass合計・昇格フラグ）＋既測定3行（574/582/585）＋heuristic 18行（529-544は12643転移・648/650は14103 legal>=95転移）＋bound-only 53行（651-703）。`--score` モードで将来の測定CSVを台帳と自動照合できる（デモ: r580の出版gate実測 2,208,019 vs 予測 2,206,495・偏差+0.07%・in-sample sanity check）。
5. **新規: 重複位置のdedup会計** — 492-703全体で(lo,hi)重複は正好1件（row 580 == row 628・s5 index 473519・kit入力はbyte-identical blob `bfaa04c5`・premeasure両エントリがnode-identical 2,511,005）を独立再導出し、102番の既知の発見と一致したことを確認。battery合計はこの位置を2回数えており、dedup調整後backlogは gate/pass 606M（4-pass 2.42G・flat-rate ~6.82h）。**lo単独では行同一性が成り立たない**（492-703で7つのlo値が衝突・33行の冗長）ことも明記。
6. **negative controls 2件とも検出**（r608 third +1%改ざんで予測が0.23M移動・サンプル比+0.05改ざんでfit切片+0.0284移動）。
7. **addendum（同一セッション）: `legal` 共変量チェック** — 2変数OLS ratio ~ ln(t) + legal を36 cleanペアでフィット: c = -0.000390・se 0.000190・**t = -2.05** でborderline（R² 0.7073→0.7404）。legal効果は観測レンジ74-96で0.0086とLOO包絡0.0191の半分程度で、**30M/15M昇格判定は1つもflipせず**{616,644}はborderlineのまま。r580 in-sample偏差は1変数-0.07% vs 2変数+0.04%でノイズ内。結論: **1変数モデルを維持**（LOO包絡がlegal効果を既に覆う）で、台帳への明白な仕様への異論を閉じた。FAILURES: 0。

## 次ホストへの引き継ぎ

- run order不変（529-544 → 13758 battery → 14103 WIN → 14103 LOSS+fresh → 16513）。
- 各battery後に出版gate CSVを台帳に `--score` で照合。**r580とr628は同一位置なので、両batteryがgate 2,208,019をnode-exactに再現しなければ何かが壊れている**（free cross-battery determinism checkpoint）。
- 30Mはr608/r611/r617に事前確保。r616/r644は15Mで走らせcap時のみ昇格（昇格してもモデル反証にならない）。
- 台帳のheuristic行は計画のヒント、16513は予測なし（boundのみ）。

## 備考

- check.py/build.py未実行（sandboxにrepo全体が無く慣例的開示）。knowledge itemsは不変。
- 11×11の勝敗はこの回も一切進んでおらず **UNKNOWN**。進展はLOO較正・台帳・dedup会計・3ホスト目再検証という証明基盤の厳密化のみ。
