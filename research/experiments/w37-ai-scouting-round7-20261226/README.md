# w37-ai-scouting-round7-20261226

Round7 opencode AI探索。確定したK3390/K3391等とは別。scratch原本をrootがtrackedへ保存。

## 実行

- **Muse Ember** `opencode/muse-ember-1.1-free#max`: 108.656秒、exit0、stdout4942B、
  `muse.answer.md` 3919文字。attempt1はtransport failure（returncode1,13秒）で
  同じ依頼を再実行して成功。ツール呼び出しなし。
- **DeepSeek V4.1 Flash** `opencode/deepseek-v4.1-flash-free`: 今回最終回答なし。
  attempt1 standaloneはtransport failure13.06秒、attempt2は240秒timeout
  (wall243.17秒)、短縮promptの再試行も240秒timeout(wall240.27秒)。stdoutは
  start/stepのみ、answerなし。meta・rawに記録。モデル提案は得られていない。

## Muse回答（未検証の提案）

1. **Cross-association-scheme ILP against fixed Y0**: Sp(4,7) orbitals・固有行列Qで
   仮想素Zの交差profile n_iとStab(Y0) refinement mを整数計画・Delsarte不等式。
   不存在ならFarkas/分岐証明の可能性、実行可能profileならexact-cover CP-SATへ。
   定義・数値は未検証、独自実装重い。
2. **Spread-pair Δ-switching**: spreads A,Bの対称差Sは共通交差C上で荷重0、
   残りで2。Cを補うTが見つかればZ=S∪T。regulus共通部分ならopposite regulusで
   代数的に完成。全spread1176・素対0はK3352で既知だが、重なり1または8のspread対の
   対称差は別構成。Museは「regulus交差k=8」の可能性を未検証と明記。未実行。
3. **Exhaustive DLX for disjointY0**: 300直線・各点残荷重2をDLX、Stab(Y0)軌道で
   branching。pilot 1h/10^8 nodesから外挿。重い、未実行。K3350距離壁≥82の外側。
4. **Cyclic-orbit ILP seeds + bounded exact repair**: random g∈Spの巡回群H不変
   二値ILPで最小欠損seedを作りHamming d=4,6,8…を厳密repair。H不変解は対称だが
   repairが対称性を破る可能性。未実行。

## 評価

Muse自身が具体的・仕様付きで出したが、いずれも未検証。Round7で実際に前進したのは
rootのシード付きCP-SATによるa=24トレード発見・CP-SAT下界、workerの条件付き
三重点数え上げa≥15、spread/B census/two-colorの有界負。Museのspread Δ-switchingは
新規候補だが対称差の荷重式・regulus事実の検証から始める必要があり、DLX/cyclic repairは
重い。DeepSeekは今回は回答なし。モデル文章を証拠にしない。
