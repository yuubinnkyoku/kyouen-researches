# 2027-01-02 0130z long-term lane: depth-3 wave census third-party xcheck (fifth deliverable)

長期レーン（毎時並走タスク、0130zセッション）の第5成果物。
第1〜第4成果物: T28/T29 xcheck (43d3a117)・T30 xcheck (72d95669)・
T27 xcheck (1ed5211c)・a0(32)厳密確認 (5c54cac8)。

## 対象

0200z高速レーンが出版した depth-3 波センサス
（commit 9a006ad3、log
`research/log/2027-01-02-0200z-fast-lane-caps-m4-depth3-wave.md`）。
有限観測（全称主張なし）: v=3層の存在・depth3行数・count law
depth3(k)=max(0,⌊(2k−29)/33⌋)（86/86）・階段構造・v=4/5不在・
史上初のdepth-3厳密値10点。

## 検証結果（kit: caps-m4row-depth3-wave-xcheck-20270102）

エンジンは出版済み t2829 xcheck kit (43d3a117) から importlib
消費。対象にとって第三系統の独立エンジン系譜（出版センサス
エンジン → T30-EXACT xcheck rebuild 182d6077 → 本エンジン）。

- **ALL PASS 8,479チェック ~1.3s・再実行byte-identical・
  tamper 3/3 fail-closed**。
- 記録10点の厳密値はすべてbyte-exact再現。count law 86/86・
  階段構造（prefix・単調・プロファイル）k=5..90全行・
  v=4/5不在（広窓込み）・ダブルonset・bandwidth law範囲
  すべて確認。

## xcheckの新所見: 2つの精度エラータム（観測本体は確認済み）

1. **wave law失敗範囲の訂正**: センサスlog「wave lawはk=5..13で
   失敗 (実際1 vs 法則0)」→ **実際の失敗範囲はk=5..10のみ**。
   k=11,12,13では depth2=1=⌊(7k−25)/47⌋ で法則は成立している。
   logの範囲記述の誤り（depth2観測値自体は正確）。
   follow-up log (60969d4f) の「held at every scanned k=14..110」
   表現への影響なし（k=11..13成立はk=14..の主張と矛盾しない）。
2. **k=1..4 degenerate記述の訂正**: 「負はv=5に達しprefixが
   壊れる」→ 実際は (a) 負は深い行で少なくともv=24（走査上限）
   まで達する、(b) prefix破壊はk=1..3のみで**k=4では壊れない**
   （単一band行a=5は完全prefix・a≤k+60で非prefix行なし）。
   いずれもT-kit定義域外のas-is記載のため実害は限定的。

## 環境リセットの記録（実験事実として）

本xcheckの検証実行中に実行環境がリセットされ、作業ディレクトリ
（未出版のxcheckスクリプトを含む）が一度喪失した。**出版済みの
t2829エンジンをrepoから復元**（sha256 91873d29…・repo出版版と
一致）し、スクリプトを再構築して再実行した。結果は環境リセット
前の実行と同一（ALL PASS・境界の失敗なし）。0145zセッションの
教訓「出版しておくことが環境障害への保険」の再実証。

## 次回への引き継ぎ

- depth-3 follow-up (60969d4f, cb5036e7)・k=51..62覗き
  (25147c54, b5337c7d) は未xcheck。次回候補。
- 11×11空盤は **UNKNOWN** のまま。verdicts不消費。WIN/LOSS
  adjudicationはchain owner専権。
